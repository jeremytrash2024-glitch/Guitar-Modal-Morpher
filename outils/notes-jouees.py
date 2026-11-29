import asyncio,json,sys
from playwright.async_api import async_playwright
JS=r'''async ([id,sec])=>{ const N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"];
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 _nappeLock=true; _gridNappeOn=true; _gridChoeurOn=false;
 _loadGridOntoBoard(gr); initAudio(); const btn=document.createElement("button"); document.body.appendChild(btn);
 const log=[]; const t0={v:null};
 let CC='?'; const cur=()=>CC; const oe=_gridBassEventsForBar; window._gridBassEventsForBar=_gridBassEventsForBar=function(ch,o){ CC=ch.name; return oe.apply(this,arguments); }; const on=_scheduleNappeBar; window._scheduleNappeBar=_scheduleNappeBar=function(a,ch){ CC=ch.name; return on.apply(this,arguments); };
 const ob=_playGridBass; window._playGridBass=_playGridBass=function(m,d,r,v){ log.push(["basse",cur(),N[Math.round(m)%12]]); return ob.apply(this,arguments); };
 const ovf=voiceFn; window.voiceFn=voiceFn=function(id){ const f=ovf(id); return function(m){ if(_routeNappe && !_routeNappeVoile) log.push(["nappe",cur(),N[Math.round(m)%12]]); return f.apply(this,arguments); }; };
 toggleGridPlay(gr,btn); await new Promise(r=>setTimeout(r,sec*1000)); try{ toggleGridPlay(gr,btn); }catch(e){}
 const agg={}; log.forEach(([k,c,n])=>{ const key=k+" "+c; (agg[key]=agg[key]||new Set()).add(n); });
 return Object.entries(agg).map(([k,s])=>k+" : "+[...s].join(" ")); }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page(); await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
        for g in sys.argv[2:]:
            print("==",g); [print(" ",x) for x in await pg.evaluate(JS,[g,35])]
        await b.close()
asyncio.run(main())
