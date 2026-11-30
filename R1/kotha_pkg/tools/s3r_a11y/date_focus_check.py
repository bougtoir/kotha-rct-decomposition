"""Direct focus-indicator check for #sc_date (native date input), which the screenshot-based audit cannot classify.
Usage: date_focus_check.py DIST OUTDIR  -> OUTDIR/date_focus.json and sc_date_focus_*.png"""
import asyncio, functools, http.server, json, os, socketserver, sys, threading
from playwright.async_api import async_playwright
DIST, OUT = sys.argv[1], sys.argv[2]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.ThreadingTCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 8805), functools.partial(H, directory=DIST)); threading.Thread(target=srv.serve_forever, daemon=True).start()
async def main():
    os.makedirs(OUT, exist_ok=True); rec = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.path.expanduser("~/.local/bin/google-chrome")); pg = await b.new_page()
        await pg.goto("http://127.0.0.1:8805/index.html"); await asyncio.sleep(2)
        await pg.focus("#sc_date"); await pg.keyboard.press("Shift+Tab"); await pg.keyboard.press("Tab")
        st = await pg.evaluate("() => { const e = document.activeElement, cs = getComputedStyle(e); return {id: e.id, focus_visible: e.matches(':focus-visible'), outline_style: cs.outlineStyle, outline_width: cs.outlineWidth}; }")
        await pg.locator("#sc_date").screenshot(path=os.path.join(OUT, "sc_date_focus.png"), animations="disabled")
        rec.append(st); await b.close()
    json.dump({"sc_date": rec[0]}, open(os.path.join(OUT, "date_focus.json"), "w"), indent=1); print(rec)
asyncio.run(main())
