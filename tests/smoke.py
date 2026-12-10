"""Automatischer Schnelltest für alle gebauten Versionen (headless Chrome).
Prüft Start, Marke, Themes, Hilfe, Aufnahme, Schnitt, ZIP (Download und eigener Ordner)."""
import asyncio, json, pathlib, sys, threading, http.server, functools
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
MOCK_DIR = """window.showDirectoryPicker=async()=>{const r=await navigator.storage.getDirectory();return r.getDirectoryHandle('Podcasts',{create:true});};"""

async def run(b, brand):
    res = {}
    ctx = await b.new_context(viewport={'width': 1366, 'height': 820}, accept_downloads=True)
    await ctx.add_init_script(MOCK_DIR)
    pg = await ctx.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(BASE + brand['file']); await pg.wait_for_timeout(500)
    ev = pg.evaluate
    res['titel'] = await pg.title() == brand['name']
    res['logo'] = await ev("document.querySelectorAll('[data-brand-logo] > svg').length") == 2
    await pg.click('#start [data-settings]'); await pg.wait_for_timeout(200)
    res['themes'] = await pg.locator('.themeopt').count() == len(brand['themes'])
    # eigenen Speicherordner wählen (gemockt)
    await pg.click('#pickDir'); await pg.wait_for_timeout(300)
    res['ordner_gewaehlt'] = 'Podcasts' in (await pg.text_content('#saveWhere'))
    await pg.click('#mBtns button')
    await pg.fill('#newName', 'Smoke'); await pg.click('#btnNew'); await pg.wait_for_timeout(300)
    await pg.click('#exampleSeg'); await pg.wait_for_timeout(200)
    if await pg.locator('.tplbtn').count(): await pg.click('.tplbtn[data-tpl=podcast]'); await pg.wait_for_timeout(200)
    await pg.click('.tabs [data-step=rec]'); await pg.wait_for_timeout(300)
    await pg.click('#micOn'); await pg.wait_for_timeout(1200); await pg.check('#ckHs'); await pg.check('#ckQuiet')
    await pg.click('#toStudio'); await pg.wait_for_timeout(400)
    if await pg.is_visible('#modal:not(.hidden)'): await pg.click('#mBtns button.red')
    await ev("document.querySelector('#optCount').checked=false")
    await pg.click('#recBtn'); await pg.wait_for_timeout(1200)
    res['onair_rot'] = await ev("getComputedStyle(document.querySelector('#onair')).backgroundColor")=='rgb(226, 55, 63)'
    await pg.click('#recBtn'); await pg.wait_for_timeout(300)
    res['aufnahme'] = await ev("__podcast.P.recordings.length") == 1
    await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(500)
    await pg.click('#srcRec [data-add][data-tr="1"]'); await pg.click('#srcJingle [data-add="j:intro"][data-tr="2"]')
    res['schnitt'] = await ev("[__podcast.P.timeline.length,__podcast.P.track2.length].join()") == '1,1'
    await pg.click('#srcRec .renbtn'); await pg.fill('.renin','Begrüssung neu'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(200)
    res['umbenennen'] = await ev("__podcast.P.recordings[0].name")=='Begrüssung neu' and 'Begrüssung neu' in (await pg.text_content('#tr1'))
    await pg.click('#tr1 .clip'); await pg.click('#editor .renbtn'); await pg.fill('#editor .renin','Intro Mia'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(200)
    res['umbenennen_editor'] = await ev("__podcast.P.recordings[0].name")=='Intro Mia'
    await pg.click('#undoBtn'); res['undo'] = await ev("__podcast.P.track2.length") == 0
    # Hilfe-Modus sperrt Änderungen
    await pg.click('#helpBtn'); await pg.wait_for_timeout(200)
    if await pg.is_visible('#modal:not(.hidden)'): await pg.click('#mBtns button')
    await pg.click('#srcJingle [data-add="j:intro"][data-tr="1"]')
    res['hilfe_sperrt'] = await ev("__podcast.P.timeline.length") == 1
    await pg.keyboard.press('Escape')
    # ZIP in den eigenen Ordner
    await pg.click('#btnZip'); await pg.wait_for_timeout(2500)
    res['zip_im_ordner'] = await ev(r"""(async()=>{const r=await navigator.storage.getDirectory();const d=await r.getDirectoryHandle('Podcasts');for await (const [n,h] of d.entries()){if(/^Smoke_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}\.alpod$/.test(n)&&(await h.getFile()).size>1000)return true;}return false;})()""")
    # Ordner zurücksetzen -> Download
    await pg.click('.topbar [data-settings]'); await pg.click('#resetDir'); await pg.click('#mBtns button')
    async with pg.expect_download() as d: await pg.click('#btnZip')
    dl = await d.value; import re as _re; res['alpod_download'] = bool(_re.match(r'^Smoke_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}\.alpod$', dl.suggested_filename))
    path = ROOT / 'tests' / ('smoke_' + brand['id'] + '.alpod'); await dl.save_as(path)
    # WAV-Export: Projektname + Datum am Schluss; auch im ZIP
    await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(300)
    async with pg.expect_download() as dw: await pg.click('#exportWav')
    res['wav_name'] = bool(_re.match(r'^Smoke_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}\.wav$', (await dw.value).suggested_filename))
    import zipfile; res['wav_im_zip'] = any(_re.match(r'^Smoke_\d{4}-\d{2}-\d{2}_\d{2}-\d{2}\.wav$', n) for n in zipfile.ZipFile(path).namelist())
    # ZIP wieder öffnen
    await pg.click('#btnHome'); await pg.wait_for_timeout(300)
    await pg.set_input_files('#zipIn', str(path)); await pg.wait_for_timeout(1500)
    res['alpod_oeffnen'] = await ev("__podcast.P&&__podcast.P.recordings.length===1&&__podcast.P.timeline.length===1")
    # ältere ZIP-Projekte: dieselbe Datei mit Endung .zip muss weiterhin aufgehen
    import shutil; zp = path.with_suffix('.zip'); shutil.copy(path, zp)
    await pg.click('#btnHome'); await pg.wait_for_timeout(300)
    await pg.set_input_files('#zipIn', str(zp)); await pg.wait_for_timeout(1500)
    res['alte_zip_oeffnen'] = await ev("__podcast.P&&__podcast.P.recordings.length===1")
    res['dateityp'] = (await pg.get_attribute('#zipIn','accept')).startswith('.alpod')
    res['version'] = await ev("document.querySelector('.credit [data-app-version]').textContent")
    res['js_fehler'] = errs
    await ctx.close()
    return res

def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT / 'dist'))
    h.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}/'
BASE = serve()

async def filecheck(b, brand):
    pg = await (await b.new_context()).new_page(); errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto((ROOT / 'dist' / brand['file']).as_uri()); await pg.wait_for_timeout(400)
    ok = (await pg.title() == brand['name']) and not errs
    await pg.context.close(); return ok

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=[
            '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
        ok = True
        for f in sorted((ROOT / 'brands').glob('*.json')):
            brand = json.loads(f.read_text())
            r = await run(b, brand)
            r['als_datei_geoeffnet'] = await filecheck(b, brand)
            bad = [k for k, v in r.items() if v is False or (k == 'js_fehler' and v)]
            ok &= not bad
            print(f"{brand['file']:30s}", 'OK' if not bad else 'FEHLER: ' + ', '.join(bad), '|', r['version'])
        await b.close()
        sys.exit(0 if ok else 1)
asyncio.run(main())
