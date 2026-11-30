# S3-R: open the public ClinicalBayes Shiny app and record which tabs/inputs actually exist (UI, not README).
import asyncio, json, sys
from playwright.async_api import async_playwright
URL = "https://npenn.shinyapps.io/ClinicalBayes/"
async def main(out):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=__import__("os").path.expanduser("~/.local/bin/google-chrome")); pg = await b.new_page(viewport={"width": 1400, "height": 1000})
        rec = {"url": URL}
        try:
            await pg.goto(URL, timeout=90000); await pg.wait_for_timeout(25000)
            rec["title"] = await pg.title()
            rec["tabs"] = await pg.evaluate("() => [...document.querySelectorAll('a[data-toggle=tab],a[data-bs-toggle=tab],.nav-link,.sidebar-menu a')].map(a=>a.innerText.trim()).filter(Boolean)")
            rec["inputs"] = await pg.evaluate("() => [...document.querySelectorAll('label')].map(l=>l.innerText.trim()).filter(Boolean).slice(0,200)")
            rec["buttons"] = await pg.evaluate("() => [...document.querySelectorAll('button,a.btn,.shiny-download-link')].map(l=>l.innerText.trim()).filter(Boolean).slice(0,100)")
            text = (await pg.evaluate("() => document.body.innerText")).lower()
            rec["keyword_hits"] = {k: (k in text) for k in ["estimand", "provenance", "tipping", "robust", "power prior", "commensurate", "hazard", "aggregate", "upload", "download", "report", "json", "observational", "credib"]}
            await pg.screenshot(path=out + ".png", full_page=True)
            for t in rec["tabs"][:12]:
                try:
                    await pg.get_by_text(t, exact=True).first.click(timeout=5000); await pg.wait_for_timeout(2500)
                    safe = "".join(c if c.isalnum() else "_" for c in t)[:30]
                    await pg.screenshot(path=f"{out}_tab_{safe}.png")
                    rec.setdefault("tab_labels", {})[t] = await pg.evaluate("() => [...document.querySelectorAll('.tab-pane.active label, .tab-pane.active h3, .tab-pane.active h4')].map(l=>l.innerText.trim()).filter(Boolean).slice(0,60)")
                except Exception as e:
                    rec.setdefault("tab_errors", {})[t] = str(e)[:200]
        except Exception as e:
            rec["error"] = str(e)[:500]
        json.dump(rec, open(out + ".json", "w"), indent=1); await b.close()
asyncio.run(main(sys.argv[1]))
