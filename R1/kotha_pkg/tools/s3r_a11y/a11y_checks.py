# S3-R accessibility checks (scripted keyboard walk, focus visibility, 200%/400% zoom reflow, text contrast).
# These complement, and do not replace, a manual review with assistive technology (screen reader: UNTESTED).
import asyncio, json, os, subprocess, sys, time
from playwright.async_api import async_playwright
DIST, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); PORT = 8799
CONTRAST = """() => { const lum = c => { const m = c.match(/[\\d.]+/g).map(Number); const a = m.slice(0,3).map(v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4)}); return [0.2126*a[0]+0.7152*a[1]+0.0722*a[2], m.length>3?m[3]:1]; };
 const bg = el => { while (el) { const c = getComputedStyle(el).backgroundColor; const [l,a] = lum(c); if (a>0) return l; el = el.parentElement; } return 1; };
 const out = []; for (const el of document.querySelectorAll('body *')) { if (!el.childNodes.length || ![...el.childNodes].some(n => n.nodeType===3 && n.textContent.trim())) continue;
   const s = getComputedStyle(el); if (s.visibility==='hidden' || s.display==='none' || el.offsetParent===null && s.position!=='fixed') continue;
   const [lf] = lum(s.color), lb = bg(el); const r = (Math.max(lf,lb)+0.05)/(Math.min(lf,lb)+0.05); const big = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && +s.fontWeight >= 700);
   out.push({tag: el.tagName, text: el.textContent.trim().slice(0,40), ratio: +r.toFixed(2), need: big?3:4.5}); } return out; }"""
async def main():
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "-d", DIST], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    rec = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.path.expanduser("~/.local/bin/google-chrome"))
        pg = await b.new_page(viewport={"width": 1280, "height": 900})
        await pg.goto(f"http://127.0.0.1:{PORT}/index.html")
        end = time.time() + 120
        while time.time() < end and not await pg.evaluate("() => !document.querySelector('#btn-example')?.disabled"): await asyncio.sleep(0.2)
        await asyncio.sleep(20)
        stops = []
        for i in range(60):
            await pg.keyboard.press("Tab")
            stops.append(await pg.evaluate("""() => { const e = document.activeElement; const s = getComputedStyle(e);
              return {tag: e.tagName, id: e.id, type: e.type || '', name: (e.getAttribute('aria-label') || e.labels?.[0]?.innerText || e.innerText || '').trim().slice(0,50),
                      focus_visible: e.matches(':focus-visible'), outline: s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0, box_shadow: s.boxShadow !== 'none'}; }"""))
            if i == 5: await pg.screenshot(path=f"{OUT}/focus_tab6.png")
        rec["tab_stops"] = stops
        rec["unnamed_controls"] = await pg.evaluate("() => [...document.querySelectorAll('input,select,textarea,button')].filter(e => !(e.labels?.length || e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || (e.tagName==='BUTTON' && e.innerText.trim()))).map(e => e.id || e.outerHTML.slice(0,80))")
        rec["live_regions"] = await pg.evaluate("() => [...document.querySelectorAll('[aria-live],[role=status],[role=alert]')].map(e => (e.id||e.tagName) + ':' + (e.getAttribute('aria-live')||e.getAttribute('role')))")
        rec["lang"] = await pg.evaluate("() => document.documentElement.lang")
        await pg.click("#btn-example"); await asyncio.sleep(1)
        rec["contrast"] = [c for c in await pg.evaluate(CONTRAST) if c["ratio"] < c["need"]]
        rec["contrast_checked"] = len(await pg.evaluate(CONTRAST))
        for z, w in (("200", 640), ("400", 320)):
            await pg.set_viewport_size({"width": w, "height": 900}); await asyncio.sleep(0.5)
            rec[f"reflow_{z}pct_horizontal_scroll"] = await pg.evaluate("() => document.documentElement.scrollWidth > document.documentElement.clientWidth + 1")
            await pg.screenshot(path=f"{OUT}/zoom_{z}pct_equiv.png", full_page=False)
        await b.close()
    srv.terminate()
    json.dump(rec, open(f"{OUT}/a11y_record.json", "w"), indent=1, ensure_ascii=False)
asyncio.run(main())
