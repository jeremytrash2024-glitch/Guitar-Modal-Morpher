import asyncio, sys, json
from playwright.async_api import async_playwright
JS=r'''async ([id])=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 gr=Object.assign({},gr,{tempo:200});
 _loadGridOntoBoard(gr); initAudio(); const L=[], t0=performance.now();
 const s0=_soloShowFret, p0=_phraseShowFret;
 window._soloShowFret=function(m){ s0(m); L.push(["g",Math.round(m),(_fbArp&&_fbArp.nom)||"",_soloDernPos&&_soloDernPos.fret,Math.round(performance.now()-t0)]); };
 window._phraseShowFret=function(m){ p0(m); L.push(["s",Math.round(m),(_fbArp&&_fbArp.nom)||"",_phraseDernPos&&_phraseDernPos.fret,Math.round(performance.now()-t0)]); };
 const b0=_playGridBass; window._playGridBass=function(m,...r){ L.push(["b",Math.round(m),"",0,0]); return b0(m,...r); }; _fbArpMode=2; const btn=document.createElement("button"); document.body.appendChild(btn);
 const fb=document.getElementById("fbArpBtn");
 toggleGridPlay(gr,btn);
 await new Promise(r=>setTimeout(r,20500));
 toggleGridPlay(gr,btn); return L;
}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page()
        err=[]; pg.on("pageerror",lambda e:err.append(str(e)))
        await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
        r=await pg.evaluate(JS,[sys.argv[2]]); print(json.dumps(r)); print("erreurs",err); await b.close()
asyncio.run(main())
