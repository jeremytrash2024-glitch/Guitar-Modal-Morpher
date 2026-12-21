// v1755 — ÉTUDE MODALE : L'ACCOMPAGNEMENT QUI FAIT ENTENDRE LA COULEUR (choix de Jérémy, 21/12)
// Avant : un accord empilé en tierces sur la tonique (La mixolydien et La lydien dominant = le même La 7), une mesure par mode,
// la gamme d'un trait au synthé. Maintenant, par mode : 4 mesures, la basse immobile sur la tonique, deux accords qui alternent
// (A B A B) et qui contiennent la note du mode, et une petite phrase identique de part et d'autre de chaque changement :
// mesures 1-2 la phrase du passage qui arrive, mesures 3-4 celle du passage qui part — seule la note qui change bouge.
// Couleurs d'un mode (par note) : 3 = arrive depuis le mode d'avant, 2 = sa couleur propre (comparée au majeur ou au mineur
// naturel), 1 = part vers le mode suivant.
const _EB_ION=[0,2,4,5,7,9,11], _EB_EOL=[0,2,3,5,7,8,10];
function _ebPcs(ref){ const r=NOTES.indexOf(refRootName(ref)); return modeOf(ref).formula.map(s=>(r+s)%12); }
function _ebPropre(f){   // couleur propre, en demi-tons depuis la tonique
  const d=ref=>f.filter(s=>!ref.includes(s)), dans=l=>l.filter(s=>f.includes(s)).slice(0,1);
  if(f.includes(4)){ const x=d(_EB_ION); return x.length ? x : dans([11,9,2]); }
  if(f.includes(3)){ const x=d(_EB_EOL); return x.length ? x : dans([8,10,9]); }
  const a=d(_EB_ION), b=d(_EB_EOL), x=(a.length && (a.length<=b.length || !b.length)) ? a : b; return x.length ? x : dans([10,11,9,8]);
}
function _ebCouleurs(chain, i){   // Map pc absolu -> poids
  const ref=chain[i], r=NOTES.indexOf(refRootName(ref)), f=modeOf(ref).formula, me=_ebPcs(ref), w=new Map();
  const pose=(pc,k)=>{ if(!w.has(pc) || w.get(pc)<k) w.set(pc,k); };
  _ebPropre(f).forEach(s=>pose((r+s)%12,2));
  if(i>0){ const p=_ebPcs(chain[i-1]); me.forEach(pc=>{ if(!p.includes(pc)) pose(pc,3); }); }
  if(i<chain.length-1){ const n=_ebPcs(chain[i+1]); me.forEach(pc=>{ if(!n.includes(pc)) pose(pc,1); }); }
  return w;
}
const _EB_TENS={1:"b9",2:"9",3:"#9",5:"11",6:"#11",8:"b13",9:"13"};
function _ebSquelette(f, lb, nom){   // tierce (lue dans les degrés écrits), quinte, septième (en demi-tons)
  const has=s=>f.includes(s), L=lb||[];
  const mineur=L.includes("b3") && (!L.includes("3") || /dorien|mineur/i.test(nom||""));
  const t=(L.length ? (mineur ? 3 : L.includes("3") ? 4 : L.includes("b3") ? 3 : null) : (has(4)?4:has(3)?3:null)) ?? (has(5)?5:has(2)?2:null);
  let q=has(7)?7:(t===3 && has(6))?6:(t===4 && has(8) && !has(6))?8:null;
  if(t===4 && !has(7)) q=null;   // altéré, lydien augmenté… : pas de quinte, les #11 / b13 restent des couleurs
  if(t===4 && has(8) && !has(7) && f.join()==="0,2,4,6,8,9,11") q=8;   // lydien augmenté : la #5 EST l'accord
  let s=has(10)?10:has(11)?11:null;
  if(t===3 && q===6 && has(9) && !has(10)) s=9;   // diminué : dim7
  if(t===3 && q===7 && !has(10) && !has(11) && has(9)) s=9;   // mineur avec 6 sans 7
  if(t===4 && q===7 && !has(10) && !has(11) && has(9)) s=9;   // penta majeure : 6
  return {t,q,s};
}
function _ebNomQualite(sq, tens){ tens=tens.slice();
  const {t,q,s}=sq; let base;
  if(t===4){ base = s===10 ? "7" : s===11 ? "maj7" : s===9 ? "6" : ""; if(q===8) base=(s===11?"maj7#5":s===10?"7#5":"+"); }
  else if(t===3){ base = q===6 ? (s===9?"dim7":s===10?"m7b5":"dim") : (s===10?"m7":s===11?"m(maj7)":s===9?"m6":"m"); }
  else if(t===5){ base = s===10?"7sus4":"sus4"; }
  else if(t===2){ base = s===10?"7sus2":"sus2"; }
  else base="5";
  if(!tens.length) return base;
  if(base==="m(maj7)" && tens.length===1 && tens[0]===9) return "m6(maj7)";
  if(q===null && t===4 && s===11 && tens.includes(8)){ tens=tens.filter(x=>x!==8); base="maj7#5"; if(!tens.length) return base; }
  const tx=tens.slice().sort((a,b)=>a-b).map(x=>_EB_TENS[x]);
  if(tx.length===1 && /^[b#]/.test(tx[0]) && base && !/[)#b]$/.test(base)) return base+tx[0];
  if(tx.length===1 && tx[0]==="9" && /^(7|maj7|m7)$/.test(base)) return base.replace("7","9");
  if(tx.length===1 && tx[0]==="13" && base==="7") return "13";
  if(/\)$/.test(base)) return base.slice(0,-1)+","+tx.join(",")+")";
  return (base||"")+"("+tx.join(",")+")";
}
const _EB_LET="CDEFGAB", _EB_NAT=[0,2,4,5,7,9,11];
function _ebNote(pc, rName, mode){   // la note écrite par son degré dans le mode (Si♭ en Kumoijoshi, Mi♭ en Iwato), sinon en dièses
  const f=mode.formula, lb=mode.intervals||[], r=NOTES.indexOf(rName), d=((pc-r)%12+12)%12, k=f.indexOf(d);
  if(k>=0 && lb[k]){ const num=parseInt(String(lb[k]).replace(/[^0-9]/g,""),10);
    const L0=_EB_LET.indexOf(String(rName)[0]); if(num && L0>=0){ const L=(L0+((num-1)%7))%7; let a=((pc-_EB_NAT[L])%12+12)%12; if(a>6) a-=12;
      if(a===0) return _EB_LET[L]; if(a===1) return _EB_LET[L]+"#"; if(a===-1) return _EB_LET[L]+"b"; } }
  return NOTES[pc];
}
// Accord A : la tonique et sa couleur. Accord B : la couleur qui n'a pas tenu dans A (7#9 de l'altéré),
// sinon un accord parfait du mode posé sur la basse (Sol/La en mixolydien, Si/La en lydien dominant).
function _ebVamp(chain, i){
  const ref=chain[i], rName=refRootName(ref), r=NOTES.indexOf(rName), f=modeOf(ref).formula, w=_ebCouleurs(chain,i);
  const sq=_ebSquelette(f, modeOf(ref).intervals, modeOf(ref).name), shell=[0]; [sq.t,sq.q,sq.s].forEach(x=>{ if(x!==null) shell.push(x); });
  const dom=(sq.t===4 && sq.s===10);
  const coul=[...w.entries()].map(([pc,k])=>({s:(pc-r+12)%12,k})).filter(o=>o.s!==0).sort((a,b)=>b.k-a.k || a.s-b.s);
  const A=shell.slice(), tens=[], reste=[];
  const voisin=(x,set)=>set.some(y=>y!==0 && Math.min((x-y+12)%12,(y-x+12)%12)===1);
  coul.filter(o=>o.k>=2).forEach(o=>{
    const x=o.s; if(A.includes(x)) return; if(!_EB_TENS[x] || tens.length>=2){ reste.push(o); return; }
    if((x===6 || (x===8 && sq.s===10)) && sq.t===4 && sq.q===7 && voisin(x,[7])){   // #11 ou b13 sur une tierce majeure : la quinte s'en va
      const j=A.indexOf(7); A.splice(j,1); sq.q=null; }
    if(x===9 && sq.t===3 && sq.s===10 && !f.includes(11)){ A.splice(A.indexOf(10),1,9); sq.s=9; return; }   // dorien : m6
    if(x===1 && !dom){ reste.push(o); return; }   // b9 contre la basse : seulement sur une dominante
    if(voisin(x,A)){ reste.push(o); return; }
    A.push(x); tens.push(x);
  });
  const nomA=_ebNote(r, rName, modeOf(ref))+_ebNomQualite(sq,tens);
  const accA={pcs:A.map(s=>(r+s)%12), nom:nomA, basse:r};
  const kmax=reste.length ? reste[0].k : 0;
  if(dom && kmax>=2 && reste.some(o=>o.k===kmax && o.s===5) && f.includes(7)){   // la 4 qui arrive sur une dominante : 7sus4
    return {A:accA, B:{pcs:[0,5,7,10].map(s=>(r+s)%12), nom:_ebNote(r, rName, modeOf(ref))+"7sus4", basse:r}, w}; }
  if(dom && kmax>=2 && reste.some(o=>o.k===kmax && o.s!==5)){   // 7#9 : la couleur qui frottait avec la tierce, sur le même squelette
    const add=reste.filter(o=>o.k===kmax && o.s!==5).slice(0,1).map(o=>o.s), B=[0,4,10].concat(add);
    return {A:accA, B:{pcs:B.map(s=>(r+s)%12), nom:_ebNote(r, rName, modeOf(ref))+_ebNomQualite({t:4,q:null,s:10},add), basse:r}, w};
  }
  // accord parfait (majeur, mineur, sinon sus) dont toutes les notes sont dans le mode, fondamentale ≠ tonique
  const QU=[[0,4,7,""],[0,3,7,"m"],[0,5,7,"sus4"],[0,2,7,"sus2"]];
  let best=null;
  for(let q=0;q<QU.length;q++){ for(const d of f){ if(d===0 || d===11) continue;   // pas d'accord un demi-ton sous la basse (Sol#/La)
    const iv=QU[q].slice(0,3).map(x=>(d+x)%12); if(!iv.every(x=>f.includes(x))) continue;
    let sc=iv.reduce((a,x)=>a+(w.get((r+x)%12)||0),0); if(sc<=0) continue;
    if(q===0) sc+=1.25; else if(q===1) sc+=0.75;
    const dist=Math.min(d,12-d); if(dist===1 || dist===2 || dist===5) sc+=1; else if(dist===4) sc+=0.5;
    if(d===4 && q===0) sc-=0.5;   // majeur sur la tierce : un accord augmenté avec la basse
    if(iv.includes(1) && !(w.get((r+1)%12)>0)) sc-=3;
    if(!best || sc>best.sc) best={sc, iv, d, suf:QU[q][3]};
  } }
  if(best){
    const rb=(r+best.d)%12, nom=_ebNote(rb, rName, modeOf(ref))+best.suf+"/"+_ebNote(r, rName, modeOf(ref));
    return {A:accA, B:{pcs:best.iv.map(x=>(r+x)%12), nom, basse:r, slash:true}, w};
  }
  if(kmax>=2){ const add=reste.filter(o=>o.k===kmax && _EB_TENS[o.s]).slice(0,1).map(o=>o.s);
    if(add.length){ const B=A.filter(x=>!add.some(y=>Math.min((x-y+12)%12,(y-x+12)%12)===1 && x!==0 && x!==sq.t)).concat(add);
      return {A:accA, B:{pcs:B.map(s=>(r+s)%12), nom:_ebNote(r, rName, modeOf(ref))+_ebNomQualite(sq,tens.concat(add)), basse:r}, w}; } }
  return {A:accA, B:accA, w};
}
// La phrase d'un passage X → Y, jouée dans le mode M (X ou Y) : mêmes notes communes, seule la note qui change bouge.
// Renvoie [[midi, temps (en temps, 0-8), durée, force], …] sur 2 mesures.
function _ebPaires(X, Y){
  const px=_ebPcs(X), py=_ebPcs(Y), part=px.filter(v=>!py.includes(v)), arr=py.filter(v=>!px.includes(v)), out=[];
  const dd=(a,b)=>Math.min((a-b+12)%12,(b-a+12)%12);
  const ra=arr.slice(); part.forEach(x=>{ let j=-1; ra.forEach((y,k)=>{ if(dd(x,y)<=2 && (j<0 || dd(x,y)<dd(x,ra[j]))) j=k; }); out.push([x, j>=0 ? ra.splice(j,1)[0] : null]); });
  ra.forEach(y=>out.push([null,y]));
  return {paires:out, communes:px.filter(v=>py.includes(v))};
}
function _ebPhrase(X, Y){   // { X:[…], Y:[…] } : la même phrase dans les deux modes, seule la note qui change bouge
  const {paires, communes}=_ebPaires(X,Y), dd=(a,b)=>Math.min((a-b+12)%12,(b-a+12)%12);
  const proche=pc=>communes.length ? communes.reduce((a,b)=>dd(b,pc)<dd(a,pc)?b:a) : pc;
  let cx=paires.map(p=>p[0]!==null?p[0]:proche(p[1])), cy=paires.map(p=>p[1]!==null?p[1]:proche(p[0]));
  let ancre=communes.length ? communes : _ebPcs(Y);
  if(!cx.length){ const rY=NOTES.indexOf(refRootName(Y)), w=_ebPropre(modeOf(Y).formula); cx=cy=[(rY+(w[0]||0))%12]; ancre=_ebPcs(Y).filter(v=>v!==cx[0]); if(!ancre.length) ancre=[rY]; }
  const place=(pc,pres)=>{ let m=pres+((pc-pres)%12+12)%12; if(m-pres>6) m-=12; return m; };
  const dans=pc=>ancre.includes(((pc%12)+12)%12);
  const pas=(m,sens)=>{ for(let k=1;k<12;k++){ if(dans(m+sens*k)) return m+sens*k; } return m+sens*2; };
  const sqX=_ebSquelette(modeOf(X).formula, modeOf(X).intervals, modeOf(X).name), sqY=_ebSquelette(modeOf(Y).formula, modeOf(Y).intervals, modeOf(Y).name);
  const rX=NOTES.indexOf(refRootName(X)), rY=NOTES.indexOf(refRootName(Y));
  const st=[0,sqX.t,sqX.q].filter(v=>v!==null).map(v=>(rX+v)%12).filter(pc=>[0,sqY.t,sqY.q].filter(v=>v!==null).map(v=>(rY+v)%12).includes(pc));
  const repos=(m)=>{ for(let k=1;k<=9;k++) for(const sg of [-1,1]){ const x=m+sg*k, pc=((x%12)+12)%12; if(dans(x) && (st.includes(pc) || !st.length)) return x; } return pas(m,-1); };
  const x1=place(cx[0],69), y1=place(cy[0],x1), hi=pas(Math.max(x1,y1),1), lo=pas(Math.min(x1,y1),-1);
  if(cx.length>1){ const x2=place(cx[1],x1), y2=place(cy[1],x2), lo2=Math.min(x2,y2), hi2=Math.max(x2,y2);
    const ap=(x1<lo2) ? pas(lo2,-1) : pas(hi2,1), r2=repos(lo2);
    const deux=(c1,c2)=>[[hi,1,1,0.85],[c1,2,2,1],[ap,4,0.5,0.8],[c2,4.5,1.5,1],[r2,6,2,0.9]];
    return {X:deux(x1,x2), Y:deux(y1,y2)}; }
  const un=c=>[[hi,1,1,0.85],[c,2,2,1],[lo,4,0.5,0.8],[c,4.5,0.5,0.95],[repos(Math.min(x1,y1)),5,3,0.9]];
  return {X:un(x1), Y:un(y1)};
}
// Le plan complet d'une chaîne : pour chaque mode, son vamp et ses deux phrases (passage qui arrive, passage qui part ; en boucle).
function _ebPlan(chain){
  const n=chain.length;
  return chain.map((ref,i)=>{
    const v=_ebVamp(chain,i), prev=chain[(i-1+n)%n], next=chain[(i+1)%n];
    return {ref, root:NOTES.indexOf(refRootName(ref)), A:v.A, B:v.B, couleurs:v.w, phrase1:_ebPhrase(prev, ref).Y, phrase2:_ebPhrase(ref, next).X};
  });
}
