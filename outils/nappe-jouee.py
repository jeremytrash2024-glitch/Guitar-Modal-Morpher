import asyncio, sys, json
from playwright.async_api import async_playwright
JS=r'''async ([id,sec])=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 gr=Object.assign({},gr,{tempo:240});
 _loadGridOntoBoard(gr); initAudio(); _gridNappeOn=true; _nappeLock=true; _gridChoeurOn=false;
 const R=[]; const v0=voiceFn; window.voiceFn=function(id){ const f=v0(id); return function(m,...a){ if(!_routeNappeVoile) R.push([_gridAudibleIdx,Math.round(m)]); return f(m,...a); }; };
 const btn=document.createElement("button"); document.body.appendChild(btn); toggleGridPlay(gr,btn);
 await new Promise(r=>setTimeout(r,sec*1000)); toggleGridPlay(gr,btn); return R;
}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page()
        await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
        print(json.dumps(await pg.evaluate(JS,[sys.argv[2],float(sys.argv[3])]))); await b.close()
asyncio.run(main())
