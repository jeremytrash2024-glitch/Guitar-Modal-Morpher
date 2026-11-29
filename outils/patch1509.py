# v1509 : trémolo avec une vraie attaque de médiator à chaque coup (Jérémy : « on dirait quelqu'un qui fait vibrer sa gorge »)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
a = s.index("  if(_geste && _geste.trem && tenue>0.2){")
b = s.index("\n", s.index("g.gain.setValueAtTime(L*0.22,t+n*p)", a))
neuf = '''  if(_geste && _geste.trem && tenue>0.2){ try{ const L=lvl*1.25, p=0.068, n=Math.max(1,Math.floor(tenue/p)), rate=src.playbackRate.value; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(0.0001,t);
    for(let k=0;k<n;k++){ const tk=t+k*p, acc=(k%2===0)?1:0.85; g.gain.setValueAtTime(L*0.5,tk); g.gain.linearRampToValueAtTime(L*acc,tk+0.004); g.gain.exponentialRampToValueAtTime(L*0.5,tk+p-0.003); }
    g.gain.setValueAtTime(L*0.5,t+n*p); g.gain.linearRampToValueAtTime(0.0001,t+n*p+rel);
    /* v1509 : la corde est vraiment refrappée. À chaque coup, l'attaque de l'échantillon (40 ms, aigus seulement) repart sur la note tenue :
       le petit clic et l'éclat du médiator, au lieu d'un simple volume qui ondule (« on dirait une gorge qui vibre »). Rampe de 2 ms : pas de clic numérique. */
    const hp=audioCtx.createBiquadFilter(); hp.type="highpass"; hp.frequency.value=900; hp.Q.value=0.7; hp.connect(_guitEchEntree(id,dest));
    for(let k=0;k<n;k++){ const tk=t+k*p, acc=(k%2===0)?1:0.8, s2=audioCtx.createBufferSource(), g2=audioCtx.createGain(); s2.buffer=b; s2.playbackRate.value=rate;
      g2.gain.setValueAtTime(0,tk); g2.gain.linearRampToValueAtTime(L*acc*1.1,tk+0.002); g2.gain.exponentialRampToValueAtTime(0.0001,tk+0.042);
      s2.connect(g2); g2.connect(hp); s2.start(tk,deb); s2.stop(tk+0.046); s2.onended=()=>{ try{ g2.disconnect(); s2.disconnect(); }catch(e){} }; }
    setTimeout(()=>{ try{ hp.disconnect(); }catch(e){} }, (t-audioCtx.currentTime+tenue+1)*1000); }catch(e){} }'''
s = s[:a] + neuf + s[b:]
open(dst, "w", encoding="utf-8").write(s)
print("ok")
