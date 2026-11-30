// v1540 — SOLO EN ARPÈGES, 5 NIVEAUX (Jérémy, d'après « 5 níveis de arpejos ») : 3e mode du Solo, sur toutes les grilles.
//   1 fondamentale : chaque accord repart de sa fondamentale et monte/descend l'arpège (1-3-5-7) sur une octave.
//   2 note proche : chaque accord commence sur SA note la plus proche de la dernière note jouée (on relie les accords).
//   3 triades + motifs : cellules de deux temps qui tournent — tétrade, triade du haut (3-5-7) descendante, motif 1-3-5-3.
//   4 approche chromatique : la ligne du niveau 2, chaque note d'arrivée (sur le temps) préparée par un demi-ton voisin.
//   5 motifs mélodiques : cellules de deux temps — 1-2-3-5, encerclement de la cible suivante (gamme au-dessus, demi-ton dessous), gamme qui descend.
//   Le niveau est fixe (1 à 5) ou « auto » (un niveau de plus à chaque tour) ; le rythme est réglable (auto = croches, noires au-dessus de 130).
const ARP_NIVEAUX=[[1,"fondamentale"],[2,"note proche"],[3,"triades + motifs"],[4,"approche chromatique"],[5,"motifs mélodiques"]];
const ARP_RYTHMES=[["auto","auto"],["noires","noires"],["croches","croches"],["triolets","triolets"]];
var _soloArpNiv="auto", _soloArpRythme="auto", _arpNivCourant=1, _arpLigne=null, _arpPrev=64;
try{ const a=localStorage.getItem("gmmArpNiv"); if(a==="auto") _soloArpNiv="auto"; else if(/^[1-5]$/.test(a||"")) _soloArpNiv=+a;
  const r=localStorage.getItem("gmmArpRythme"); if(ARP_RYTHMES.some(x=>x[0]===r)) _soloArpRythme=r; }catch(e){}
function _arpNivTexte(){ const n=_soloArpNiv==="auto" ? _arpNivCourant : _soloArpNiv; const l=(ARP_NIVEAUX.find(x=>x[0]===n)||["",""])[1];
  return _soloArpNiv==="auto" ? "Arpèges solo : auto · "+n+" "+l : "Arpèges solo : "+n+" "+l; }
