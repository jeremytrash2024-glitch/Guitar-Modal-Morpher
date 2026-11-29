import asyncio,json,sys,base64,numpy as np
from playwright.async_api import async_playwright
N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
JS=open('/tmp/rec.py').read().split("JS=r'''")[1].split("'''")[0]
async def rec(pg,g,sec):
    r=await pg.evaluate(JS,[g,sec]); sr=r['sr']
    return sr,{k:np.frombuffer(base64.b64decode(r[k]),dtype=np.float32) for k in ['guitar','piano','bass','master']}
INFO=r'''(id)=>{ let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id) gr=x; }));
 return {tempo:gr.tempo, chords:gr.chords.map(c=>{ const k=kvParseChord(c.name); const open=[40,45,50,55,59,64];
   const vm=c.voicing.split("-").map((x,s)=>x==="x"?null:(open[s]+(+x))%12).filter(x=>x!==null);
   return {name:c.name, beats:c.beats, pcs:[...new Set((k?k.iv.map(x=>(k.root+x)%12):[]).concat(vm).concat(k&&k.bass!=null?[k.bass]:[]))]}; })}; }'''
def spec(x,sr,t0,t1):
    seg=x[int(t0*sr):int(t1*sr)]; w=np.hanning(len(seg)); F=np.abs(np.fft.rfft(seg*w)); f=np.fft.rfftfreq(len(seg),1/sr); return f,F
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=await b.new_page(); await pg.goto("file://"+sys.argv[1]); await pg.wait_for_timeout(5000)
        for g in sys.argv[2:]:
            info=await pg.evaluate(INFO,g); spb=60/info['tempo']; tot=sum(c['beats'] for c in info['chords'])*spb
            sr,B=await rec(pg,g,min(tot+1,40))
            lv={k:round(20*np.log10(np.sqrt(np.mean(v**2))+1e-9),1) for k,v in B.items()}
            print("==",g,lv)
            t=0.12
            for c in info['chords']:
                d=c['beats']*spb; a,z=t+0.25,t+d-0.1; t+=d
                if z>len(B['master'])/sr: break
                f,F=spec(B['master'],sr,a,z); m=(f>250)&(f<2500); F2=np.where(m,F,0); top=F2.max()
                bad=[]
                for _ in range(10):
                    i=int(np.argmax(F2)); 
                    if F2[i]<top*0.18: break
                    fr=f[i]; midi=69+12*np.log2(fr/440); n=int(round(midi)); c_=(midi-n)*100; pc=n%12
                    # which bus has it strongest
                    who=max(['guitar','piano','bass'],key=lambda k: spec(B[k],sr,a,z)[1][i])
                    if pc not in c['pcs'] or abs(c_)>25: bad.append(f"{N[pc]}{n//12-1}({c_:+.0f}c,{20*np.log10(F2[i]/top):.0f}dB,{who})")
                    F2[max(0,i-int((z-a)*12)):i+int((z-a)*12)]=0
                print(f"  {c['name']:10s} accord {' '.join(N[x] for x in sorted(c['pcs']))} | hors accord/faux: {', '.join(bad) or '—'}")
        await b.close()
asyncio.run(main())
