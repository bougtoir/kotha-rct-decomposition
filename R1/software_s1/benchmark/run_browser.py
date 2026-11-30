import json, os, asyncio
from playwright.async_api import async_playwright
H = os.path.dirname(os.path.abspath(__file__))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp('http://localhost:29229')
        ctx = b.contexts[0]; pg = await ctx.new_page()
        await pg.goto('http://localhost:8765/browser_bench.html')
        await pg.wait_for_function('window.__RESULT__ !== undefined', timeout=180000)
        r = await pg.evaluate('window.__RESULT__'); r['browser_version'] = b.version
        json.dump(r, open(os.path.join(H, 'result_browser_chrome.json'), 'w'), indent=1)
        print(r['timing_ms'], r['browser_version'], r['transfer_bytes_total'], r['decoded_bytes_total']); await pg.close()
asyncio.run(main())
