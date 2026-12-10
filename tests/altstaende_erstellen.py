"""Erzeugt Test-Speicherstände mit einer bestimmten (alten oder aktuellen) App-Version.

Einmal pro Version ausführen, deren Speicherstand künftig garantiert weiter öffnen soll:
    python3 tests/altstaende_erstellen.py <app-quelle.html> <versionsname>
Ergebnis in tests/altstaende/:
    <version>.zip | .alpod      Projektdatei, wie die Kinder sie speichern
    <version>_browser.json     Inhalt des Browser-Speichers (IndexedDB), Audio als Base64
    manifest.json              was in jedem Stand drin ist (für tests/altstaende.py)
"""
import asyncio, json, pathlib, re, sys, tempfile, threading, http.server, functools
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'tests' / 'altstaende'

DUMP_IDB = r"""(async()=>{
 const info=(await indexedDB.databases()).find(d=>d.name==='kinder-podcast-studio');
 const db=await new Promise((res,rej)=>{const r=indexedDB.open('kinder-podcast-studio');r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error);});
 const b64=async blob=>{const u=new Uint8Array(await blob.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s);};
 const ser=async v=>{
   if(v instanceof Blob)return{__blob:await b64(v),type:v.type};
   if(v instanceof ArrayBuffer)return{__ab:await b64(new Blob([v]))};
   if(ArrayBuffer.isView(v))return{__ab:await b64(new Blob([v.buffer]))};
   if(Array.isArray(v))return Promise.all(v.map(ser));
   if(v&&typeof v==='object'&&!(v instanceof FileSystemHandle)){const o={};for(const k of Object.keys(v))o[k]=await ser(v[k]);return o;}
   if(typeof FileSystemHandle!=='undefined'&&v instanceof FileSystemHandle)return{__handle:v.name};
   return v;};
 const out={version:db.version,stores:{}};
 for(const name of db.objectStoreNames){
   const t=db.transaction(name,'readonly'),st=t.objectStore(name);
   const all=await new Promise(r=>{const q=st.getAll();q.onsuccess=()=>r(q.result);});
   const keys=await new Promise(r=>{const q=st.getAllKeys();q.onsuccess=()=>r(q.result);});
   out.stores[name]={keyPath:st.keyPath,records:await Promise.all(all.map(async(v,i)=>({key:st.keyPath?null:keys[i],value:await ser(v)})))};
 }
 return out;})()"""

async def main(src, ver):
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    html = pathlib.Path(src).read_text()
    brand = json.loads((ROOT/'brands'/'al.json').read_text())
    block = '<script>window.BRAND=' + json.dumps({k: brand[k] for k in ('id','name','themes','logo')}, ensure_ascii=False).replace('</','<\\/') + ';</script>\n'
    m = re.search(r'(<!-- BRAND:START[^>]*-->\n)(.*?)(<!-- BRAND:END -->)', html, re.S)
    if m: html = html[:m.start(2)] + block + html[m.end(2):]
    (tmp/'app.html').write_text(html)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(tmp)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{srv.server_address[1]}/app.html'
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required'])
        ctx = await b.new_context(viewport={'width':1366,'height':820}, accept_downloads=True)
        pg = await ctx.new_page(); ev = pg.evaluate
        await pg.goto(url); await pg.wait_for_timeout(4000)
        name = 'Altstand ' + ver
        await pg.fill('#newName', name); await pg.click('#btnNew'); await pg.wait_for_timeout(300)
        await pg.click('#exampleSeg'); await pg.wait_for_timeout(200)
        if await pg.locator('.tplbtn').count(): await pg.click('.tplbtn[data-tpl=podcast]'); await pg.wait_for_timeout(200)
        if await pg.locator('#coverCv').count():   # ab 0.24: Cover zeichnen
            await pg.locator('#coverCv').scroll_into_view_if_needed(); bx = await pg.locator('#coverCv').bounding_box()
            await pg.mouse.move(bx['x']+30, bx['y']+30); await pg.mouse.down(); await pg.mouse.move(bx['x']+150, bx['y']+120, steps=6); await pg.mouse.up(); await pg.wait_for_timeout(800)
        await pg.click('.tabs [data-step=rec]'); await pg.wait_for_timeout(300)
        await pg.click('#micOn'); await pg.wait_for_timeout(1200)
        for ck in ('#ckHs','#ckQuiet'):
            if await pg.locator(ck).count(): await pg.check(ck)
        await pg.click('#toStudio'); await pg.wait_for_timeout(400)
        if await pg.is_visible('#modal:not(.hidden)'): await pg.click('#mBtns button.red')
        await ev("(()=>{const o=document.querySelector('#optCount');if(o)o.checked=false})()")
        await pg.click('#recBtn'); await pg.wait_for_timeout(1500); await pg.click('#recBtn'); await pg.wait_for_timeout(500)
        await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(600)
        await pg.click('#srcRec [data-add][data-tr="1"]')
        await pg.click('#srcJingle [data-add="j:intro"][data-tr="1"]')
        await pg.click('#srcJingle [data-add="j:intro"][data-tr="2"]')
        if await pg.locator('#tr3Add').count():
            await pg.click('#tr3Add'); await pg.wait_for_timeout(200)
            await pg.click('#srcJingle [data-add="j:intro"][data-tr="3"]')
        await pg.wait_for_timeout(1500)   # Browser-Speicher schreiben lassen
        st = await ev("""(()=>{const P=__podcast.P;return{name:P.name,abschnitte:P.plan.abschnitte.length,thema:P.plan.thema||'',
          recordings:P.recordings.map(r=>({name:r.name,dur:+(__podcast.audio[r.id]?.duration||0).toFixed(2)})),
          timeline:P.timeline.map(c=>({src:c.src.startsWith('j:')?c.src:'rec',at:c.at,len:+(c.end-c.start).toFixed(2)})),
          track2:(P.track2||[]).map(c=>({src:c.src,at:c.at})),track3:Array.isArray(P.track3)?P.track3.map(c=>({src:c.src,at:c.at})):null,cover:!!P.cover,vorlage:P.plan.vorlage||null}})()""")
        async with pg.expect_download() as d: await pg.click('#btnZip')
        dl = await d.value; ext = pathlib.Path(dl.suggested_filename).suffix
        fn = f'{ver}{ext}'; await dl.save_as(OUT/fn)
        dump = await ev(DUMP_IDB)
        (OUT/f'{ver}_browser.json').write_text(json.dumps(dump))
        await b.close()
    srv.shutdown()
    mf = OUT/'manifest.json'; man = json.loads(mf.read_text()) if mf.exists() else {}
    man[ver] = {'datei': fn, 'browser': f'{ver}_browser.json', 'erwartet': st}
    mf.write_text(json.dumps(man, indent=1, ensure_ascii=False))
    print(ver, '->', fn, '| Aufnahmen', len(st['recordings']), '| Spur1', len(st['timeline']), '| Spur2', len(st['track2']), '| Spur3', st['track3'] and len(st['track3']))

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2]))
