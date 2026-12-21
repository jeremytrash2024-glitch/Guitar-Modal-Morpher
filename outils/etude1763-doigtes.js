// v1763 — PLEIN ÉCRAN : LES DIAGRAMMES DES DEUX ACCORDS DU MODE (choix de Jérémy : doigtés tirés des grilles, les deux côte à côte).
// Aucun doigté calculé : la réserve est faite des doigtés déjà écrits dans l'app (voicing:"…" des grilles et des Couleurs modales),
// sans corde à vide, main dans 4 cases. Un accord trouve un doigté si les notes du doigté, lues depuis sa note grave, sont exactement
// celles de l'accord (quinte en plus ou en moins admise) ; un accord sur la basse (Si/La) prend une triade de la réserve.
// Sans doigté dans la réserve : le nom seul.
let _ebReserve=null;
function _ebReserveDoigtes(){
  if(_ebReserve) return _ebReserve;
  const T=[40,45,50,55,59,64], vu=new Set(), out=[];
  let src=""; try{ src=document.documentElement.innerHTML; }catch(e){}
  const re=/voicing:"([x0-9]+(?:-[x0-9]+){5})"/g; let m;
  while((m=re.exec(src))){
    const f=m[1].split("-").map(x=>x==="x"?null:+x); if(f.includes(0) || f.filter(x=>x!==null).length<3) continue;
    const nums=f.filter(x=>x!==null), mn=Math.min(...nums), mx=Math.max(...nums); if(mx-mn>3) continue;
    const forme=f.map(x=>x===null?"x":x-mn).join("-"); if(vu.has(forme)) continue; vu.add(forme);
    const midis=f.map((x,i)=>x===null?null:T[i]+x).filter(x=>x!==null), bas=Math.min(...midis);
    const rel=[...new Set(midis.map(x=>((x-bas)%12+12)%12))].sort((a,b)=>a-b);
    out.push({f, mn, bas:bas%12, rel:rel.join(",")});
  }
  _ebReserve=out; return out;
}
function _ebDoigte(acc, pres){   // acc : {pcs, basse, slash} ; pres : case moyenne du doigté voisin (pour garder la main au même endroit)
  const R=_ebReserveDoigtes(), r=acc.basse;
  const cles=[];   // [ensemble relatif à la note grave, note grave visée, rang]
  if(!acc.slash){ const s=[...new Set(acc.pcs.map(pc=>((pc-r)%12+12)%12))]; const k=x=>[...new Set(x)].sort((a,b)=>a-b).join(",");
    cles.push([k(s), r, 0]); if(!s.includes(7)) cles.push([k(s.concat(7)), r, 1]); else cles.push([k(s.filter(x=>x!==7)), r, 1]); }
  else { const rt=acc.pcs[0], q=((acc.pcs[1]-rt)%12+12)%12;   // la triade, sa fondamentale en bas puis ses renversements
    const tri=q===4?[0,4,7]:q===3?[0,3,7]:[0,q,((acc.pcs[2]-rt)%12+12)%12];
    cles.push([tri.join(","), rt, 0]);
    const inv1=[0, (tri[2]-tri[1]+12)%12, (12-tri[1])%12].sort((a,b)=>a-b), inv2=[0, (12-tri[2])%12, (tri[1]-tri[2]+12)%12].sort((a,b)=>a-b);
    cles.push([inv1.join(","), (rt+tri[1])%12, 1]); cles.push([inv2.join(","), (rt+tri[2])%12, 1]); }
  let best=null;
  cles.forEach(([cle, bas, rang])=>R.forEach(d=>{ if(d.rel!==cle) return;
    const dec0=((bas-d.bas)%12+12)%12;
    [dec0-12, dec0, dec0+12].forEach(dec=>{ const f=d.f.map(x=>x===null?null:x+dec), nums=f.filter(x=>x!==null), mn=Math.min(...nums), mx=Math.max(...nums);
      if(mn<2 || mx>15) return;   // ni barré en case 1, ni trop haut
      const moy=nums.reduce((a,b)=>a+b,0)/nums.length, sc=rang*10 + (pres!=null ? Math.abs(moy-pres) : Math.abs(moy-6.5));
      if(!best || sc<best.sc) best={sc, f, moy}; }); }));
  return best;
}
function _ebPerfDiagrammes(){
  const diag=document.getElementById("perfDiagram"); if(!diag || !perfActive) return;
  diag.innerHTML=""; if(appState.chain.length<2 || typeof _ebPlan!=="function") return;
  const P=(backingOn && _ebPlanCourant) ? _ebPlanCourant : _ebPlan(appState.chain), k=Math.max(0,Math.min(P.length-1,perfIdx)), M=P[k];
  const fr=x=>(typeof _accFr==="function")?_accFr(x):x;
  const dA=_ebDoigte(M.A, null), dB=_ebDoigte(M.B, dA ? dA.moy : null);
  [[M.A,dA,"A"],[M.B,dB,"B"]].forEach(([acc,d,lettre])=>{
    const c=document.createElement("div"); c.className="perf-acc"; c.dataset.acc=lettre;
    const t=document.createElement("div"); t.className="perf-acc-nom"; t.textContent=fr(acc.nom); c.appendChild(t);
    if(d){ const v=d.f.map(x=>({fret:x})); c.appendChild(buildChordDiagramSVG(v,{rootString:v.findIndex(o=>o.fret!==null)})); }
    else { const s=document.createElement("div"); s.className="perf-acc-sans"; s.textContent="pas de doigté écrit"; c.appendChild(s); }
    diag.appendChild(c); });
  _ebPerfSurbrillance();
}
function _ebPerfSurbrillance(){
  const diag=document.getElementById("perfDiagram"); if(!diag) return;
  const joue=backingOn ? (_ebEtat.mesure%2===0 ? "A" : "B") : null;
  diag.querySelectorAll(".perf-acc").forEach(c=>c.classList.toggle("joue", c.dataset.acc===joue));
  const now=document.getElementById("perfChordNow"), el=diag.querySelector('.perf-acc[data-acc="'+(joue||"A")+'"] .perf-acc-nom');
  if(now && el) now.textContent=el.textContent;   // le titre : l'accord qui sonne (les deux sont dessous)
}
