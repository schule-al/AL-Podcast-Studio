"""Prüft Loops: nahtloser Übergang (kein Knacks, kein Lautstärkesprung) und die Loop-Knöpfe beim Schneiden."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
        pg = await (await b.new_context(viewport={'width':1366,'height':768})).new_page(); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto((ROOT/'dist'/'AL-Podcast-Studio.html').as_uri()); await pg.wait_for_timeout(4500)
        info = await pg.evaluate("""(()=>{const out=[];for(const [k,b] of Object.entries(__podcast.LOOPB)){const d=b.getChannelData(0),n=d.length,sr=b.sampleRate,w=Math.round(sr*.25);
          const rms=(a,z)=>{let s=0;for(let i=a;i<z;i++)s+=d[(i+n)%n]**2;return Math.sqrt(s/(z-a));};
          // Sprung an der Nahtstelle im Vergleich zu typischen Sprüngen
          let mx=0;for(let i=1;i<n;i++)mx=Math.max(mx,Math.abs(d[i]-d[i-1]));const seam=Math.abs(d[0]-d[n-1]);
          out.push([k,!!__podcast.JINGLES.find(j=>'j:'+j.id===k).xf,+(n/sr).toFixed(2),+rms(n-w,n).toFixed(3),+rms(0,w).toFixed(3),+seam.toFixed(3),+mx.toFixed(3)]);}return out;})()""")
        bad=[]
        for k,xf,L,ra,rb,seam,mx in info:
            ratio=(max(ra,rb)/max(min(ra,rb),1e-4))
            print(f'{k:16s} Runde {L:4.1f}s  Ende {ra:.3f} / Anfang {rb:.3f}  Naht-Sprung {seam:.3f} (max sonst {mx:.3f})')
            if seam>mx*0.8 or (xf and ratio>1.6): bad.append(k)
        print('Loops:',len(info),'| Probleme:',bad or 'keine')
        # UI: Projekt, Loop in Spur 2, +1 Runde, bis Ende Spur 1
        await pg.fill('#newName','L'); await pg.click('#btnNew'); await pg.click('.tabs [data-step=cut]'); await pg.wait_for_timeout(400)
        await pg.click('.jcat[data-jcat=loop]'); n=await pg.locator('#srcJingle .src').count(); print('Loops in der Liste:',n)
        await pg.click('#srcJingle [data-add="j:uebergang"]') if await pg.locator('#srcJingle [data-add="j:uebergang"]').count() else None
        await pg.click('.jcat[data-jcat=alle]')
        for _ in range(5): await pg.click('#srcJingle [data-add="j:intro"][data-tr="1"]')   # Spur 1 ~19 s
        await pg.click('.jcat[data-jcat=loop]'); await pg.click('#srcJingle [data-add="j:retro"][data-tr="2"]'); await pg.wait_for_timeout(200)
        d0=await pg.evaluate("(()=>{const c=__podcast.P.timeline2||null;return 0})()")
        get="(()=>{const s=__podcast.S.sel;const all=[...__podcast.P.timeline,...(__podcast.P.track2||__podcast.P.t2||[])];return 0})()"
        txt=await pg.inner_text('#lpInfo'); print('Start:',txt)
        await pg.click('#lpMore'); txt2=await pg.inner_text('#lpInfo'); print('+1 Runde:',txt2)
        await pg.click('#lpFill'); txt3=await pg.inner_text('#lpInfo'); print('Bis Ende Spur 1:',txt3, '| Spur 1 dauert', round(await pg.evaluate('__podcast.total1()'),1),'s')
        await pg.click('#lpLess'); print('−1 Runde:',await pg.inner_text('#lpInfo'))
        await pg.screenshot(path=str(ROOT/'tests'/'loops.png'))
        ok = not bad and not errs and n>=8 and txt!=txt2 and '16' in txt3
        print('JS-Fehler:',errs or 'keine'); print('ERGEBNIS:','OK' if ok else 'FEHLER')
        await b.close(); sys.exit(0 if ok else 1)
asyncio.run(main())
