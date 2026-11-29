"""Compte les nœuds audio créés et les automatisations de gain par seconde pendant la lecture d'une grille
(nappe + chœur + toutes les couches). Sert à repérer les grilles qui chargent le fil audio du téléphone.
Usage : python3 noeuds.py <art.html absolu> <id> [<id> ...]"""
import asyncio, sys
from playwright.async_api import async_playwright
JS = '''async(id)=>{ let gr=null; STYLE_FAMILIES.forEach(f=>f.grids.forEach(x=>{ if(x.id===id){gr=x;_currentFamily=f;} }));
  if(!gr) return "absente";
  _loadGridOntoBoard(gr); initAudio();
  const P=Object.getPrototypeOf(audioCtx); const cnt={}; let autom=0;
  Object.getOwnPropertyNames(BaseAudioContext.prototype).filter(k=>k.startsWith("create")).forEach(k=>{
    const o=BaseAudioContext.prototype[k]; BaseAudioContext.prototype[k]=function(){ cnt[k]=(cnt[k]||0)+1; return o.apply(this,arguments); }; });
  ["setValueAtTime","linearRampToValueAtTime","exponentialRampToValueAtTime","setTargetAtTime"].forEach(k=>{
    const o=AudioParam.prototype[k]; AudioParam.prototype[k]=function(){ autom++; return o.apply(this,arguments); }; });
  _gridGuitarOn=true; _gridBassOn=true; _gridDrumsOn=true; _gridNappeOn=true; _gridChoeurOn=true; _gridSoloOn=true; _gridPhraseOn=true;
  const btn=document.createElement("button"); document.body.appendChild(btn);
  toggleGridPlay(gr,btn); await new Promise(r=>setTimeout(r,30000)); toggleGridPlay(gr,btn);
  let tot=0; for(const k in cnt) tot+=cnt[k];
  const top=Object.entries(cnt).sort((a,b)=>b[1]-a[1]).slice(0,6).map(([k,v])=>k.replace("create","")+":"+Math.round(v/30)).join(" ");
  return "noeuds/s="+Math.round(tot/30)+"  autom/s="+Math.round(autom/30)+"  ["+top+"]"; }'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
        for gid in sys.argv[2:]:
            pg = await b.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto("file://" + sys.argv[1]); await pg.wait_for_timeout(4000)
            print(gid, await pg.evaluate(JS, gid), errs[:2], flush=True)
            await pg.close()
        await b.close()
asyncio.run(main())
