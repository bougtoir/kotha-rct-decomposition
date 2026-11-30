"""S3 browser matrix driver (Linux). Loads the clean-built static app from a local HTTP server, runs every
case job through the UI (file-job -> Run -> Download result JSON), and records requests, timings and storage.
Usage: python browser_matrix.py <browser_id> <dist_dir> <cases_dir> <out_dir>"""
import asyncio, json, os, sys, time, glob, functools, threading, http.server, socketserver
from playwright.async_api import async_playwright

BID, DIST, CASES, OUT = sys.argv[1:5]
PORT = int(os.environ.get("PORT", "8791"))
os.makedirs(OUT, exist_ok=True)

class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".wasm": "application/wasm", ".js": "text/javascript"}
    def log_message(self, *a): pass

def serve():
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), functools.partial(H, directory=DIST))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv

async def shot(rec, coro):
    """Playwright injects a caret-hiding <style> when it screenshots; WebKit reports that as a CSP error. Keep those apart."""
    n = len(rec["console_errors"]); await coro; await asyncio.sleep(0.3)
    rec["screenshot_console_errors"] += rec["console_errors"][n:]; del rec["console_errors"][n:]

async def wf(pg, expr, timeout=120000):
    end = time.time() + timeout / 1000
    while time.time() < end:
        if await pg.evaluate("() => !!(" + expr + ")"): return
        await asyncio.sleep(0.1)
    raise TimeoutError(expr)

async def launch(p):
    headed = os.environ.get("HEADED", "1") == "1"
    if BID == "chrome": return await p.chromium.launch(executable_path=os.path.expanduser("~/.local/bin/google-chrome"), headless=not headed), {}
    if BID == "edge": return await p.chromium.launch(channel="msedge", headless=not headed), {}
    if BID == "firefox": return await p.firefox.launch(headless=not headed), {}  # Playwright Juggler build; stock Firefox cannot be driven by Playwright
    if BID == "webkit": return await p.webkit.launch(headless=not headed), {}
    if BID == "mobile_chromium_pixel7": return await p.chromium.launch(executable_path=os.path.expanduser("~/.local/bin/google-chrome"), headless=not headed), dict(p.devices["Pixel 7"])
    if BID == "mobile_webkit_iphone13": return await p.webkit.launch(headless=not headed), dict(p.devices["iPhone 13"])
    raise SystemExit(BID)

async def main():
    srv = serve(); rec = {"browser_id": BID, "requests": [], "console_errors": [], "screenshot_console_errors": [], "cases": {}}
    async with async_playwright() as p:
        br, dev = await launch(p); rec["browser_version"] = br.version
        ctx = await br.new_context(accept_downloads=True, **dev); pg = await ctx.new_page()
        def on_req(r):
            rec["requests"].append({"method": r.method, "url": r.url, "post_bytes": len(r.post_data_buffer or b""), "resource": r.resource_type, "worker": r.frame is None if hasattr(r, "frame") else None})
        ctx.on("request", on_req)
        pg.on("console", lambda m: rec["console_errors"].append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: rec["console_errors"].append("pageerror: " + str(e)))
        t0 = time.time()
        await pg.goto(f"http://127.0.0.1:{PORT}/index.html")
        await wf(pg, "window.__kotha !== undefined", timeout=240000)
        rec["startup_s"] = round(time.time() - t0, 2); rec["ready_state"] = await pg.evaluate("window.__kotha")
        try: rec["js_heap_bytes"] = await pg.evaluate("performance.memory ? performance.memory.usedJSHeapSize : null")
        except Exception: rec["js_heap_bytes"] = None
        await shot(rec, pg.screenshot(path=os.path.join(OUT, f"{BID}_loaded.png"), full_page=True))
        for f in sorted(glob.glob(os.path.join(CASES, "*_job.json"))):
            name = os.path.basename(f)[:-9]; t1 = time.time()
            try:
                await pg.click("#btn-clear"); await pg.set_input_files("#file-job", f)
                aid = json.load(open(f))["analysis_id"]
                await wf(pg, f"document.querySelector('#analysis_id').value === {json.dumps(aid)}", timeout=30000)
                await pg.click("#btn-run")
                await wf(pg, "document.querySelector('#run-out iframe') || document.querySelector('#run-out .err')", timeout=180000)
                async with pg.expect_download(timeout=90000) as d:
                    await pg.click("#run-out >> text=Download result JSON")
                rp = os.path.join(OUT, f"{BID}__{name}_web_result.json"); await (await d.value).save_as(rp)
                pv = await pg.evaluate("() => { const d = document.querySelector('#run-out iframe').contentDocument; return d && d.body ? {chars: d.body.innerText.length, styled: getComputedStyle(d.body).maxWidth === '1100px'} : null; }")
                rec["cases"][name] = {"ok": True, "run_s": round(time.time() - t1, 2), "preview": pv}  # S3-R: report preview filled and report.css applied
            except Exception as e:
                rec["cases"][name] = {"ok": False, "error": str(e)[:300]}
        imp = os.environ.get("IMPORTS")  # S3-R: import genuine and forged results; only genuine ones may be shown
        rec["imports"] = {}
        for f in sorted(glob.glob(os.path.join(imp, "*.json"))) if imp else []:
            n = os.path.basename(f)[:-5]; t1 = time.time()
            try:
                await pg.click("#btn-clear")
                await pg.evaluate("document.querySelector('#import-out').textContent = ''")
                await pg.set_input_files("#file-result", f)
                await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", timeout=120000)
                txt = await pg.inner_text("#import-out")
                rec["imports"][n] = {"import_s": round(time.time() - t1, 2), "report_rendered": await pg.evaluate("!!document.querySelector('#import-out iframe')"),
                                     "verified_text": "VERIFIED by recomputation" in txt, "rejected_text": "Result rejected" in txt, "text_head": txt[:400]}
                await shot(rec, pg.locator("#import-out").screenshot(path=os.path.join(OUT, f"{BID}__import_{n}.png")))
            except Exception as e:
                rec["imports"][n] = {"error": str(e)[:300]}
        rec["storage"] = await pg.evaluate("(async()=>({ls:localStorage.length,ss:sessionStorage.length,cookies:document.cookie.length,caches:(self.caches?(await caches.keys()).length:null)}))()")
        await shot(rec, pg.screenshot(path=os.path.join(OUT, f"{BID}_after_runs.png"), full_page=True))
        await br.close()
    srv.shutdown()
    hosts = sorted({r["url"].split("/")[2] for r in rec["requests"] if r["url"].startswith("http")})
    rec["summary"] = {"n_requests": len(rec["requests"]), "hosts": hosts,
                      "methods": sorted({r["method"] for r in rec["requests"]}),
                      "total_post_bytes": sum(r["post_bytes"] for r in rec["requests"]),
                      "query_strings": [r["url"] for r in rec["requests"] if "?" in r["url"]],
                      "cases_ok": sum(c["ok"] for c in rec["cases"].values()), "cases_total": len(rec["cases"]),
                      "imports": {k: ("ERROR" if "error" in v else "SHOWN" if v["report_rendered"] else "REJECTED") for k, v in rec["imports"].items()}}
    json.dump(rec, open(os.path.join(OUT, f"{BID}_record.json"), "w"), indent=1)
    print(json.dumps({"browser": BID, "version": rec["browser_version"], "startup_s": rec["startup_s"], **rec["summary"]}))

asyncio.run(main())
