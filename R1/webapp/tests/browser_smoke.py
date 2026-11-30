"""Desktop Chrome smoke/QC for webapp/dist served at BASE. Writes qc/browser_smoke_<browser>.json and screenshots.
Requires a Chromium reachable over CDP (CDP env, default http://localhost:29229) and the kotha CLI at KOTHA_CLI."""
import asyncio, copy, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); R1 = os.path.dirname(W)
QC = os.path.join(W, "qc"); EX = os.path.join(R1, "kotha_pkg", "examples")
BASE = os.environ.get("BASE", "http://127.0.0.1:8790/"); CDP = os.environ.get("CDP", "http://localhost:29229")
CLI = os.environ.get("KOTHA_CLI", "/home/ubuntu/venvs/kotha-wheel-test/bin/kotha")
AXE = os.environ.get("AXE", "/home/ubuntu/s2tools/node_modules/axe-core/axe.min.js")
TMP = os.path.join(QC, "tmp"); os.makedirs(TMP, exist_ok=True)
INIT = "window.__csp=[];document.addEventListener('securitypolicyviolation',e=>window.__csp.push({d:e.violatedDirective,u:e.blockedURI}));"
out = {"base": BASE, "checks": {}, "requests": [], "console_errors": []}


def check(name, ok, detail=None):
    out["checks"][name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name, "" if detail is None else str(detail)[:300], flush=True)


def numeric_equal(a, b, tol, path=""):
    worst = 0.0
    if isinstance(a, dict):
        assert set(a) == set(b), path
        for k in a: worst = max(worst, numeric_equal(a[k], b[k], tol, path + "." + k))
    elif isinstance(a, list):
        assert len(a) == len(b), path
        for x, y in zip(a, b): worst = max(worst, numeric_equal(x, y, tol, path))
    elif isinstance(a, (int, float)) and not isinstance(a, bool):
        worst = abs(a - b)
    else:
        assert a == b, (path, a, b)
    return worst


async def wf(pg, expr, timeout=60000):
    """Poll with page.evaluate (CDP Runtime.evaluate); Playwright's wait_for_function needs 'unsafe-eval', which the app's CSP forbids."""
    end = time.time() + timeout / 1000
    while time.time() < end:
        if await pg.evaluate("() => !!(" + expr + ")"):
            return
        await asyncio.sleep(0.1)
    raise TimeoutError(expr)


async def wait_ready(pg, timeout=180000):
    await wf(pg, "window.__kotha !== undefined", timeout=timeout)
    return await pg.evaluate("window.__kotha")


async def load_example(pg, name):
    aid = json.load(open(os.path.join(EX, f"{name}_job.json")))["analysis_id"]
    await pg.fill("#analysis_id", ""); await pg.select_option("#example", name); await pg.click("#btn-example")
    await wf(pg, f"document.querySelector('#analysis_id').value === {json.dumps(aid)} && document.querySelectorAll('#est-body tr').length > 0")


async def run_and_download(pg, name):
    await pg.click("#btn-run")
    await wf(pg, "document.querySelector('#run-out iframe') || document.querySelector('#run-out .err')", timeout=120000)
    async with pg.expect_download() as d:
        await pg.click("#run-out >> text=Download result JSON")
    p = os.path.join(TMP, f"web_{name}_result.json"); await (await d.value).save_as(p)
    return json.load(open(p))


