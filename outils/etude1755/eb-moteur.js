// ── Le moteur : 4 mesures par mode, A B A B, basse fretless sur la tonique, nappe, guitare folk égrenée, phrase en électrique claire.
//    Pas de batterie (choix de Jérémy). Mesures posées à l'avance sur l'horloge audio ; le manche suit (la 4e mesure glisse vers le mode suivant).
const EB_DB={basse:-10, nappe:-6.5, guit:16, phrase:11};   // mesuré (bande 300-3000 Hz, outils/mesure-etude1755.js), avant → après : basse −20,2 → −27,5, nappe −21,9 → −28,4, guitare −41,8 → −25,8, phrase −35,0 → −24,1 ; tout −20,1 dB
const EB_COUPE={basse:false, nappe:false, guit:false, phrase:false};   // pour mesurer une partie seule
let _ebPlanCourant=null, _ebProchaine=0, _ebNum=0, _ebSched=null, _ebEtat={mode:0, mesure:0};
function _ebNappeId(){ const id=(typeof _ecranNappe!=="undefined" && _ecranNappe.epb) || "chaudeE"; return (typeof NAPP_ECH!=="undefined" && NAPP_ECH[id]) ? id : null; }
const _ebGain=k=>Math.pow(10,(EB_DB[k]||0)/20);
function _ebPlace(pc, centre){ let m=centre+((pc-centre)%12+12)%12; if(m-centre>6) m-=12; return m; }
function _ebVoixNappe(acc){   // 3 à 5 notes autour du Do#4, sans demi-ton collé
  let pcs=acc.pcs.slice(); if(!acc.slash && pcs.length>3) pcs=pcs.filter(pc=>pc!==acc.basse);
  const m=pcs.map(pc=>_ebPlace(pc,61)).sort((a,b)=>a-b);
  for(let i=1;i<m.length;i++) if(m[i]-m[i-1]<2){ m[i]+=12; m.sort((a,b)=>a-b); i=0; }
  return m.slice(0,5);
}
function _ebVoixGuitare(acc){   // égrené qui monte : la fondamentale sous l'accord de tonique, puis chaque note au-dessus de la précédente
  const out=[]; let prev;
  if(!acc.slash){ prev=_ebPlace(acc.basse,50); out.push(prev); }
  const reste=acc.pcs.filter(pc=>acc.slash || pc!==acc.basse).map(pc=>_ebPlace(pc,57)).sort((a,b)=>a-b);
  if(prev===undefined){ prev=reste[0]-3; }
  reste.forEach(m0=>{ let m=m0; while(m<=prev+2) m+=12; while(m-12>prev+2) m-=12; if(m<=72) { out.push(m); prev=m; } });
  if(acc.slash && out.length<4 && out[0]+12<=72) out.push(out[0]+12);
  return out.slice(0,5);
}
function _ebJouerGuitare(midi, t, dur, vel, elec){
  const ton=_gridGuitarTone, cr=_gridCrunch, dr=(typeof _gridDrive!=="undefined")?_gridDrive:false, src=(typeof _pedSource!=="undefined")?_pedSource:"rythme";
  try{ _gridGuitarTone=elec?"electric":"acoustic"; _gridCrunch=false; if(typeof _gridDrive!=="undefined") _gridDrive=false; if(typeof _pedSource!=="undefined") _pedSource=elec?"solo":"rythme";
    playGuitarMidi(midi, dur, Math.max(0, t-audioCtx.currentTime), vel); }
  catch(e){} finally{ _gridGuitarTone=ton; _gridCrunch=cr; if(typeof _gridDrive!=="undefined") _gridDrive=dr; if(typeof _pedSource!=="undefined") _pedSource=src; }
}
function _ebBasse(midi, t, dur, vel){
  const b=_bassTimbre; try{ _bassTimbre="fretlessReel"; _playGridBass(midi, dur, Math.max(0.02, t-audioCtx.currentTime), vel); }catch(e){} finally{ _bassTimbre=b; }
}
function _ebMesure(T, num){   // pose la mesure n° num à l'instant audio T
  const P=_ebPlanCourant, n=P.length, k=Math.floor(num/4)%n, j=num%4, M=P[k], beat=60/backingBpm, bar=4*beat;
  const acc=(j%2===0) ? M.A : M.B;
  if(!EB_COUPE.basse){ const pm=28+((M.root-4+12)%12); _ebBasse(pm, T, bar*0.98, 0.95*_ebGain("basse")); }   // Mi1 à Ré#2
  const nid=_ebNappeId();
  if(!EB_COUPE.nappe){ _ebVoixNappe(acc).forEach((m,i)=>{ if(nid) playNappeEchNote(nid, m, T+i*0.004, bar*1.02, 0.8*_ebGain("nappe")); else playPadNote(m, T+i*0.004, bar*1.02); }); }
  if(!EB_COUPE.guit){ const g=_ebVoixGuitare(acc); g.forEach((m,i)=>_ebJouerGuitare(m, T+i*beat*0.5, bar-i*beat*0.5+0.4, (i===0?0.95:0.8)*_ebGain("guit"), false)); }
  if(!EB_COUPE.phrase && (j===0 || j===2)){ const ph=(j===0) ? M.phrase1 : M.phrase2;
    ph.forEach(([m,b,d,v])=>_ebJouerGuitare(m, T+b*beat, d*beat+0.25, v*0.9*_ebGain("phrase"), true)); }
  // l'écran, quand la mesure sonne
  const dt=Math.max(0,(T-audioCtx.currentTime)*1000);
  backingTimers.push(setTimeout(()=>{ if(!backingOn) return; _ebEtat={mode:k, mesure:j}; _ebEcran(k, j, bar); }, dt));
}
let _ebTick=null;
function _ebEcran(k, j, bar){
  const n=appState.chain.length;
  if(_ebTick){ clearInterval(_ebTick); _ebTick=null; }   // la glissade de la mesure d'avant s'arrête ici
  if(j===0){
    appState.chainStep=Math.min(k, n-2); syncSegmentFromChain();
    renderChain(); renderChords(); renderNps(); updateAnalysis(); updateDroneFrequency();
    const segs=Math.max(1,n-1); updateMorphUI(Math.min(100, k/segs*100));   // le curseur Morph est global à la chaîne
    perfIdx=k; updatePerfDisplay(appState.chain[k], appState.chain[(k+1)%n], appState.chain[(k-1+n)%n]);
  }
  if(j===3 && k<n-1){   // la 4e mesure : le manche glisse vers le mode suivant
    const t0=performance.now();
    const tick=setInterval(()=>{ if(!backingOn || _ebTick!==tick){ clearInterval(tick); return; } const p=Math.min(100, Math.round((performance.now()-t0)/(bar*1000)*100)); updateMorphUI((k+p/100)/Math.max(1,n-1)*100); if(p>=100){ clearInterval(tick); _ebTick=null; } },80);
    _ebTick=tick; backingTimers.push(tick);
  }
  if(typeof _ebCarte==="function") _ebCarte();
}
function _ebPlanifier(){
  if(!backingOn || !_ebPlanCourant) return;
  const bar=4*60/backingBpm;
  while(_ebProchaine < audioCtx.currentTime+0.35){ _ebMesure(_ebProchaine, _ebNum); _ebNum++; _ebProchaine+=bar; }
}
function startBacking(){
  initAudio();
  backingOn=true;
  ["backingBtn","perfBackingBtn"].forEach(id=>{ const btn=document.getElementById(id); if(btn) btn.innerHTML="&#9632; Stop"; });
  _ebPlanCourant=_ebPlan(appState.chain); _ebNum=0; _ebEtat={mode:0, mesure:0};
  const attente=[];
  const prend=p=>{ if(p && typeof p.then==="function") attente.push(p); };
  try{ ["acier","claire"].forEach(id=>{ const p=_guitEchPrepare(id), s=_guitEch[id]; if(p && !(s && s.fini)) attente.push(p); }); }catch(e){}
  try{ const p=_bassEchPrepare("fretlessReel"), s=_bassEch.fretlessReel; if(p && !(s && s.fini)) attente.push(p); }catch(e){}
  try{ const nid=_ebNappeId(); if(nid){ const p=_nappEchPrepare(nid), s=_nappEch[nid]; if(p && !(s && s.fini)) attente.push(p); } }catch(e){}
  const enRoute=(typeof _sonsVol!=="undefined") ? Array.from(_sonsVol.values()) : []; enRoute.forEach(p=>attente.push(p));
  const jeton=++_ebJeton;
  const lancer=()=>{ try{ _sonsMessage(false); }catch(e){} if(!backingOn || jeton!==_ebJeton) return;
    _ebProchaine=audioCtx.currentTime+0.12; _ebPlanifier();
    _ebSched=setInterval(_ebPlanifier, 60); backingTimers.push(_ebSched); };
  if(!attente.length) lancer();
  else { if(enRoute.length){ try{ _sonsMessage(true); }catch(e){} } Promise.race([Promise.all(attente), new Promise(r=>setTimeout(r, enRoute.length?15000:2000))]).then(lancer); }
  if(typeof _ebCarte==="function") _ebCarte();
}
let _ebJeton=0;
// La carte 4 de l'Étude : les deux accords de chaque mode, celui qui sonne en gras.
function _ebCarte(){
  const box=document.getElementById("epVamp"); if(!box) return;
  let P; try{ P=_ebPlan(appState.chain); }catch(e){ box.innerHTML=""; return; }
  const fr=s=>(typeof _accFr==="function") ? _accFr(s) : s;
  box.innerHTML=P.map((M,k)=>{ const on=backingOn && _ebEtat.mode===k, a=on && _ebEtat.mesure%2===0, b=on && !a;
    return `<div class="ep-vamp${on?" on":""}"><span class="ep-vamp-m">${modeOf(M.ref).name}</span><span class="ep-vamp-a${a?" joue":""}">${fr(M.A.nom)}</span><span class="ep-vamp-f">↔</span><span class="ep-vamp-a${b?" joue":""}">${fr(M.B.nom)}</span></div>`; }).join("");
}
