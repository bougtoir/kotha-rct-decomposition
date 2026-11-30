"""Import each tampered result into the built web app (Chrome, headed) and record what the UI displays."""
import asyncio, json, os, sys, glob, time, functools, threading, http.server, socketserver
from playwright.async_api import async_playwright
DIST, FORGED, OUT = sys.argv[1:4]; PORT = 8792
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".wasm": "application/wasm", ".js": "text/javascript"}
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), functools.partial(H, directory=DIST)); threading.Thread(target=srv.serve_forever, daemon=True).start()
async def wf(pg, expr, timeout=120000):
    end = time.time() + timeout / 1000
    while time.time() < end:
        if await pg.evaluate("() => !!(" + expr + ")"): return
        await asyncio.sleep(0.1)
    raise TimeoutError(expr)
async def main():
    out = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=os.path.expanduser("~/.local/bin/google-chrome"), headless=False)
        pg = await (await br.new_context()).new_page()
        await pg.goto(f"http://127.0.0.1:{PORT}/index.html"); await wf(pg, "window.__kotha !== undefined", 240000)
        for f in sorted(glob.glob(os.path.join(FORGED, "*.json"))):
            n = os.path.basename(f)[:-5]
            await pg.evaluate("document.querySelector('#import-out').textContent = ''")
            await pg.set_input_files("#file-result", f)
            await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", 60000)
            txt = await pg.inner_text("#import-out")
            has_frame = await pg.evaluate("!!document.querySelector('#import-out iframe')")
            await pg.locator("#import-out").screenshot(path=os.path.join(OUT, f"import_{n}.png"))
            out[n] = {"report_rendered": has_frame, "text_head": txt[:600]}
        await br.close()
    json.dump(out, open(os.path.join(OUT, "import_forged.json"), "w"), indent=1)
    for k, v in out.items(): print(k, "rendered=", v["report_rendered"], "|", v["text_head"][:200].replace("\n", " / "))
asyncio.run(main())
