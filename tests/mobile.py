"""Prüft Fenster auf Handy-Grösse (iPhone-Emulation): Fenster scrollt, Hintergrund nicht, «Fertig» erreichbar."""
import asyncio, json, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ok = True
        for f in sorted((ROOT/'brands').glob('*.json')):
            brand = json.loads(f.read_text())
            ctx = await b.new_context(**p.devices['iPhone 13'])
            pg = await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto((ROOT/'dist'/brand['file']).as_uri()); await pg.wait_for_timeout(500)
            await pg.tap('#start [data-settings]'); await pg.wait_for_timeout(300)
            await pg.tap('.changelog summary'); await pg.wait_for_timeout(200)
            r = {}
            r['gesperrt'] = await pg.evaluate("document.documentElement.classList.contains('modal-open')")
            r['fenster_scrollbar'] = await pg.evaluate("(m=>m.scrollHeight>m.clientHeight)(document.querySelector('#modal'))")
            r['fertig_sichtbar'] = await pg.evaluate("(b=>{const r=b.getBoundingClientRect();return r.bottom<=innerHeight&&r.top>=0})(document.querySelector('#mBtns button'))")
            await pg.screenshot(path=str(ROOT/'tests'/f"mobile_{brand['id']}.png"))
            await pg.evaluate("document.querySelector('#modal').scrollTop=99999"); await pg.wait_for_timeout(200)
            r['hintergrund_steht'] = await pg.evaluate("scrollY")==0
            await pg.tap('#mBtns button'); await pg.wait_for_timeout(200)
            r['geschlossen'] = await pg.evaluate("document.querySelector('#modal').classList.contains('hidden')&&!document.documentElement.classList.contains('modal-open')")
            r['js_fehler'] = errs
            bad=[k for k,v in r.items() if v is False or (k=='js_fehler' and v)]
            ok &= not bad
            print(f"{brand['file']:30s} Handy:", 'OK' if not bad else 'FEHLER '+', '.join(bad))
            await ctx.close()
        await b.close(); sys.exit(0 if ok else 1)
asyncio.run(main())
