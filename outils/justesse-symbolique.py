import asyncio, sys, json
from playwright.async_api import async_playwright
JS=r'''async ([id,sec])=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 const N=["Do","Do#","Ré","Ré#","Mi","Fa","Fa#","Sol","Sol#","La","La#","Si"];
 const info=gr.chords.map(c=>{ const k=kvParseChord(c.name); let kv=null; try{ kv=_keysVoicingForChord(c,true);}catch(e){}
   let ch=null; try{ ch=_choeurAccord(c);}catch(e){}
   return {name:c.name, beats:c.beats, pcs:k?k.iv.map(x=>(k.root+x)%12):[], nappe:kv?kv.gauche.concat(kv.droite).slice(0,4):null, choeur:ch?ch.pcs:null}; });
 _loadGridOntoBoard(gr); initAudio(); _gridNappeOn=true; _gridChoeurOn=true;
 const B=[]; const b0=_playGridBass; window._playGridBass=function(m,d,r,v){ B.push([Math.round(m*100)/100, audioCtx.currentTime+r, d]); return b0(m,d,r,v); };
 const btn=document.createElement("button"); document.body.appendChild(btn); toggleGridPlay(gr,btn);
 await new Promise(r=>setTimeout(r,sec*1000)); toggleGridPlay(gr,btn);
 return {tempo:gr.tempo, info, B};
}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page()
        err=[]; pg.on("pageerror",lambda e:err.append(str(e)))
        await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
        r=await pg.evaluate(JS,[sys.argv[2],float(sys.argv[3])]); print(json.dumps(r)); print(err)
        await b.close()
asyncio.run(main())
