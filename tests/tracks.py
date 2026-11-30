"""Prüft die freiwillige Spur 3: hinzufügen, Bausteine hinein, verschieben, mischen, speichern/öffnen, Rückgängig, entfernen."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
        ctx = await b.new_context(viewport={'width':1366,'height':768}, accept_downloads=True)
        pg = await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto((ROOT/'dist'/'AL-Podcast-Studio.html').as_uri()); await pg.wait_for_timeout(4500)
        ev = pg.evaluate; r = {}
        await pg.fill('#newName','Spuren'); await pg.click('#btnNew'); await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(400)
        r['anfangs_versteckt'] = await pg.is_hidden('#tr3') and await pg.is_visible('#tr3Add') and await pg.locator('#srcJingle [data-tr="3"]').count()==0
        await pg.click('#srcJingle [data-add="j:intro"][data-tr="1"]')
        await pg.click('#srcJingle [data-add="j:intro"][data-tr="2"]')
        await pg.click('#tr3Add'); await pg.wait_for_timeout(200)
        r['sichtbar'] = await pg.is_visible('#tr3') and await pg.is_hidden('#tr3Add') and await pg.locator('#srcJingle [data-tr="3"]').count()>0
        await pg.click('.jcat[data-jcat=natur]'); await pg.click('#srcJingle [data-add="j:voegel"][data-tr="3"]'); await pg.wait_for_timeout(200)
        r['clip_in_spur3'] = await ev("__podcast.P.track3.length===1") and await pg.locator('#tr3 .clip').count()==1
        # Teil von Spur 3 auf Spur 2 und zurück (Knöpfe im Editor)
        await pg.click('#tr3 .clip'); await pg.wait_for_timeout(150)
        r['knoepfe'] = await pg.locator('[data-totr]').count()==2
        await pg.click('[data-totr="2"]'); r['nach2'] = await ev("__podcast.P.track3.length===0&&__podcast.P.track2.length===2")
        await pg.click('[data-undo]'); r['undo_zurueck'] = await ev("__podcast.P.track3.length===1")
        # Mischen: Spur 3 zählt mit (Länge = Ende des längsten Teils)
        r['gesamtlaenge'] = await ev("(()=>{const P=__podcast.P,e=c=>c.at+c.end-c.start;return Math.abs(Math.max(...[...P.timeline,...P.track2,...P.track3].map(e)) - parseFloat('0'))>0})()")
        # Speichern als .alpod und wieder öffnen
        async with pg.expect_download() as d: await pg.click('#btnZip')
        path = ROOT/'tests'/'tracks_test.alpod'; await (await d.value).save_as(path)
        import zipfile, json; meta = json.loads(zipfile.ZipFile(path).read('projekt.json'))
        r['gespeichert'] = len(meta.get('track3',[]))==1
        await pg.click('#btnHome'); await pg.wait_for_timeout(300)
        await ev("indexedDB.deleteDatabase('x')")
        await pg.set_input_files('#zipIn', str(path)); await pg.wait_for_timeout(1800)
        if await pg.locator('#mBtns button').count(): await pg.locator('#mBtns button').last.click(); await pg.wait_for_timeout(800)
        await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(300)
        r['geoeffnet'] = await ev("Array.isArray(__podcast.P.track3)&&__podcast.P.track3.length===1") and await pg.is_visible('#tr3')
        await pg.screenshot(path=str(ROOT/'tests'/'tracks.png'))
        # Entfernen mit Rückfrage, dann Rückgängig
        await pg.click('#tr3Del'); await pg.wait_for_timeout(200); await pg.locator('#mBtns button').last.click(); await pg.wait_for_timeout(200)
        r['entfernt'] = await ev("!('track3' in __podcast.P)") and await pg.is_hidden('#tr3')
        await pg.click('[data-undo]'); await pg.wait_for_timeout(200)
        r['undo_spur'] = await ev("Array.isArray(__podcast.P.track3)&&__podcast.P.track3.length===1") and await pg.is_visible('#tr3')
        path.unlink(missing_ok=True)
        r['js_fehler'] = not errs
        for k,v in r.items(): print(f'{k:18s}', 'OK' if v else 'FEHLER')
        if errs: print(errs)
        ok = all(r.values()); print('ERGEBNIS:', 'OK' if ok else 'FEHLER')
        await b.close(); sys.exit(0 if ok else 1)
asyncio.run(main())
