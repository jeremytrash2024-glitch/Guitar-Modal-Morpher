import asyncio, sys, json, base64, numpy as np
from playwright.async_api import async_playwright
JS=r'''async ([id,sec])=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 _loadGridOntoBoard(gr); initAudio(); const bus=_amBus().bass;
 const sp=audioCtx.createScriptProcessor(4096,1,1); const z=audioCtx.createGain(); z.gain.value=0; bus.connect(sp); sp.connect(z); z.connect(audioCtx.destination);
 const chunks=[]; let t0=null; sp.onaudioprocess=e=>{ if(t0===null) t0=e.playbackTime; chunks.push(new Float32Array(e.inputBuffer.getChannelData(0))); };
 const B=[]; const b0=_playGridBass; window._playGridBass=function(m,d,r,v){ B.push([m, audioCtx.currentTime+r, d]); return b0(m,d,r,v); };
 const set=()=>{ _gridGuitarOn=false; _gridBassOn=true; _gridDrumsOn=false; _gridNappeOn=false; _gridSoloOn=false; _gridPhraseOn=false; };
 set(); const btn=document.createElement("button"); document.body.appendChild(btn); toggleGridPlay(gr,btn); const iv=setInterval(set,50);
 await new Promise(r=>setTimeout(r,sec*1000)); clearInterval(iv); toggleGridPlay(gr,btn); sp.disconnect();
 const n=chunks.reduce((a,c)=>a+c.length,0), all=new Float32Array(n); let o=0; chunks.forEach(c=>{all.set(c,o); o+=c.length;});
 const u8=new Uint8Array(all.buffer); let s=""; for(let i=0;i<u8.length;i+=32768) s+=String.fromCharCode.apply(null,u8.subarray(i,i+32768));
 return {sr:audioCtx.sampleRate, t0, B, data:btoa(s), reel:!!gr.basseHauteurReelle};
}'''
N=["Do","Do#","Ré","Ré#","Mi","Fa","Fa#","Sol","Sol#","La","La#","Si"]
def f0(x,sr,fmin=35,fmax=400):
    x=x-x.mean(); n=len(x); X=np.fft.rfft(x,2*n); ac=np.fft.irfft(X*np.conj(X))[:n]
    lo,hi=int(sr/fmax),int(sr/fmin); k=lo+np.argmax(ac[lo:hi])
    if 0<k<n-1: a,b,c=ac[k-1],ac[k],ac[k+1]; k=k+0.5*(a-c)/(a-2*b+c)
    return sr/k
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page()
        await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(6000)
        r=await pg.evaluate(JS,[sys.argv[2],float(sys.argv[3])]); await b.close()
    sr=r['sr']; x=np.frombuffer(base64.b64decode(r['data']),dtype=np.float32)
    def mesure(off):
      res=[]
      for m,t,d in r['B']:
        mm=m if r['reel'] else (m-12 if m-12>=28 else m)
        a=int((t-r['t0']+off+0.08)*sr); z=a+int(min(d*0.8,0.35)*sr)
        if a<0 or z>len(x) or z-a<2000: continue
        seg=x[a:z]
        if np.sqrt(np.mean(seg**2))<1e-4: continue
        sp=np.abs(np.fft.rfft((seg-seg.mean())*np.hanning(len(seg)),1<<17)); fr=np.fft.rfftfreq(1<<17,1/sr); att0=440*2**((mm-69)/12)
        E_bas=sp[(fr>att0/2*0.97)&(fr<att0/2*1.03)].max(); E_att=sp[(fr>att0*0.97)&(fr<att0*1.03)].max()
        f=f0(seg,sr); att=440*2**((mm-69)/12); c=1200*np.log2(f/att)
        c2=c-1200*round(c/1200)
        res.append((N[round(mm)%12]+str(round(mm)//12-1),round(f,1),round(c2),round(m,2),round(20*np.log10(E_bas/E_att+1e-9),1)))
      return res
    best=min((np.median([abs(e[2]) for e in mesure(o)]),o) for o in np.arange(-1.5,1.5,0.02))
    print("décalage",round(best[1],2))
    for e in mesure(best[1]): print(*e, "<<<" if abs(e[2])>25 else "")
asyncio.run(main())
