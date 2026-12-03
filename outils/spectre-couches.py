import asyncio, sys, json, base64, numpy as np
from playwright.async_api import async_playwright
JS=r'''async ([id,sec,bus])=>{
 let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id){gr=x; _currentFamily=f;} }));
 _loadGridOntoBoard(gr); initAudio(); _gridNappeOn=NAP; _nappeLock=true; _gridChoeurOn=CHO;
 const src= bus==="master" ? _amBus().master : _amBus()[bus];
 const sp=audioCtx.createScriptProcessor(4096,1,1); const z=audioCtx.createGain(); z.gain.value=0; src.connect(sp); sp.connect(z); z.connect(audioCtx.destination);
 const chunks=[]; let t0=null; sp.onaudioprocess=e=>{ if(t0===null) t0=e.playbackTime; chunks.push(new Float32Array(e.inputBuffer.getChannelData(0))); };
 const C=[]; const btn=document.createElement("button"); document.body.appendChild(btn);
 const b0=_playGridBass; window._playGridBass=function(m,d,r,v){ C.push(audioCtx.currentTime+r); return b0(m,d,r,v); };
 toggleGridPlay(gr,btn); _gridNappeOn=NAP; _gridChoeurOn=CHO;
 await new Promise(r=>setTimeout(r,sec*1000)); toggleGridPlay(gr,btn); sp.disconnect();
 const n=chunks.reduce((a,c)=>a+c.length,0), all=new Float32Array(n); let o=0; chunks.forEach(c=>{all.set(c,o); o+=c.length;});
 const u8=new Uint8Array(all.buffer); let s=""; for(let i=0;i<u8.length;i+=32768) s+=String.fromCharCode.apply(null,u8.subarray(i,i+32768));
 const k=gr.chords.map(c=>{const p=kvParseChord(c.name); return {name:c.name,beats:c.beats,pcs:p.iv.map(x=>(p.root+x)%12)};});
 return {sr:audioCtx.sampleRate, t0, first:C[0], tempo:gr.tempo, chords:k, data:btoa(s), nappe:_gridNappeOn, choeur:_gridChoeurOn};
}'''
N=["Do","Do#","Ré","Ré#","Mi","Fa","Fa#","Sol","Sol#","La","La#","Si"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page()
        await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(6000)
        r=await pg.evaluate(JS.replace('NAP',sys.argv[5]).replace('CHO',sys.argv[6]),[sys.argv[2],float(sys.argv[3]),sys.argv[4]]); await b.close()
    print("nappe",r['nappe'],"choeur",r['choeur'])
    sr=r['sr']; x=np.frombuffer(base64.b64decode(r['data']),dtype=np.float32); spb=60/r['tempo']
    t=r['first']-r['t0']+float(sys.argv[5]) if False else r['first']-r['t0']
    for c in r['chords']*2:
        d=c['beats']*spb; a,z=int((t+0.3)*sr),int((t+d-0.15)*sr); t+=d
        if z>len(x): break
        seg=x[a:z]; F=np.abs(np.fft.rfft(seg*np.hanning(len(seg)))); f=np.fft.rfftfreq(len(seg),1/sr)
        m=(f>90)&(f<2000); F2=np.where(m,F,0); top=F2.max(); out=[]
        for _ in range(14):
            i=int(np.argmax(F2)); 
            if F2[i]<top*0.12: break
            midi=69+12*np.log2(f[i]/440); n=int(round(midi)); ct=round((midi-n)*100)
            tag="" if (n%12 in c['pcs'] and abs(ct)<20) else "  <<<"
            out.append(f"{N[n%12]}{n//12-1}({ct:+d}c,{20*np.log10(F2[i]/top):.0f}dB){tag}")
            w=max(3,int(len(seg)/sr*6)); F2[max(0,i-w):i+w]=0
        print(f"{c['name']:6s}", " ".join(out))
asyncio.run(main())
