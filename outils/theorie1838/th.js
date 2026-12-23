// v1838 — ONGLET THÉORIE : comparer deux modes. Sans grille, la source et la cible de l'app, comme avant. Avec une grille, le mode de l'accord en cours et le suivant qui est différent :
// une paire à part, prêtée à l'app seulement quand on joue ou qu'on glisse, rendue en quittant l'onglet. Les boutons existants sont déplacés, pas recréés.
window._theorie=(function(){
  const $=id=>document.getElementById(id), S=$("accModal"), ss=$("sourceModeSelect"), ts=$("targetModeSelect"); if(!S || !ss || !ts) return {};
  const el=(t,id,cl,h)=>{ const e=document.createElement(t); if(id) e.id=id; if(cl) e.className=cl; if(h!==undefined) e.innerHTML=h; return e; }, cls=(e,c,v)=>{ if(e.classList.contains(c)!==!!v) e.classList.toggle(c,!!v); };
  const corps=S.querySelector(".acc-body"), vieux=[...corps.children], Q=s=>S.querySelector('label[for="'+s+'"]');
  // ---- l'écran
  const D=el("div","thVue"); D.setAttribute("data-nofr","");
  const mode=(id,mot,sel,bt)=>{ const r=el("div",null,"th-mode"), c=el("div",id,"th-choix","<span></span>"), l=Q(sel.id); l.textContent=mot; c.appendChild(sel); bt.className="th-btn th-joue"; r.append(l,c,bt); return r; };
  const btn=(id,cl)=>{ const b=$(id); b.className="th-btn"+(cl?" "+cl:""); b.removeAttribute("style"); return b; }, gliss=(id,mot)=>{ const r=el("div",null,"th-gliss"), l=Q(id); l.textContent=mot; r.append(l,$(id)); return r; };
  const C=el("div","thChange",null,'<div id="thGros"></div><div id="thPetit"></div>'), L=el("div","thLignes"), deux=el("div",null,"th-deux"), voir=btn("seeMorphBtn"), su=btn("sustainBtn"), info=$("arpMorphInfo"); C.setAttribute("aria-live","polite"); info.removeAttribute("style");
  voir.textContent="👁 Voir sur le manche"; const pas=btn("arpMorphBtn","th-joue"), bou=btn("arpLoopToggle"); pas.innerHTML="&#9654; Le passage"; bou.textContent="🔁 En boucle"; bou.setAttribute("aria-pressed","false"); deux.append(pas,bou); su.textContent="Notes tenues au toucher"; su.dataset.etat="non";
  D.append(mode("thDe","De",ss,$("playSourceBtn")),mode("thVers","Vers",ts,$("playTargetBtn")),C,L,gliss("morphSlider","De l'un à l'autre"),deux,info,voir,gliss("droneVol","Volume du drone"),su);
  corps.prepend(D); vieux.forEach(e=>e.classList.add("th-cache"));   // il reste la valeur 0-100, lue par l'app
  // ---- la paire
  let P=null, pose=null, cleVue="", garde=false, sig="";
  const cle=r=>r ? r.family+":"+r.idx+":"+r.root : "", copie=r=>({family:r.family, idx:r.idx, root:r.root}), vu=()=>document.body.classList.contains("th-barre");
  const accords=()=>(_activeGrid && Array.isArray(_activeGrid.chords) ? _activeGrid.chords : []).filter(c=>c && c.scale && SCALES[c.scale.family] && SCALES[c.scale.family].modes[c.scale.idx]);
  const surGrille=()=>accords().length>0;
  const reperes=()=>{ const T=_activeGrid.chords, n=T.length, c=T[((_gridAudibleIdx%n)+n)%n]; return cle(appState.source)+"|"+cle(c && c.scale)+"|"+(document.querySelector(".chord-card.grid-current")?1:0); };   // ce qui fait changer de paire : l'accord en cours, ou une carte touchée
  function deLaGrille(){ const T=_activeGrid.chords, A=accords(), n=T.length, k=cle(appState.source), au=T[((_gridAudibleIdx%n)+n)%n]; let c=au && A.includes(au) ? au : A[0];
    if(cle(c.scale)!==k && document.querySelector(".chord-card.grid-current")) c=A.find(x=>cle(x.scale)===k) || c;   // une carte touchée sans lecture
    const i=A.indexOf(c); let s=c; for(let j=1;j<A.length;j++){ const x=A[(i+j)%A.length]; if(cle(x.scale)!==cle(c.scale)){ s=x; break; } }
    P={a:copie(c.scale), b:copie(s.scale), na:c.name, nb:s.name, seul:s===c}; cleVue=reperes(); }
  function paire(){ if(!surGrille()) return {a:{...copie(appState.source),root:effSrcRoot()}, b:{...copie(appState.target),root:effTgtRoot()}}; if(!P) deLaGrille(); return P; }
  function prend(){ if(pose || !surGrille()) return; const p=paire(); pose={chain:appState.chain, step:appState.chainStep, source:appState.source, target:appState.target, root:appState.root, morph:appState.morphProgress, curseur:$("morphSlider").value};
    ecrit(); }
  function ecrit(){ appState.chain=[copie(P.a),copie(P.b)]; appState.chainStep=0; appState.source=appState.chain[0]; appState.target=appState.chain[1]; appState.root=P.a.root; appState.morphProgress=0; }
  function rend(){ if(!pose) return; if(arpMorphOn) stopArpMorph(); const p=pose; pose=null; garde=false; appState.chain=p.chain; appState.chainStep=p.step; appState.source=p.source; appState.target=p.target; appState.root=p.root; appState.morphProgress=p.morph; $("morphSlider").value=p.curseur; $("morphVal").textContent=p.curseur; renderFretboard(); }
  // ---- ce qui change
  const nom=m=>{ const n=m.name.replace(/ \((Majeur|Mineur nat\.)\)$/,""); return n.charAt(0).toLowerCase()+n.slice(1); };
  function lire(r,accord){ const m=modeOf(r), aff=accord ? _racineAffichee(r.root,accord) : r.root, t=NOTES.indexOf(r.root); return {m, t, r:_noteFr(aff), nom:nom(m), n:m.formula.map((f,i)=>{ const pc=(t+f)%12; return {pc, d:i===0?"R":m.intervals[i], nom:_frNoteDouble(_spellPc(pc,aff,m.formula))}; })}; }
  function _frNoteDouble(n){ const x=String(n).match(/^([A-G])(bb|##)$/); return x ? _noteFr(x[1])+(x[2]==="bb"?"♭♭":"##") : _noteFr(n); }
  function compare(A,B){ const pa=new Set(A.n.map(x=>x.pc)), pb=new Set(B.n.map(x=>x.pc)); let S=A.n.filter(x=>!pb.has(x.pc)), E=B.n.filter(x=>!pa.has(x.pc)); const l=[], ec=(x,y)=>((y.pc-x.pc+18)%12)-6;
    [1,2].forEach(d=>S.slice().forEach(x=>{ const y=E.find(y=>Math.abs(ec(x,y))===d); if(y){ l.push({x,y,s:ec(x,y)}); S.splice(S.indexOf(x),1); E.splice(E.indexOf(y),1); } }));
    l.sort((u,v)=>A.n.indexOf(u.x)-A.n.indexOf(v.x)); return {l, part:S, arrive:E, pa, pb}; }
  function phrase(A,B,c,seul){ const meme=A.t===B.t, k=c.l.length, p=c.part.length, e=c.arrive.length, ton=", et la tonique passe de "+A.r+" à "+B.r, mots=(q,quoi)=>(q===1?"une note ":q+" notes ")+quoi;
    if(!k && !p && !e) return meme ? ["Aucune note ne change", seul ? "La grille reste dans ce mode : choisis « Vers » pour comparer" : A.nom===B.nom ? "C'est le même mode des deux côtés" : "Deux noms pour les mêmes notes"] : ["Mêmes notes", "seule la tonique passe de "+A.r+" à "+B.r];
    const g=c.l.map(z=>"<span>"+z.x.nom+" <i>→</i> "+z.y.nom+"</span>").concat(e?["<span><i>+</i> "+c.arrive.map(z=>z.nom).join(", ")+"</span>"]:[], p?["<span><i>−</i> "+c.part.map(z=>z.nom).join(", ")+"</span>"]:[]).join(" ");
    const b=[]; if(k) b.push(k===1 && !p && !e ? "une seule note change"+(meme?" : la "+c.l[0].x.d+(c.l[0].s>0?" monte":" descend")+" en "+c.l[0].y.d:"") : (k===1?"une note change":k+" notes changent")+(meme?" : "+c.l.map(z=>z.x.d+" → "+z.y.d).join(", "):"")); if(e) b.push(mots(e,"en plus")); if(p) b.push(mots(p,"en moins")); return [g, b.join(", ")+(meme?"":ton)]; }
  function maj(){ if(!vu()) return; const p=paire(), A=lire(p.a,p.na), B=lire(p.b,p.nb), c=compare(A,B), moitie=(pose || !surGrille()) && appState.morphProgress>=50 ? 1 : 0, s=[cle(p.a),cle(p.b),A.r,B.r,p.seul].join("|");
    if(s!==sig){ sig=s; [[ "thDe",A,ss,p.a],["thVers",B,ts,p.b]].forEach(([id,X,sel,r])=>{ $(id).firstChild.innerHTML="<em>"+X.r+"</em> "+X.nom; const v=refVal(r); if(sel.value!==v) sel.value=v; });
      const [g,t]=phrase(A,B,c,p.seul); $("thGros").innerHTML=g; cls($("thGros"),"th-moyen",c.l.length+(c.part.length?1:0)+(c.arrive.length?1:0)>2 || /^[A-Z]/.test(g)); $("thPetit").textContent=t; const col=Math.max(7,A.n.length,B.n.length);
      L.innerHTML=[[A,c.pb],[B,c.pa]].map(([X,autre])=>"<p>"+X.r+" "+X.nom+'</p><div class="th-ligne" style="grid-template-columns:repeat('+col+',minmax(0,1fr))">'+X.n.map((x,i)=>'<span class="'+(i?"":"th-r")+(autre.has(x.pc)?"":" th-change")+'"><b>'+x.d+"</b>"+x.nom+"</span>").join("")+"</div>").join(""); }
    L.querySelectorAll("p").forEach((e,i)=>cls(e,"ici",i===moitie)); cls($("arpMorphBtn"),"on",arpMorphOn); }
  // ---- les gestes
  D.addEventListener("change",e=>{ const i=e.target===ss?"a":e.target===ts?"b":""; if(!i || !vu() || !surGrille()) return; e.stopPropagation(); paire(); P[i]={...parseRef(e.target.value), root:P[i].root}; P.seul=false; if(pose){ if(arpMorphOn) stopArpMorph(); ecrit(); $("morphSlider").value=0; } maj(); },true);
  D.addEventListener("input",e=>{ if(e.target.id==="morphSlider") prend(); },true);
  D.addEventListener("click",e=>{ const b=e.target.closest("button"); if(!b || !/^(playSourceBtn|playTargetBtn|arpMorphBtn|seeMorphBtn)$/.test(b.id) || b.disabled) return;
    if(/arp|see/.test(b.id) && _gridPlayOn && !arpMorphOn) stopGridPlay(true);   // la grille changerait d'accord par-dessus : pause, elle garde sa mesure
    prend(); if(b.id==="seeMorphBtn") garde=true; if(/^play/.test(b.id)) allume(b.id==="playSourceBtn"?0:1); },true);
  let notes=[]; function allume(k){ notes.forEach(clearTimeout); notes=[]; L.querySelectorAll(".th-son").forEach(x=>x.classList.remove("th-son")); const s=L.querySelectorAll(".th-ligne")[k].children; for(let i=0;i<=s.length;i++) notes.push(setTimeout(()=>{ [...s].forEach((x,j)=>cls(x,"th-son",j===i%s.length)); },i*SCALE_STEP_MS)); notes.push(setTimeout(()=>[...s].forEach(x=>cls(x,"th-son",false)),(s.length+1)*SCALE_STEP_MS)); }   // la gamme jouée s'allume, note par note
  function suivre(){
    if(pose && appState.source!==appState.chain[appState.chainStep]){ appState.chain=pose.chain; appState.chainStep=pose.step; pose=null; garde=false; P=null; }   // la grille a repris la main
    if(!vu()) return; if(surGrille() && !pose && reperes()!==cleVue) P=null; maj(); }
  { const a=renderFretboard; renderFretboard=function(){ const r=a.apply(this,arguments); suivre(); return r; }; const b=toggleGridPlay; toggleGridPlay=function(){ rend(); return b.apply(this,arguments); }; const c=stopArpMorph; stopArpMorph=function(){ const r=c.apply(this,arguments); maj(); return r; }; }
  let grille=null; function sync(){ const app=document.body.classList.contains("in-app"), o=app && S.classList.contains("tab-active") && !S.classList.contains("tab-hidden"), deja=vu();
    if(pose && (_activeGrid!==grille || (!o && !garde))) rend(); if(_activeGrid!==grille){ grille=_activeGrid; P=null; }
    cls(document.body,"th-barre",o); if(!o){ if(deja){ P=null; sig=""; } return; } garde=false; if(!S.open) S.open=true;
    { const h=$("homeBtn"), f=$("appBackBtn"), op=f && (f.offsetParent||document.body); if(h && f && h.offsetParent){ const r=h.getBoundingClientRect(); document.body.style.setProperty("--ry-haut",Math.round(r.top+(r.height-44)/2-(op===document.body ? -scrollY : op.getBoundingClientRect().top))+"px"); } }   // ← à la hauteur de 🏠
    maj(); }
  const obs=new MutationObserver(sync); [S,document.body].forEach(x=>obs.observe(x,{attributes:true,attributeFilter:["class"]})); sync();
  return {maj, paire, lire, compare, phrase, pose:()=>!!pose};
})();
