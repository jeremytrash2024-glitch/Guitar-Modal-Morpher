import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page(); errs=[]
        pg.on("pageerror",lambda e: errs.append(str(e)))
        await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(4000)
        r=await pg.evaluate('''async(id)=>{ let gr=null; STYLE_FAMILIES.forEach(f=>f.grids.forEach(x=>{ if(x.id===id){gr=x;_currentFamily=f;} }));
          _loadGridOntoBoard(gr); initAudio(); const btn=document.createElement("button"); document.body.appendChild(btn);
          let solo=[]; const pg0=playGuitarMidi; window.playGuitarMidi=function(){ if(typeof _pedSource!=="undefined" && _pedSource==="solo") solo.push(audioCtx.currentTime); return pg0.apply(this,arguments); };
          toggleGridPlay(gr,btn); const t0=audioCtx.currentTime; const out=[];
          for(let i=0;i<7;i++){ await new Promise(r=>setTimeout(r,10000)); out.push([Math.round(audioCtx.currentTime-t0), _gridCursor, solo.length, _phraseDiag.n]); }
          toggleGridPlay(gr,btn); return out; }''', sys.argv[2])
        print(r); print(errs[:5]); await b.close()
asyncio.run(main())