async def main():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp(CDP); out["browser"] = "Chrome " + b.version
        ctx = await b.new_context(accept_downloads=True, viewport={"width": 1366, "height": 900})
        await ctx.add_init_script(INIT)
        ctx.on("request", lambda r: out["requests"].append({"url": r.url, "type": r.resource_type, "method": r.method}))
        pg = await ctx.new_page()
        pg.on("console", lambda m: out["console_errors"].append(m.text) if m.type == "error" else None)
        pg.on("response", lambda r: out.setdefault("http_errors", []).append(f"{r.status} {r.url}") if r.status >= 400 else None)
        dialogs = []; pg.on("dialog", lambda d: (dialogs.append(d.message), asyncio.ensure_future(d.dismiss())))
        cdp = await ctx.new_cdp_session(pg); await cdp.send("Network.enable"); await cdp.send("Performance.enable")
        sizes = {"encoded": 0, "n": 0}
        cdp.on("Network.loadingFinished", lambda e: sizes.update(encoded=sizes["encoded"] + e["encodedDataLength"], n=sizes["n"] + 1))
        t0 = time.time(); await pg.goto(BASE + "index.html"); k = await wait_ready(pg); cold = time.time() - t0
        out["cold_load"] = {"wall_s": cold, "times": k.get("times"), "selfcheck": k.get("selfcheck"), "main_target_encoded_bytes": sizes["encoded"]}
        check("runtime_ready_and_selfcheck", k.get("ready") and k["selfcheck"]["ok"] and k["selfcheck"]["max_abs_diff"] <= 1e-10, k.get("selfcheck"))
        check("cold_load_under_60s", cold < 60, round(cold, 2))
        await pg.screenshot(path=os.path.join(QC, "01_loaded.png"), full_page=False)
        # examples: browser vs CPython
        diffs = {}
        for n in ("statins", "magnesium", "synthetic_credible", "synthetic_not_credible"):
            await load_example(pg, n); await pg.click("#btn-validate")
            await wf(pg, "document.querySelector('#rct-out strong')", timeout=60000)
            t = time.time(); web = await run_and_download(pg, n); out.setdefault("compute_s", {})[n] = time.time() - t
            ref = json.load(open(os.path.join(EX, f"{n}_result.json")))
            json.dump(web, open(os.path.join(QC, f"web_{n}_result.json"), "w"), indent=1)
            diffs[n] = numeric_equal(ref["results"], web["results"], 1e-10)
            if n == "statins": await pg.screenshot(path=os.path.join(QC, "02_statins_run.png"), full_page=True)
            if n == "synthetic_credible": await pg.screenshot(path=os.path.join(QC, "03_synthetic_credible_run.png"), full_page=True)
            check(f"web_vs_cpython_{n}", diffs[n] <= 1e-10 and web["input_hash"] == ref["input_hash"] and web["software"]["runtime"]["access_path"] == "web-pyodide",
                  {"max_abs_diff": diffs[n], "input_hash_equal": web["input_hash"] == ref["input_hash"], "access_path": web["software"]["runtime"]["access_path"]})
            check(f"label_{n}", web["results"]["borrowing"]["status"] == ("supported_by_recorded_design_judgement" if n == "synthetic_credible" else "exploratory"), web["results"]["borrowing"]["status"])
        cdp_metrics = {m["name"]: m["value"] for m in (await cdp.send("Performance.getMetrics"))["metrics"]}
        out["main_thread_js_heap_used_bytes"] = cdp_metrics.get("JSHeapUsedSize")
        # browser -> local -> browser roundtrip
        await load_example(pg, "synthetic_credible")
        async with pg.expect_download() as d:
            await pg.click("#btn-job-out")
        jp = os.path.join(TMP, "kotha_job.json"); await (await d.value).save_as(jp)
        rp = os.path.join(TMP, "kotha_result.json")
        log = [subprocess.run([CLI, c, jp] + a, capture_output=True, text=True) for c, a in (("validate", []), ("run", ["--output", rp, "--report", os.path.join(TMP, "kotha_report.html")]))]
        out["local_runner_stdout"] = [r.stdout for r in log]
        check("local_runner_ok", all(r.returncode == 0 for r in log), [r.returncode for r in log])
        await pg.set_input_files("#file-result", rp)
        await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", timeout=60000)
        txt = await pg.inner_text("#import-out")
        await pg.screenshot(path=os.path.join(QC, "04_roundtrip_import.png"), full_page=True)
        local = json.load(open(rp)); refc = json.load(open(os.path.join(EX, "synthetic_credible_result.json")))
        check("roundtrip_import_verified", "VERIFIED by recomputation and matched to the job in this form" in txt and "python-cli" in txt, txt[:200])
        check("roundtrip_local_vs_web_numeric", numeric_equal(refc["results"], local["results"], 1e-10) <= 1e-10)
        # tampered / mismatched results
        tam = copy.deepcopy(local); tam["results"]["rct_only"]["ratio_median"] = 0.5
        tp = os.path.join(TMP, "tampered_result.json"); json.dump(tam, open(tp, "w"))
        await pg.evaluate("document.querySelector('#import-out').textContent = ''"); await pg.set_input_files("#file-result", tp); await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", timeout=60000); txt = await pg.inner_text("#import-out")
        check("tampered_result_rejected", "E_RESULT_HASH" in txt and "Result rejected" in txt and not await pg.query_selector("#import-out iframe"), txt[:200])
        bad = copy.deepcopy(local); bad["schema_version"] = "9.9"; bp = os.path.join(TMP, "badversion_result.json"); json.dump(bad, open(bp, "w"))
        await pg.evaluate("document.querySelector('#import-out').textContent = ''"); await pg.set_input_files("#file-result", bp); await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", timeout=60000); txt = await pg.inner_text("#import-out")
        check("incompatible_schema_rejected", "E_VERSION" in txt, txt[:200])
        await load_example(pg, "statins"); await pg.evaluate("document.querySelector('#import-out').textContent = ''"); await pg.set_input_files("#file-result", rp); await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", timeout=60000); txt = await pg.inner_text("#import-out")
        check("mismatched_analysis_id_rejected", "E_ANALYSIS_ID" in txt and "E_INPUT_HASH" in txt, txt[:200])
        await load_example(pg, "synthetic_credible")
        await pg.fill("#est-body tr:nth-child(1) [data-f=estimate]", "0.9"); await pg.evaluate("document.querySelector('#import-out').textContent = ''"); await pg.set_input_files("#file-result", rp); await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", timeout=60000)
        check("modified_job_vs_result_rejected", "E_INPUT_HASH" in await pg.inner_text("#import-out"))
        # job file without "settings": reopening it unedited must still match its locally computed result
        ns = json.load(open(os.path.join(EX, "synthetic_credible_job.json"))); ns.pop("settings", None); ns.pop("input_hash", None)
        nsp = os.path.join(TMP, "nosettings_job.json"); json.dump(ns, open(nsp, "w")); nsr = os.path.join(TMP, "nosettings_result.json")
        nsrun = subprocess.run([CLI, "run", nsp, "--output", nsr], capture_output=True, text=True)
        await pg.click("#btn-clear"); await pg.set_input_files("#file-job", nsp); await wf(pg, "document.querySelector('#analysis_id').value !== ''")
        await pg.set_input_files("#file-result", nsr); await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", timeout=60000)
        txt = await pg.inner_text("#import-out")
        check("settingless_job_roundtrip_verified", nsrun.returncode == 0 and "VERIFIED by recomputation and matched to the job in this form" in txt, txt[:200])
        # input negative tests through the UI
        await load_example(pg, "synthetic_credible")
        neg = {"E_MEASURE_MIXED": ("#est-body tr:nth-child(3) [data-f=effect_measure]", "OR", "select"),
               "E_SE_INVALID": ("#est-body tr:nth-child(1) [data-f=se_log]", "-1", "fill"),
               "E_ESTIMATE_NONNUMERIC": ("#est-body tr:nth-child(1) [data-f=estimate]", "abc", "fill"),
               "E_ESTIMATE_MISSING": ("#est-body tr:nth-child(1) [data-f=estimate]", "", "fill")}
        for code, (sel, val, how) in neg.items():
            await load_example(pg, "synthetic_credible")
            await (pg.select_option(sel, val) if how == "select" else pg.fill(sel, val))
            await pg.click("#btn-validate"); await pg.wait_for_timeout(800); txt = await pg.inner_text("#val-out")
            rct = await pg.inner_text("#rct-out")
            check(f"ui_negative_{code}", code in txt and "unavailable" in rct, txt[:160])
        await load_example(pg, "synthetic_credible")
        await pg.fill("#est-body tr:nth-child(1) [data-f=se_log]", ""); await pg.fill("#est-body tr:nth-child(1) [data-f=ci_lower]", "0.8")
        await pg.fill("#est-body tr:nth-child(1) [data-f=ci_upper]", "1.1"); await pg.fill("#est-body tr:nth-child(1) [data-f=ci_level]", "95")
        await pg.click("#btn-validate"); await pg.wait_for_timeout(800); txt = await pg.inner_text("#val-out")
        check("ui_negative_E_CI_LEVEL_95", "E_CI_LEVEL" in txt and "0.95" in txt, txt[:200])
        await pg.fill("#est-body tr:nth-child(1) [data-f=ci_level]", "0.95"); await pg.fill("#est-body tr:nth-child(1) [data-f=ci_lower]", "1.2")
        await pg.click("#btn-validate"); await pg.wait_for_timeout(800)
        check("ui_negative_E_CI_ORDER", "E_CI_ORDER" in await pg.inner_text("#val-out"))
        await load_example(pg, "synthetic_credible"); await pg.fill("#r_confounding", "")
        await pg.click("#btn-validate"); await pg.wait_for_timeout(800)
        check("ui_negative_credible_without_reason", "E_STAGEC_REASON" in await pg.inner_text("#val-out"))
        await load_example(pg, "synthetic_credible"); await pg.check("input[name=judgement][value='']")
        for r in ("confounding", "treatment_definition", "outcome", "population", "negative_controls"): await pg.fill(f"#r_{r}", "")
        await pg.fill("#sc_assessor", ""); await pg.fill("#sc_uncertainty", ""); await pg.fill("#sc_date", "")
        await pg.click("#btn-run"); await wf(pg, "document.querySelector('#run-out iframe')", timeout=60000)
        check("missing_stage_c_exploratory", "W_STAGEC_MISSING" in await pg.inner_text("#val-out") and "EXPLORATORY" in await pg.inner_text("#run-out"))
        await pg.fill("#sc_uncertainty", "draft note"); await pg.fill("#sc_date", "2026-11-22")
        async with pg.expect_download() as d:
            await pg.click("#btn-job-out")
        dp = os.path.join(TMP, "stagec_draft_job.json"); await (await d.value).save_as(dp); dsc = json.load(open(dp)).get("stage_c") or {}
        check("stage_c_draft_notes_kept", dsc.get("uncertainty") == "draft note" and dsc.get("date") == "2026-11-22" and dsc.get("judgement") is None, dsc)
        await load_example(pg, "synthetic_credible"); await pg.fill("#est-body tr:nth-child(1) [data-f=source_locator]", "")
        await pg.click("#btn-validate"); await pg.wait_for_timeout(800)
        check("missing_locator_flagged", "F_PROVENANCE_INCOMPLETE" in await pg.inner_text("#val-out"))
        await load_example(pg, "synthetic_credible")
        for i in range(4, 6): await pg.click(f"#est-body tr:nth-child(4) button")
        await pg.click("#btn-validate"); await pg.wait_for_timeout(800)
        check("one_external_warning", "W_ONE_EXTERNAL" in await pg.inner_text("#val-out"))
        # CSV
        await load_example(pg, "synthetic_credible")
        async with pg.expect_download() as d:
            await pg.click("#btn-csv-out")
        cp = os.path.join(TMP, "est.csv"); await (await d.value).save_as(cp); good = open(cp, encoding="utf-8").read()
        lines = good.splitlines(); big = "\n".join([lines[0]] + lines[1:] + [lines[-1].replace("Synthetic external 3", f"x{i}") for i in range(50)]) + "\n"
        cases = {"E_CSV_BOM": "\ufeff" + good, "E_CSV_DELIMITER": good.replace(",", ";"), "E_CSV_COLUMNS": "a,b\n1,2\n", "E_CSV_EMPTY": ""}
        for code, content in cases.items():
            f = os.path.join(TMP, f"{code}.csv"); open(f, "w", encoding="utf-8").write(content)
            await pg.set_input_files("#file-csv", f); await pg.wait_for_timeout(800)
            check(f"csv_{code}", code in await pg.inner_text("#val-out"), (await pg.inner_text("#val-out"))[:150])
        f = os.path.join(TMP, "big.csv"); open(f, "w", encoding="utf-8").write(big); await pg.set_input_files("#file-csv", f); await pg.wait_for_timeout(800)
        await pg.click("#btn-validate"); await pg.wait_for_timeout(1500)
        check("csv_import_and_W_ROWS", "W_ROWS" in await pg.inner_text("#val-out"))
        # unsafe HTML payload
        await load_example(pg, "synthetic_credible")
        payload = "<img src=x onerror=alert(1)><script>alert(2)</script>"
        await pg.fill("#title", payload); await pg.fill("#est-body tr:nth-child(1) [data-f=label]", payload); await pg.fill("#r_outcome", payload)
        await pg.click("#btn-run"); await wf(pg, "document.querySelector('#run-out iframe')", timeout=60000); await pg.wait_for_timeout(1500)
        fr = await (await pg.query_selector("#run-out iframe")).content_frame()
        fhtml = await fr.content(); ftext = await fr.inner_text("body")
        n_inj = await fr.evaluate("document.querySelectorAll('script, img[src=x]').length")
        check("unsafe_html_not_executed", not dialogs and n_inj == 0 and "<script>alert(2)</script>" in ftext and "&lt;script&gt;" in fhtml and await pg.evaluate("document.querySelectorAll('img').length") == 0, {"dialogs": dialogs, "injected_nodes": n_inj})
        # warm reload
        t0 = time.time(); await pg.reload(); k2 = await wait_ready(pg); out["warm_load"] = {"wall_s": time.time() - t0, "times": k2.get("times")}
        check("form_cleared_after_reload", await pg.evaluate("document.querySelectorAll('#est-body tr').length") == 0)
        # keyboard navigation
        order = []
        for _ in range(12):
            await pg.keyboard.press("Tab"); order.append(await pg.evaluate("(document.activeElement.id||document.activeElement.tagName)+'|'+(document.activeElement.textContent||'').trim().slice(0,30)"))
        out["tab_order_first12"] = order
        check("keyboard_skip_link_first", order[0].startswith("A|Skip"), order[:3])
        await pg.focus("#example"); await pg.keyboard.press("ArrowDown"); await pg.keyboard.press("Tab"); await pg.keyboard.press("Enter")
        await pg.wait_for_timeout(1000)
        check("keyboard_load_example", await pg.evaluate("document.querySelectorAll('#est-body tr').length") > 0)
        # storage
        st = await pg.evaluate("(async()=>({ls:localStorage.length,ss:sessionStorage.length,idb:(indexedDB.databases?(await indexedDB.databases()).length:null),caches:(await caches.keys()).length,cookies:document.cookie.length}))()")
        out["storage"] = st
        check("no_persistent_storage", st["ls"] == 0 and st["ss"] == 0 and not st["idb"] and st["caches"] == 0 and st["cookies"] == 0, st)
        await pg.click("#btn-clear"); check("clear_button", await pg.evaluate("document.querySelectorAll('#est-body tr').length") == 0)
        out["csp_violations"] = await pg.evaluate("window.__csp")
        check("no_csp_violations", not out["csp_violations"], out["csp_violations"])
        # self-check failure path
        pg2 = await ctx.new_page(); await pg2.goto(BASE + "index.html#qc-force-selfcheck-failure"); k3 = await wait_ready(pg2)
        msg = await pg2.inner_text("#rt-status")
        check("selfcheck_failure_blocks_results", not k3["ready"] and "Computation unavailable" in msg and await pg2.is_disabled("#btn-run"), msg[:200])
        await pg2.screenshot(path=os.path.join(QC, "05_selfcheck_failure.png")); await pg2.close()
        # slow-load fallback (QC hook shortens the 60 s threshold to 1 s; loading continues)
        pg3 = await ctx.new_page(); await pg3.goto(BASE + "index.html#qc-slow-load-1s")
        await wf(pg3, "window.__kothaSlow === true", timeout=30000)
        slow_msg = await pg3.inner_text("#rt-status"); slow_retry = await pg3.is_visible("#btn-retry")
        k4 = await wait_ready(pg3); retry_after = await pg3.is_visible("#btn-retry")
        check("slow_load_fallback_shown_then_ready", "Still loading" in slow_msg and "local Python runner" in slow_msg and slow_retry and k4.get("ready") and not retry_after, slow_msg[:200])
        await pg3.close()
        await ctx.close()
        # axe-core (separate context with CSP bypass only so the axe script can be injected)
        ctx2 = await b.new_context(bypass_csp=True, viewport={"width": 1366, "height": 900}); pa = await ctx2.new_page()
        await pa.goto(BASE + "index.html"); await wait_ready(pa); await load_example(pa, "synthetic_credible"); await pa.click("#btn-run")
        await wf(pa, "document.querySelector('#run-out iframe')", timeout=60000)
        await pa.add_script_tag(path=AXE)
        ax = await pa.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}}).then(r=>({v:r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,help:v.help,targets:v.nodes.slice(0,3).map(n=>n.target)})),passes:r.passes.length,incomplete:r.incomplete.map(v=>v.id),version:axe.version}))")
        out["axe"] = ax; check("axe_wcag21aa_no_violations", not ax["v"], ax["v"]); await ctx2.close()
    hosts = sorted({r["url"].split("/")[2] for r in out["requests"] if r["url"].startswith("http")})
    other = [r["url"] for r in out["requests"] if not (r["url"].startswith(BASE) or r["url"].startswith("blob:") or r["url"].startswith("data:"))]
    out["request_hosts"] = hosts; out["n_requests"] = len(out["requests"])
    check("network_same_origin_only", not other, other[:10])
    check("no_console_errors", not out["console_errors"], out["console_errors"][:5])
    tag = os.environ.get("TAG", "chrome")
    json.dump(out, open(os.path.join(QC, f"browser_smoke_{tag}.json"), "w"), indent=1)
    print("FAILED:", [k for k, v in out["checks"].items() if not v["pass"]])

asyncio.run(main())
