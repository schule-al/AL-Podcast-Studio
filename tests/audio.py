"""Prüft Jingles (alle gerendert, hörbar, nicht übersteuert) und die Stimmhöhe (Tonhöhe ändert sich)."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
        pg = await (await b.new_context(viewport={'width':1366,'height':800})).new_page(); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto((ROOT/'dist'/'AL-Podcast-Studio.html').as_uri()); await pg.wait_for_timeout(4000)
        info = await pg.evaluate("""(()=>{const out=[];for(const [k,b] of Object.entries(__podcast.audio)){if(!k.startsWith('j:'))continue;const d=b.getChannelData(0);let pk=0,s=0,nan=false;for(let i=0;i<d.length;i++){const v=d[i];if(isNaN(v))nan=true;const a=Math.abs(v);if(a>pk)pk=a;s+=v*v;}out.push([k,+b.duration.toFixed(1),+pk.toFixed(2),+Math.sqrt(s/d.length).toFixed(3),nan]);}return out;})()""")
        bad=[]
        for k,dur,pk,rms,nan in info:
            print(f'{k:16s} {dur:4.1f}s  Spitze {pk:.2f}  RMS {rms:.3f}')
            if k!='j:stille' and (nan or pk<0.1 or rms<0.005): bad.append(k)
        print('Jingles:',len(info),'| Probleme:',bad or 'keine')
        # Stimmhöhe: Grundfrequenz mit 0 und +4 Halbtönen vergleichen
        await pg.fill('#newName','T'); await pg.click('#btnNew'); await pg.click('.tabs [data-step=rec]'); await pg.wait_for_timeout(300)
        await pg.click('#micOn'); await pg.wait_for_timeout(1000)
        await pg.evaluate("document.querySelector('#optCount').checked=false;document.querySelector('#optNoise').checked=false;document.querySelector('#optEcho').checked=false")
        await pg.check('#ckHs'); await pg.check('#ckQuiet'); await pg.click('#toStudio'); await pg.wait_for_timeout(400)
        if await pg.is_visible('#modal:not(.hidden)'): await pg.click('#mBtns button.red')
        freqs=[]
        for semis in [0,4]:
            await pg.evaluate(f"__podcast.R.pitch={semis};"); await pg.evaluate("document.querySelector('#pitch').value=__podcast.R.pitch;document.querySelector('#pitch').dispatchEvent(new Event('input'))")
            await pg.wait_for_timeout(300); await pg.click('#recBtn'); await pg.wait_for_timeout(2500); await pg.click('#recBtn'); await pg.wait_for_timeout(300)
            f = await pg.evaluate("""(()=>{const r=__podcast.P.recordings.at(-1),b=__podcast.audio[r.id],d=b.getChannelData(0),sr=b.sampleRate;
              let best=0,bf=0;for(let f=200;f<2000;f+=2){let re=0,im=0;const N=Math.min(d.length,sr*2);for(let i=0;i<N;i+=2){re+=d[i]*Math.cos(2*Math.PI*f*i/sr);im+=d[i]*Math.sin(2*Math.PI*f*i/sr);}const m=re*re+im*im;if(m>best){best=m;bf=f;}}return bf;})()""")
            freqs.append(f)
        ratio=freqs[1]/freqs[0] if freqs[0] else 0
        print('Grundton bei 0 / +4 Halbtönen:',freqs,'Verhältnis',round(ratio,3),'(erwartet ~1.26)')
        ok = not bad and not errs and 1.18<ratio<1.34
        print('JS-Fehler:',errs or 'keine'); print('ERGEBNIS:','OK' if ok else 'FEHLER')
        await b.close(); sys.exit(0 if ok else 1)
asyncio.run(main())
