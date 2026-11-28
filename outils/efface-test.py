import asyncio,sys,json
from playwright.async_api import async_playwright
JS=r'''async (id)=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 gr.intro=0; _nappeLock=true; _gridNappeOn=true; _taikoLock=true; _gridTaikoOn=true; _gridChoeurOn=true;
 _loadGridOntoBoard(gr); initAudio(); const btn=document.createElement("button"); document.body.appendChild(btn);
 const errs=[]; window.addEventListener("error",e=>errs.push(String(e.message)));
 toggleGridPlay(gr,btn); const out=[];
 for(let i=0;i<60;i++){ await new Promise(r=>setTimeout(r,250)); out.push(_effaceNoeuds.map(n=>n.g.gain.value.toFixed(2)).join("/")+(_effaceActif?"":"!")); }
 return {n:_effaceNoeuds.length, nappe:_gridNappeOn, taiko:_gridTaikoOn, choeur:_gridChoeurOn, out:out.join(" "), errs};
}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        pg=await b.new_page(); pg.on("pageerror",lambda e:print("ERR",e)); await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
        print(json.dumps(await pg.evaluate(JS,sys.argv[2]),ensure_ascii=False)); await b.close()
asyncio.run(main())
