# v1510 : trémolo copié sur le Sweep (Jérémy : « ça fait comme des notes longues, pas d'attaques aller/retour, pourquoi ne pas copier le son Sweep ? »)
import sys
src, dst, NIV = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding="utf-8").read()
a = s.index("  if(_geste && _geste.trem && tenue>0.2){")
fin = "(t-audioCtx.currentTime+tenue+1)*1000); }catch(e){} }"
b = s.index(fin, a) + len(fin)
neuf = '''  if(_geste && _geste.trem && tenue>0.2){ try{
    /* v1510 : comme le Sweep, chaque coup est une vraie note, rejouée depuis le début de l'échantillon avec sa propre attaque.
       Sextolets (6 coups par temps, ≈ 10/s à 96 BPM, choix de Jérémy). Aller plus fort, retour plus doux, un rien d'imprécision de main.
       Chaque coup sonne jusqu'au suivant, puis s'éteint en 30 ms : la corde refrappée étouffe la précédente, sans trou ni empilement. */
    g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(0,t);   // la note tenue d'origine se tait, les coups la remplacent
    const rate=src.playbackRate.value, bs=60/((typeof backingBpm==="number" && backingBpm>0)?backingBpm:96), p=bs/6, n=Math.max(1,Math.round(tenue/p)), L=lvl*NIVTREM, entree=_guitEchEntree(id,dest);
    for(let k=0;k<n;k++){ const aller=(k%2===0), tk=t+k*p+(k?(Math.random()-0.5)*0.008:0), v=L*(aller?1:0.7)*(0.94+Math.random()*0.12), dern=(k===n-1), fin=dern?tk+p+0.18:tk+p;
      const s2=audioCtx.createBufferSource(), g2=audioCtx.createGain(); s2.buffer=b; s2.playbackRate.value=rate;
      g2.gain.setValueAtTime(0,tk); g2.gain.linearRampToValueAtTime(v,tk+0.0015); g2.gain.setValueAtTime(v,fin); g2.gain.exponentialRampToValueAtTime(0.0001,fin+0.03);
      s2.connect(g2); g2.connect(entree); s2.start(tk,deb); s2.stop(fin+0.035); s2.onended=()=>{ try{ g2.disconnect(); s2.disconnect(); }catch(e){} }; }
  }catch(e){} }'''.replace("NIVTREM", NIV)
s = s[:a] + neuf + s[b:]
s = s.replace('["rock-echhong-double-harm","trémolo surf v1509 (médiator refrappé, Solo plus fort)"],', '["rock-echhong-double-harm","trémolo surf v1510 (aller-retour comme le Sweep)"],')
open(dst, "w", encoding="utf-8").write(s)
print("ok")
