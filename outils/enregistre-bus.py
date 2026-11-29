import asyncio,json,sys,base64,numpy as np
from playwright.async_api import async_playwright
JS=r'''async ([id,sec])=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 _nappeLock=true; _gridNappeOn=(window.__N!==0); _gridChoeurOn=(window.__C!==0); gr.intro=0;
 _loadGridOntoBoard(gr); initAudio(); const B=_amBus(); const ctx=audioCtx;
 const bufs={}; const taps={guitar:B.guitar, piano:B.piano, bass:B.bass, master:B.master};
 const sp={};
 for(const k in taps){ bufs[k]=[]; const p=ctx.createScriptProcessor(4096,1,1); p.onaudioprocess=e=>{ bufs[k].push(new Float32Array(e.inputBuffer.getChannelData(0))); }; taps[k].connect(p); const z=ctx.createGain(); z.gain.value=0; p.connect(z); z.connect(ctx.destination); sp[k]=p; }
 const btn=document.createElement("button"); document.body.appendChild(btn);
 const t0=ctx.currentTime; toggleGridPlay(gr,btn); await new Promise(r=>setTimeout(r,sec*1000)); try{ toggleGridPlay(gr,btn);}catch(e){}
 const out={sr:ctx.sampleRate, tempo:gr.tempo};
 for(const k in bufs){ const n=bufs[k].reduce((a,b)=>a+b.length,0); const a=new Float32Array(n); let o=0; bufs[k].forEach(b=>{a.set(b,o); o+=b.length;}); let s=""; const u=new Uint8Array(a.buffer); for(let i=0;i<u.length;i+=32768) s+=String.fromCharCode.apply(null,u.subarray(i,i+32768)); out[k]=btoa(s); }
 return out; }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page(); await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
        r=await pg.evaluate(JS,[sys.argv[2],float(sys.argv[3])])
        np.savez('/tmp/rec.npz',sr=r['sr'],tempo=r['tempo'],**{k:np.frombuffer(base64.b64decode(r[k]),dtype=np.float32) for k in ['guitar','piano','bass','master']})
        await b.close()
asyncio.run(main())
