"""Prüft die Funktionen ab Alpha 0.24: Geräusche, Vorlagen, Planung per E-Mail, Pausen kürzen,
Musik weicht Sprache, Lautstärke angleichen, Fertig-Check, Cover zeichnen und speichern."""
import asyncio, json, pathlib, sys, zipfile, urllib.parse
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent

# Aufnahme mit Ton – 3 s Stille – Ton – 2,5 s Stille – Ton (leise), direkt ins Projekt gelegt
INJECT = """(()=>{const P=__podcast.P,sr=44100,seg=[[0,1.2,1],[1.2,4.2,0],[4.2,5.4,1],[5.4,7.9,0],[7.9,9,1]];
 const b=new AudioBuffer({length:sr*9,numberOfChannels:1,sampleRate:sr}),d=b.getChannelData(0);
 for(const [a,z,on] of seg)for(let i=Math.round(a*sr);i<Math.round(z*sr);i++)d[i]=on?0.25*Math.sin(2*Math.PI*220*i/sr)*(0.6+0.4*Math.sin(i/900)):0.0005*(Math.random()-.5);
 const id='rtest';__podcast.audio[id]=b;P.recordings.push({id,name:'Testaufnahme',created:Date.now(),dur:9,seg:null});
 P.timeline.push({id:__podcast.uid(),src:id,start:0,end:9,gain:1,fadeIn:false,fadeOut:false,at:0});
 return true;})()"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
        ctx = await b.new_context(viewport={'width':1366,'height':768}, accept_downloads=True)
        await ctx.add_init_script("window.__mails=[];window.__testMail=u=>window.__mails.push(u);")
        pg = await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto((ROOT/'dist'/'AL-Podcast-Studio.html').as_uri()); await pg.wait_for_timeout(5000)
        ev = pg.evaluate; r = {}
        # Geräusche gerendert, nicht stumm
        r['geraeusche'] = await ev("""(()=>{const ids=__podcast.JINGLES.filter(j=>j.cat==='geraeusche').map(j=>'j:'+j.id);
          return ids.length>=10&&ids.every(k=>{const b=__podcast.audio[k];if(!b)return false;const d=b.getChannelData(0);let m=0;for(let i=0;i<d.length;i++){const v=Math.abs(d[i]);if(v>m)m=v;if(isNaN(v))return false;}return m>.05&&m<1;});})()""")
        # Einstellungen: E-Mail der Lehrperson
        await pg.click('#start [data-settings]'); await pg.wait_for_timeout(200)
        await pg.fill('#teacherMail','lehrer@schule.ch'); await pg.click('#mBtns button'); await pg.wait_for_timeout(200)
        await pg.fill('#newName','Feature'); await pg.click('#btnNew'); await pg.wait_for_timeout(300)
        # Vorlage
        await pg.click('#exampleSeg'); await pg.wait_for_timeout(200); await pg.click('.tplbtn[data-tpl=nachrichten]'); await pg.wait_for_timeout(300)
        r['vorlage'] = await ev("__podcast.P.plan.vorlage==='nachrichten'&&__podcast.P.plan.abschnitte.length===6") and 'Nachrichten' in await pg.text_content('#tipsHead')
        await pg.click('#exampleSeg'); await pg.wait_for_timeout(200); await pg.click('.tplbtn[data-tpl=minute]'); await pg.wait_for_timeout(300)
        await pg.locator('#mBtns button', has_text='Ablauf ersetzen').click(); await pg.wait_for_timeout(200)
        r['vorlage_ersetzen'] = await ev("__podcast.P.plan.abschnitte.length===4&&__podcast.P.plan.vorlage==='minute'")
        # Planung per E-Mail
        await pg.click('#mailPlan'); await pg.wait_for_timeout(300)
        mails = await ev("window.__mails"); u = mails[-1] if mails else ''
        q = urllib.parse.parse_qs(u.split('?',1)[1]) if '?' in u else {}
        r['mail'] = u.startswith('mailto:lehrer@schule.ch?') and 'Feature' in q.get('subject',[''])[0] and 'Ablauf' in q.get('body',[''])[0]
        # Cover zeichnen
        await pg.locator('#coverCv').scroll_into_view_if_needed(); box = await pg.locator('#coverCv').bounding_box()
        await pg.mouse.move(box['x']+40, box['y']+40); await pg.mouse.down(); await pg.mouse.move(box['x']+200, box['y']+180, steps=8); await pg.mouse.up(); await pg.wait_for_timeout(1200)
        r['cover'] = await ev("__podcast.P.cover instanceof Blob&&__podcast.P.cover.size>500")
        # Schnitt: Testaufnahme mit Pausen
        await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(500)
        await ev(INJECT); await ev("__podcast.renderCut()")
        r['pausen_erkannt'] = await ev("__podcast.longPauses(__podcast.P.timeline[0]).length===2")
        fin = await pg.text_content('#finCheck')
        r['fertigcheck'] = 'Noch kein Intro' in fin and 'lange Pause' in fin
        await pg.click('#tr1 .clip'); await pg.wait_for_timeout(200)
        await pg.click('#edPause'); await pg.wait_for_timeout(300)
        await pg.locator('#mBtns button', has_text='Kürzen').click(); await pg.wait_for_timeout(400)
        r['pausen_gekuerzt'] = await ev("(()=>{const t=__podcast.P.timeline;const L=t.reduce((q,c)=>q+(c.end-c.start),0);return t.length===3&&L<5.0&&L>3.4;})()")
        await pg.click('[data-undo]'); await pg.wait_for_timeout(200)
        r['pausen_undo'] = await ev("__podcast.P.timeline.length===1")
        # Musik weicht Sprache: Loop in Spur 2 über die ganze Aufnahme
        await pg.click('.jcat[data-jcat=loop]'); await pg.click('#srcJingle [data-add="j:groove"][data-tr="2"]'); await pg.wait_for_timeout(200)
        r['ducking'] = await ev("(()=>{const cv=__podcast.duckCurve(0,9);const at=t=>cv[Math.round(t*40)];return at(0.8)<0.4&&at(3)>0.9&&at(4.8)<0.4;})()")
        await pg.uncheck('#optDuck'); await pg.wait_for_timeout(100)
        r['ducking_aus'] = await ev("__podcast.P.duck===false")
        await pg.check('#optDuck')
        # Lautstärke angleichen
        r['lautstaerke'] = await ev("""(async()=>{const P=__podcast.P;P.track2=[];P.timeline[0].gain=0.15;
          const rms=b=>{const d=b.getChannelData(0);let q=0,n=0,m=0;for(let i=0;i<d.length;i++){q+=d[i]*d[i];n++;m=Math.max(m,Math.abs(d[i]));}return[Math.sqrt(q/n),m];};
          const [a]=rms(await __podcast.renderMix(false)),[b2,pk]=rms(await __podcast.renderMix(true));return b2>a*2&&pk<=0.891;})()""")
        await ev("__podcast.P.timeline[0].gain=1"); await ev("__podcast.renderCut()")
        # Projekt speichern: Cover und Vorlage in der Projektdatei, wieder öffnen
        async with pg.expect_download() as d: await pg.click('#btnZip')
        path = ROOT/'tests'/'features_test.alpod'; await (await d.value).save_as(path)
        z = zipfile.ZipFile(path); meta = json.loads(z.read('projekt.json'))
        r['gespeichert'] = 'cover.png' in z.namelist() and meta.get('cover')=='cover.png' and meta['plan'].get('vorlage')=='minute'
        ctx2 = await b.new_context(viewport={'width':1366,'height':768}); pg2 = await ctx2.new_page(); pg2.on('pageerror', lambda e: errs.append(str(e)))
        await pg2.goto((ROOT/'dist'/'AL-Podcast-Studio.html').as_uri()); await pg2.wait_for_timeout(3500)
        await pg2.set_input_files('#zipIn', str(path)); await pg2.wait_for_timeout(2000)
        r['wieder_geoeffnet'] = await pg2.evaluate("__podcast.P.cover instanceof Blob&&__podcast.P.plan.vorlage==='minute'")
        await pg2.screenshot(path=str(ROOT/'tests'/'features_plan.png'), full_page=False)
        await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(300)
        await pg.locator('#finCheck').scroll_into_view_if_needed(); await pg.screenshot(path=str(ROOT/'tests'/'features_cut.png'))
        path.unlink(missing_ok=True)
        r['js_fehler'] = not errs
        for k,v in r.items(): print(f'{k:18s}', 'OK' if v else 'FEHLER')
        if errs: print(errs)
        ok = all(r.values()); print('ERGEBNIS:', 'OK' if ok else 'FEHLER')
        await b.close(); sys.exit(0 if ok else 1)
asyncio.run(main())
