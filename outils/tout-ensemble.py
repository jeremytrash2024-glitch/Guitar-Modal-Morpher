"""Toutes les couches allumées comme Jérémy (nappe + chœur) : compte les appels de nappe, chœur, Phrase, et lit le gain d'effacement.
Usage : python3 tout-ensemble.py <art abs> <id> [secondes]"""
import asyncio, sys
from playwright.async_api import async_playwright
JS='''async([id,sec])=>{ let gr=null; STYLE_FAMILIES.forEach(f=>f.grids.forEach(x=>{ if(x.id===id){gr=x;_currentFamily=f;} }));
 gr.intro=0; _loadGridOntoBoard(gr); initAudio();
 _gridGuitarOn=true; _gridBassOn=true; _gridDrumsOn=true; _gridNappeOn=true; _nappeLock=true; _gridChoeurOn=true; _gridSoloOn=true; _gridPhraseOn=true;
 const c={nappe:0,choeur:0,phrase:0}; const wrap=(n,k)=>{ const o=window[n]; if(typeof o!=="function") return; window[n]=function(){ c[k]++; return o.apply(this,arguments); }; };
 wrap("_scheduleNappeBar","nappe"); wrap("_scheduleChoeurBar","choeur"); const p0=_phraseDiag.n;
 const btn=document.createElement("button"); document.body.appendChild(btn); toggleGridPlay(gr,btn);
 const g=[]; for(let i=0;i<sec*4;i++){ await new Promise(r=>setTimeout(r,250)); g.push(_effaceNoeuds.map(n=>n.g.gain.value.toFixed(2)).join("/")); }
 toggleGridPlay(gr,btn); c.phrase=_phraseDiag.n-p0; const bas=g.filter(x=>x && x.split("/").some(v=>+v<0.5)).length;
 return JSON.stringify(c)+"  effacement bas "+bas+"/"+g.length+" relevés ; noeuds effacés="+_effaceNoeuds.length+" ; actif="+_effaceActif; }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page(); errs=[]
        pg.on("pageerror",lambda e: errs.append(str(e)))
        await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(4000)
        print(await pg.evaluate(JS,[sys.argv[2], int(sys.argv[3]) if len(sys.argv)>3 else 30]), errs[:3]); await b.close()
asyncio.run(main())