function _arpRythmeTexte(){ return "Rythme solo : "+(ARP_RYTHMES.find(x=>x[0]===_soloArpRythme)||["","auto"])[1]; }
function _arpCycleNiv(){ const o=["auto",1,2,3,4,5]; _soloArpNiv=o[(o.indexOf(_soloArpNiv)+1)%o.length]; try{ localStorage.setItem("gmmArpNiv",String(_soloArpNiv)); }catch(e){} }
function _arpCycleRythme(){ const i=ARP_RYTHMES.findIndex(x=>x[0]===_soloArpRythme); _soloArpRythme=ARP_RYTHMES[(i+1)%ARP_RYTHMES.length][0]; try{ localStorage.setItem("gmmArpRythme",_soloArpRythme); }catch(e){} }
function _arpIntervalles(nom){   // la tétrade lue dans le NOM de l'accord (pas dans le doigté, qui peut omettre la quinte ou la fondamentale)
  const q=String(nom||"").split("/")[0].replace(/^[A-G][#b]?/,""), qs=q.replace(/add\d+/g,"").replace(/\([^)]*\)/g,"");
  if(/^5$/.test(qs)) return [0,7];
  const hd=/ø|m7b5/.test(q), dim=/dim|°/.test(q), min=/^m(?!aj)/.test(qs)||/^-/.test(qs);
  const t3=/sus2/.test(qs) ? 2 : /sus/.test(qs) ? 5 : (min||dim||hd) ? 3 : 4;
  const t5=(hd||dim||/b5/.test(qs)) ? 6 : (/aug|\+|#5|alt/.test(qs)) ? 8 : 7;
  let t7=null;
  if(/maj|Maj|Δ|M7|M9/.test(q)) t7=11;
  else if(/dim7|°7/.test(qs)) t7=9;
  else if(/(^|[^b#1])6/.test(qs)) t7=9;
  else if(/7|9|11|13|ø|alt/.test(qs)) t7=10;
  const out=[0,t3,t5]; if(t7!==null) out.push(t7); return out;
}
function _arpPas(beatSec){ if(_soloArpRythme==="noires") return 1; if(_soloArpRythme==="croches") return 0.5; if(_soloArpRythme==="triolets") return 1/3;
  return (60/beatSec)>=130 ? 1 : 0.5; }
function _arpMidis(pcs, lo, hi){ const s=new Set(pcs.map(p=>((p%12)+12)%12)), out=[]; for(let m=lo;m<=hi;m++) if(s.has(m%12)) out.push(m); return out; }
function _arpProche(arr, m){ let b=arr[0]; arr.forEach(x=>{ if(Math.abs(x-m)<Math.abs(b-m) || (Math.abs(x-m)===Math.abs(b-m) && x<b)) b=x; }); return b; }
function _arpPas1(arr, m, dir){ if(dir>0){ const x=arr.find(v=>v>m); return x!==undefined ? x : m; } const y=[...arr].reverse().find(v=>v<m); return y!==undefined ? y : m; }
function _arpMarche(arr, depart, n, dir0, span){   // aller-retour sur l'arpège : « span » notes puis on tourne, et on tourne aux bords
  const out=[]; let m=depart, dir=dir0||1, k=0;
  for(let i=0;i<n;i++){ out.push(m); k++;
    let nx=_arpPas1(arr,m,dir); if(nx===m || k>=span){ dir=-dir; k=0; nx=_arpPas1(arr,m,dir); }
    m=nx; }
  return out;
}
function _arpConstruire(ch, gr, chordIdx, beatSec, niv){
  const r=_degRootPc(String((ch&&ch.name)||"").split("/")[0]); if(!r) return [];
  const iv=_arpIntervalles(ch.name), pcs=iv.map(i=>(r.pc+i)%12);
  let sc=_soloScalePcs(ch,gr); if(sc.length>=12) sc=[0,2,4,5,7,9,11].map(x=>(r.pc+x)%12); pcs.forEach(p=>{ if(!sc.includes(p)) sc.push(p); });
  const beats=(typeof ch.beats==="number" && ch.beats>0) ? ch.beats : 4, pas=_arpPas(beatSec), n=Math.max(1,Math.round(beats/pas)), parTemps=Math.round(1/pas);
  const lo=52, hi=84, T=_arpMidis(pcs,lo,hi), S=_arpMidis(sc,lo,hi);
  const nxt=(gr && gr.chords && gr.chords.length) ? gr.chords[(chordIdx+1)%gr.chords.length] : null, rn=nxt ? _degRootPc(String(nxt.name||"").split("/")[0]) : null;
  const Tn=rn ? _arpMidis(_arpIntervalles(nxt.name).map(i=>(rn.pc+i)%12),lo,hi) : T;
  const prev=Math.max(lo+3,Math.min(hi-3,_arpPrev)), dir0=prev<66 ? 1 : -1, span=Math.max(3,iv.length);
  let L;
  if(niv===1){ const R=_arpMidis([r.pc],lo,hi-7); L=_arpMarche(T,_arpProche(R,prev),n,1,span); }
  else if(niv===2 || niv===4){ L=_arpMarche(T,_arpProche(T,prev),n,dir0,span);
    if(niv===4){ const appr=(cible,avant)=>{ let x=cible+(cible>=avant ? -1 : 1); if(x===avant) x=cible+(cible>=avant ? 1 : -1); return x; };
      for(let i=2;i<n;i++){ if(i%(parTemps*2)===0 && parTemps>1) L[i-1]=appr(L[i],L[i-2]); }
      const fin=_arpProche(Tn,L[n-1]); if(n>=2) L[n-1]=appr(fin,L[n-2]); } }
  else {   // 3 et 5 : cellules de deux temps (3 = notes de l'accord seulement ; 5 = gamme et demi-tons en plus)
    const k=Math.max(1,parTemps*2), sUp=m=>_arpPas1(S,m,1), sDn=m=>_arpPas1(S,m,-1), tUp=m=>_arpPas1(T,m,1), tDn=m=>_arpPas1(T,m,-1);
    L=[]; let cur=prev, c=0, debPrec=null;
    while(L.length<n){ const kk=Math.min(k,n-L.length), dernier=(L.length+kk>=n), typ=c%3, cell=[];
      let t0=_arpProche(T,cur); if(t0===debPrec) t0=(t0<66 ? tUp(t0) : tDn(t0));   // jamais deux cellules sur la même note
      const dir=t0<62 ? 1 : t0>71 ? -1 : (c%2 ? -1 : 1), tS=dir>0 ? tUp : tDn, sS=dir>0 ? sUp : sDn;   // la cellule monte en bas du manche, descend en haut
      const chaine=(m0,pas,kmax)=>{ let m=m0; while(cell.length<kmax){ cell.push(m); m=pas(m); } };
      if(niv===3){
        if(typ===0) chaine(t0,tS,kk);                                                         // tétrade (montante ou descendante)
        else if(typ===1) chaine(dir>0 ? tUp(tUp(t0)) : t0, tDn, kk);                           // triade du haut qui descend
        else { const s=[t0,tS(t0),tS(tS(t0)),tS(t0)]; for(let j=0;cell.length<kk;j++) cell.push(s[j%4]); } }   // motif 1-3-5-3
      else {
        if(typ===0){ cell.push(t0); if(cell.length<kk) cell.push(sS(t0)); chaine(tS(cell[cell.length-1]),tS,kk); }   // 1-2-3-5 (ou 5-3-2-1)
        else if(typ===1){ const X=dernier ? _arpProche(Tn,tS(t0)) : tS(tS(t0)), fin=[sUp(X),X-1];   // encerclement de la cible suivante
          let m=t0; const deb=[]; while(deb.length+fin.length<kk){ deb.push(m); m=tS(m); }
          cell.push(...(kk>=3 ? [...deb,...fin] : [t0,X-1]).slice(0,kk)); cur=X; }
        else chaine(t0,sS,kk); }                                                               // la gamme qui monte ou descend
      L.push(...cell); debPrec=t0; if(!(niv===5 && typ===1)) cur=cell[cell.length-1]; c++; }
    for(let i=1;i<L.length;i++) if(L[i]===L[i-1]){ let x=_arpPas1(T,L[i],i%2?1:-1); if(x===L[i]) x=_arpPas1(T,L[i],i%2?-1:1); L[i]=x; } }
  L=L.map(m=>{ while(m>hi) m-=12; while(m<lo) m+=12; return m; });
  _arpPrev=L[L.length-1];
  return L.map((m,i)=>({t:i*pas, dur:pas*0.92, midi:m, vel:(i%parTemps===0 ? 0.52 : 0.44)+(i===0 ? 0.06 : 0)}));
}
function _soloArpBar(ch, gr, barBeats, chordIdx, barDansAccord, debut, beatSec, tourI){
  const niv=_soloArpNiv==="auto" ? ((Math.max(0,tourI)%5)+1) : _soloArpNiv;
  if(niv!==_arpNivCourant){ _arpNivCourant=niv; if(typeof _gridSyncToggles==="function") setTimeout(()=>{ try{ _gridSyncToggles(); }catch(e){} },0); }
  if(!_arpLigne || _arpLigne.ci!==chordIdx) _arpLigne={ci:chordIdx, notes:_arpConstruire(ch,gr,chordIdx,beatSec,niv)};
  const d=(typeof debut==="number") ? debut : barDansAccord*barBeats, f=d+barBeats;
  return _arpLigne.notes.filter(e=>e.t>=d-1e-6 && e.t<f-1e-6).map((e,k)=>({beat:e.t-d, dur:e.dur, vel:e.vel, midi:e.midi, anchor:k===0, approach:false, geste:null}));
}
