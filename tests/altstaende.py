"""Safe-Manager-Test: Öffnen alte Speicherstände in der aktuellen Version noch richtig?

Für jeden Stand in tests/altstaende/manifest.json wird geprüft:
  1. Projektdatei (.zip/.alpod) über «Projektdatei auswählen» öffnen
  2. Browser-Speicher der alten Version (IndexedDB) übernehmen und Projekt aus der Liste öffnen
Verglichen werden Name, Plan, Aufnahmen (inkl. Länge), alle Spuren mit Positionen; danach Export als WAV.
Neue Stände anlegen: tests/altstaende_erstellen.py
"""
import asyncio, json, pathlib, sys, threading, http.server, functools
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
FIX = ROOT / 'tests' / 'altstaende'
APP = 'AL-Podcast-Studio.html'

RESTORE = r"""async(dump)=>{
 await new Promise(r=>{const q=indexedDB.deleteDatabase('kinder-podcast-studio');q.onsuccess=q.onerror=q.onblocked=()=>r();});
 const de=v=>{
   if(v&&typeof v==='object'){
     if('__blob' in v){const s=atob(v.__blob),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return new Blob([u],{type:v.type});}
     if('__ab' in v){const s=atob(v.__ab),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u.buffer;}
     if('__handle' in v)return null;
     if(Array.isArray(v))return v.map(de);
     const o={};for(const k of Object.keys(v))o[k]=de(v[k]);return o;}
   return v;};
 const db=await new Promise((res,rej)=>{const r=indexedDB.open('kinder-podcast-studio',dump.version);
   r.onupgradeneeded=()=>{for(const [n,s] of Object.entries(dump.stores))r.result.createObjectStore(n,s.keyPath?{keyPath:s.keyPath}:undefined);};
   r.onsuccess=()=>res(r.result);r.onerror=()=>rej(r.error);});
 for(const [n,s] of Object.entries(dump.stores)){
   await new Promise((res,rej)=>{const t=db.transaction(n,'readwrite'),st=t.objectStore(n);
     for(const rec of s.records){const v=de(rec.value);if(v===null)continue;s.keyPath?st.put(v):st.put(v,rec.key);}
     t.oncomplete=res;t.onerror=()=>rej(t.error);});
 }
 db.close();return true;}"""

STATE = """(()=>{const P=__podcast.P;return{name:P.name,abschnitte:P.plan.abschnitte.length,thema:P.plan.thema||'',
  recordings:P.recordings.map(r=>({name:r.name,dur:+(__podcast.audio[r.id]?.duration||0).toFixed(2)})),
  timeline:P.timeline.map(c=>({src:c.src.startsWith('j:')?c.src:'rec',at:c.at,len:+(c.end-c.start).toFixed(2)})),
  track2:(P.track2||[]).map(c=>({src:c.src,at:c.at})),track3:Array.isArray(P.track3)?P.track3.map(c=>({src:c.src,at:c.at})):null,cover:!!P.cover,vorlage:P.plan.vorlage||null}})()"""

def compare(exp, got):
    probs = []
    for k in ('name','abschnitte','thema','cover','vorlage'):
        if k in exp and exp[k] != got[k]: probs.append(f'{k}: {exp[k]!r} != {got[k]!r}')
    if len(exp['recordings']) != len(got['recordings']): probs.append('Anzahl Aufnahmen')
    for e,g in zip(exp['recordings'], got['recordings']):
        if e['name']!=g['name'] or abs(e['dur']-g['dur'])>0.05: probs.append(f'Aufnahme {e} != {g}')
    for tr in ('timeline','track2','track3'):
        e,g = exp[tr], got[tr]
        if e is None and g is None: continue
        if (e is None) != (g is None) or len(e)!=len(g): probs.append(f'{tr}: {e} != {g}'); continue
        for a,b in zip(sorted(e,key=lambda c:c['at']), sorted(g,key=lambda c:c['at'])):
            if a['src']!=b['src'] or abs(a['at']-b['at'])>0.01 or abs(a.get('len',0)-b.get('len',0))>0.02: probs.append(f'{tr}: {a} != {b}')
    return probs

async def check(pg, exp, label, res):
    got = await pg.evaluate(STATE); probs = compare(exp, got)
    await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(500)
    n = sum(len(exp[t] or []) for t in ('timeline','track2','track3'))
    if await pg.locator('.tlinner .clip').count() != n: probs.append('Teile in der Zeitleiste fehlen')
    try:
        async with pg.expect_download(timeout=15000) as d: await pg.click('#exportWav')
        if not (await d.value).suggested_filename.endswith('.wav'): probs.append('WAV-Export')
    except Exception as e: probs.append('WAV-Export: '+str(e)[:80])
    res.append((label, probs))

async def main():
    man = json.loads((FIX/'manifest.json').read_text())
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT/'dist')))
    srv.RequestHandlerClass.log_message = lambda *a: None
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{srv.server_address[1]}/{APP}'
    res = []; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for ver, m in man.items():
            exp = m['erwartet']
            # 1. Projektdatei öffnen
            ctx = await b.new_context(viewport={'width':1366,'height':820}, accept_downloads=True); pg = await ctx.new_page()
            pg.on('pageerror', lambda e, v=ver: errs.append(f'{v}: {e}'))
            await pg.goto(url); await pg.wait_for_timeout(3500)
            await pg.set_input_files('#zipIn', str(FIX/m['datei'])); await pg.wait_for_timeout(2500)
            await check(pg, exp, f'{ver} Projektdatei ({m["datei"]})', res); await ctx.close()
            # 2. Browser-Speicher übernehmen
            ctx = await b.new_context(viewport={'width':1366,'height':820}, accept_downloads=True); pg = await ctx.new_page()
            pg.on('pageerror', lambda e, v=ver: errs.append(f'{v}: {e}'))
            # leere Seite derselben Herkunft, damit die App die Datenbank nicht offen hält
            await pg.goto(url.rsplit('/',1)[0] + '/leer'); await pg.evaluate(RESTORE, json.loads((FIX/m['browser']).read_text()))
            await pg.goto(url); await pg.wait_for_timeout(3500)
            row = pg.locator('[data-open]').first
            if await row.count(): await row.click(); await pg.wait_for_timeout(2000); await check(pg, exp, f'{ver} Browser-Speicher', res)
            else: res.append((f'{ver} Browser-Speicher', ['Projekt nicht in der Liste']))
            await ctx.close()
        await b.close()
    srv.shutdown()
    for label, probs in res: print(f'{label:38s}', 'OK' if not probs else 'FEHLER: ' + '; '.join(probs))
    if errs: print('JS-Fehler:', errs)
    ok = all(not p for _,p in res) and not errs
    print('ERGEBNIS:', 'OK' if ok else 'FEHLER'); sys.exit(0 if ok else 1)
asyncio.run(main())
