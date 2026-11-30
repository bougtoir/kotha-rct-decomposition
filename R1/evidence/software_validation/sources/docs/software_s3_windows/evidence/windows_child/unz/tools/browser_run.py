import json, sys, time, os
from playwright.sync_api import sync_playwright
cdp, tag = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, f"out_browser_{tag}"); os.makedirs(OUT, exist_ok=True)
FORGED = os.path.join(ROOT, "branch_tip", "rct-decomposition", "R1", "docs", "software_s3_repair", "evidence", "forged")
log = {"tag": tag, "requests": [], "steps": []}
def waitfor(pg, fn, timeout=180):
    t=time.time()
    while time.time()-t<timeout:
        try:
            if fn(): return
        except Exception: pass
        time.sleep(0.25)
    raise TimeoutError("waitfor")
def step(name, **kw): kw["step"] = name; kw["t"] = time.strftime("%H:%M:%S"); log["steps"].append(kw); print(json.dumps(kw, ensure_ascii=False)[:400])
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp(cdp); log["browser_version"] = b.version
    ctx = b.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900}); pg = ctx.new_page()
    pg.on("request", lambda r: log["requests"].append({"method": r.method, "url": r.url, "type": r.resource_type}))
    t0 = time.time(); pg.goto("http://127.0.0.1:8000/")
    waitfor(pg, lambda: "Ready" in pg.inner_text("#rt-status"))
    step("first_load", secs=round(time.time() - t0, 2), status=pg.inner_text("#rt-status"), ua=b.version)
    pg.screenshot(path=os.path.join(OUT, f"{tag}_01_loaded.png"), full_page=False)
    pg.select_option("#example", "statins"); pg.click("#btn-example"); pg.wait_for_timeout(800)
    step("example_loaded", analysis_id=pg.input_value("#analysis_id"), rows=pg.locator("#est-body tr").count())
    pg.click("#btn-validate"); pg.wait_for_timeout(1500)
    step("validated", val=pg.inner_text("#val-out")[:300], rct=pg.inner_text("#rct-out")[:400])
    pg.locator("#rct-h").scroll_into_view_if_needed(); pg.screenshot(path=os.path.join(OUT, f"{tag}_02_validated_rct_only.png"))
    t1 = time.time(); pg.click("#btn-run")
    waitfor(pg, lambda: pg.locator("#run-out button").count()>0)
    step("run_done", secs=round(time.time() - t1, 2), run=pg.inner_text("#run-out")[:500])
    pg.locator("#run-h").scroll_into_view_if_needed(); pg.screenshot(path=os.path.join(OUT, f"{tag}_03_run_done.png"))
    btns = [pg.locator("#btn-job-out")] + [pg.locator("#run-out button").nth(i) for i in range(pg.locator("#run-out button").count())]
    for bt in btns:
        try:
            label = bt.inner_text()
            with pg.expect_download(timeout=15000) as d: bt.click()
            dl = d.value; dest = os.path.join(OUT, dl.suggested_filename); dl.save_as(dest)
            step("download", button=label, file=dl.suggested_filename, bytes=os.path.getsize(dest))
        except Exception as e: step("download_none", button=label, err=str(e)[:120])
    imports = [("windows_cli_LF_result", os.path.join(ROOT, "out_lf312", "結果 statins.json")),
               ("windows_cli_CRLFengine_result", os.path.join(ROOT, "out_crlf312", "結果 statins.json")),
               ("F1", os.path.join(FORGED, "F1_number_edited_rehashed.json")), ("F4", os.path.join(FORGED, "F4_stagec_upgraded_rehashed.json"))]
    for i, (nm, f) in enumerate(imports):
        pg.set_input_files("#file-result", f); waitfor(pg, lambda: len(pg.inner_text("#import-out").strip())>0, 120); pg.wait_for_timeout(2500)
        txt = pg.inner_text("#import-out"); tables = pg.locator("#import-out table").count()
        step("import", item=nm, file=os.path.basename(f), text=txt[:600], tables_rendered=tables)
        pg.locator("#loc-h").scroll_into_view_if_needed(); pg.screenshot(path=os.path.join(OUT, f"{tag}_04_{i}_import_{nm}.png"))
        if pg.locator("#btn-import-cancel").is_visible(): pg.click("#btn-import-cancel"); pg.wait_for_timeout(300)
    try: st = pg.evaluate("""async () => ({ls: localStorage.length, ss: sessionStorage.length, cookie: document.cookie,
        idb: indexedDB.databases ? (await indexedDB.databases()).map(d=>d.name) : 'n/a', caches: (await caches.keys()), sw: navigator.serviceWorker ? (await navigator.serviceWorker.getRegistrations()).length : 'n/a'})""")
    except Exception as e:
        cs = ctx.new_cdp_session(pg); st = {"evaluate_err": str(e)[:150]}
        st["cookies"] = cs.send("Network.getAllCookies")["cookies"]
        st["storage_usage"] = cs.send("Storage.getUsageAndQuota", {"origin": "http://127.0.0.1:8000"})
    step("storage", **st)
    bad = [r for r in log["requests"] if not (r["url"].startswith("http://127.0.0.1:8000/") or r["url"].startswith("blob:") or r["url"].startswith("data:")) or r["method"] != "GET"]
    step("network_summary", total=len(log["requests"]), non_same_origin_or_non_GET=bad)
    ctx.close()
json.dump(log, open(os.path.join(OUT, f"{tag}_browser_log.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
