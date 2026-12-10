"""Prüft Layout auf den Zielgeräten (Tablets/Laptops mit HD und kleiner) + Safari-Emulation."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
SIZES = [(1920,1080,'FullHD'),(1366,768,'HD 1366'),(1280,720,'HD 1280'),(1280,800,'Tablet 1280x800'),(1024,768,'Tablet 1024x768')]
CHECK = """(()=>({quer:document.documentElement.scrollWidth<=innerWidth+1,safari:document.documentElement.classList.contains('is-safari')}))()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
        ok = True; f = ROOT/'dist'/'AL-Podcast-Studio.html'
        for w,h,name in SIZES:
            ctx = await b.new_context(viewport={'width':w,'height':h}, has_touch=True)
            pg = await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(400)
            res = []
            r = await pg.evaluate(CHECK); res.append(('start', r['quer'])); saf = r['safari']
            await pg.click('#start [data-settings]'); await pg.wait_for_timeout(200); await pg.click('.changelog summary')
            reach = await pg.evaluate("(()=>{const m=document.querySelector('.mbox');m.scrollTop=99999;const r=document.querySelector('#mBtns button').getBoundingClientRect();return r.bottom<=innerHeight&&r.top>=0})()")
            res.append(('einstellungen_fertig_erreichbar', reach)); await pg.click('#mBtns button')
            await pg.fill('#newName','Test'); await pg.click('#btnNew'); await pg.wait_for_timeout(300); await pg.click('#exampleSeg'); await pg.wait_for_timeout(200); await pg.click('.tplbtn[data-tpl=podcast]'); await pg.wait_for_timeout(200)
            for st in ['plan','rec','cut']:
                await pg.click(f'.tabs [data-step={st}]'); await pg.wait_for_timeout(500)
                if st=='rec':
                    await pg.screenshot(path=str(ROOT/'tests'/f'scr_{w}x{h}_rec_setup.png'))
                    await pg.click('.subtabs [data-rp=studio]'); await pg.wait_for_timeout(600)
                    if await pg.is_visible('#modal:not(.hidden)'): await pg.click('#mBtns button.red'); await pg.wait_for_timeout(600)
                res.append((st, (await pg.evaluate(CHECK))['quer']))
                if st=='rec':
                    await pg.evaluate('window.scrollTo(0,0)')
                    res.append(('aufnahmeknopf_ohne_scrollen', await pg.evaluate("document.querySelector('#recBtn').getBoundingClientRect().bottom<=innerHeight")))
                    res.append(('kopfzeile_einzeilig', await pg.evaluate("document.querySelector('.topbar').offsetHeight<70")))
                await pg.screenshot(path=str(ROOT/'tests'/f'scr_{w}x{h}_{st}.png'))
            bad=[k for k,v in res if not v]+(['js:'+errs[0]] if errs else [])+(['safari-modus aktiv!'] if saf else [])
            ok &= not bad
            print(f'{name:18s}', 'OK' if not bad else 'FEHLER '+', '.join(bad))
            await ctx.close()
        await b.close(); sys.exit(0 if ok else 1)
asyncio.run(main())
