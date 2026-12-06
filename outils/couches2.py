import asyncio, sys, json
from playwright.async_api import async_playwright
JS=r'''async ([id,L,extra])=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 eval(extra||"");
 _loadGridOntoBoard(gr); initAudio();
 const set=()=>{ _gridGuitarOn=(L==="guitare"); _gridBassOn=(L==="basse"); _gridDrumsOn=(L==="batterie"); _gridNappeOn=(L==="nappe"); _gridSoloOn=(L==="solo"); _gridPhraseOn=(L==="phrase"); _gridTaikoOn=false; _gridChoeurOn=(L==="choeur"); };
 set(); const btn=document.createElement("button"); document.body.appendChild(btn);
 toggleGridPlay(gr,btn); const iv=setInterval(set,50);
 await new Promise(r=>setTimeout(r,3000));
 const bp=audioCtx.createBiquadFilter(); bp.type="highpass"; bp.frequency.value=300; const lp=audioCtx.createBiquadFilter(); lp.type="lowpass"; lp.frequency.value=3000; bp.connect(lp);
 const an=audioCtx.createAnalyser(); an.fftSize=8192; lp.connect(an); const an2=audioCtx.createAnalyser(); an2.fftSize=8192; _sfMix.connect(bp); _sfMix.connect(an2);
 const b=new Float32Array(8192); let s=0,s2=0,n=0;
 const fr=[]; for(let i=0;i<70;i++){ await new Promise(r=>setTimeout(r,150)); an.getFloatTimeDomainData(b); let e=0; for(const x of b){e+=x*x;} fr.push(e/b.length); }
 fr.sort((a,b)=>b-a); const top=fr.slice(0,Math.max(1,Math.floor(fr.length*0.2))); s=top.reduce((a,b)=>a+b,0)/top.length; n=1; s2=fr.filter(x=>x>1e-6).length;
 clearInterval(iv);
 return {couche:L, bandeTel:(10*Math.log10(s/n+1e-12)).toFixed(1), actives:s2, soloVoix:(typeof _soloVoixId==="function"?_soloVoixId():null), phraseSon:_phraseSonGrille};
}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        for L in sys.argv[3].split(","):
            pg=await b.new_page(); await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
            r=await pg.evaluate(JS,[sys.argv[2],L,sys.argv[4] if len(sys.argv)>4 else ""]); print(json.dumps(r,ensure_ascii=False)); await pg.close()
        await b.close()
asyncio.run(main())
