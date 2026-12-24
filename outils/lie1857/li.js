// v1857 — accords liés dans Mélodie harmonisée (Jérémy : « ça sonne, stop, ça sonne, stop… »). L'accord tient jusqu'au suivant et se fond dedans ; une note commune aux deux continue sans être rejouée.
window._lie=(function(){
  const RECOUV=.2; let act=[];
  const val=(g,t)=>{ const v=g.gain.value; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(v,t); };
  // une voix de t0 à t1 ; elle déborde un peu sur la suivante, puis s'éteint en douceur
  function voix(m,t0,t1,tau,att){ const id=_voixEcran("cm",null), fin=t1+RECOUV; if(id){ const x=_nappEchVoix(id,m,t0,fin-t0,1); if(x){ const o={m,id,g:x.g,fin,boucle:x.boucle,arret:t=>x.src.stop(t)}; o.finir=(f,ta)=>{ o.fin=f; x.g.gain.setTargetAtTime(0,f,ta); x.src.stop(f+ta*8); }; act.push(o); x.src.addEventListener("ended",()=>{ act=act.filter(y=>y!==o); }); return o; } }
    const f=midiToFreq(m), g=audioCtx.createGain(), lp=audioCtx.createBiquadFilter(), sub=audioCtx.createGain(), ch=audioCtx.createGain(), O=[["triangle",-4],["triangle",4],["sine",0]].map(([ty,d])=>{ const x=audioCtx.createOscillator(); x.type=ty; x.frequency.value=f; x.detune.value=d; return x; }); lp.type="lowpass"; lp.frequency.value=Math.min(1400,f*2.2+300); lp.Q.value=.3; sub.gain.value=.25; ch.gain.value=.3; O[0].connect(lp); O[1].connect(ch); ch.connect(lp);   /* le second, plus discret : à force égale, les deux s'annulaient une fois par seconde */ O[2].connect(sub); sub.connect(lp); lp.connect(g); g.connect(_outBus());
    g.gain.setValueAtTime(0,t0); g.gain.linearRampToValueAtTime(.2,t0+(att||.14)); g.gain.setTargetAtTime(.14,t0+(att||.14),.6); O.forEach(x=>x.start(t0)); const o={m,id:null,g,fin,boucle:true,arret:t=>O.forEach(x=>x.stop(t))}; o.finir=(f1,ta)=>{ o.fin=f1; g.gain.setTargetAtTime(0,f1,ta); o.arret(f1+ta*8); }; o.finir(fin,tau||.16); act.push(o); O[0].onended=()=>{ act=act.filter(y=>y!==o); try{ g.disconnect(); }catch(e){} }; return o; }
  // en direct : l'accord suivant prend la place de celui qui sonne
  function accord(midis,dur,dernier){ initAudio(); if(audioCtx.state!=="running") audioCtx.resume(); const t=audioCtx.currentTime+.02, id=_voixEcran("cm",null), M=[...new Set(midis.filter(m=>typeof m==="number"))].sort((a,b)=>a-b), tau=dernier?.5:.16, d=dernier?dur*1.15:dur;
    const garde=act.filter(o=>o.fin>t&&o.boucle&&o.id===id&&M.includes(o.m)&&!o.part); act.filter(o=>!garde.includes(o)&&!o.part).forEach(o=>{ o.part=true; try{ val(o.g,t); o.finir(t+.06,.16); }catch(e){} });
    garde.forEach(o=>{ val(o.g,t); if(!o.id) o.g.gain.setTargetAtTime(.14,t,.3); o.finir(t+d+RECOUV,tau); }); M.filter(m=>!garde.some(o=>o.m===m)).forEach((m,k)=>voix(m,t+k*.008,t+d,tau)); }
  // d'avance : une suite de notes [m, début, fin] en temps audio ; lier = les notes qui se suivent à la même hauteur n'en font qu'une
  function suite(L,lier){ const P=[]; [...L].sort((a,b)=>a[1]-b[1]).forEach(([m,a,b])=>{ const p=lier&&P.find(x=>x[0]===m&&Math.abs(x[2]-a)<.05); if(p) p[2]=b; else P.push([m,a,b]); }); P.forEach(([m,a,b])=>voix(m,a,b,.16,.07)); }
  function taire(){ if(!audioCtx) return; const t=audioCtx.currentTime; act.forEach(o=>{ try{ o.g.gain.cancelScheduledValues(t); if(o.g.gain.value>0&&o.fin>t) o.g.gain.setValueAtTime(o.g.gain.value,t); o.g.gain.linearRampToValueAtTime(0,t+.06); o.arret(t+.08); }catch(e){} }); act=[]; }
  { const a=_cmKillPads; _cmKillPads=function(){ taire(); return a.apply(this,arguments); }; }
  return {accord,suite,taire,voix:()=>act.map(o=>o.m)};
})();
