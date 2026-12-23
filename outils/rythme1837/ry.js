// v1837 — ONGLET RYTHME : Rythmes (une famille, on touche, ça joue) · Ma batterie (deux temps à la fois) · Guitare. Les réglages existants sont déplacés, jamais recopiés : mêmes boutons, mêmes listes.
window._rythme=(function(){
  const $=id=>document.getElementById(id), CLE="gmmRythme", DR=$("accDrums"), GU=$("accGuitar"); if(!DR || !GU || !$("seqPanel")) return {};
  const V=[["choisir","🥁","Rythmes",DR],["dessiner","🎛️","Ma batterie",DR],["guitare","🎸","Guitare",GU]];
  // [clé, nom, précision] ; un groove absent d'ici tombe dans « Autres » avec son nom d'origine
  const FAM=[
    ["Rock",[["rock","Rock","en croches"],["ballad","Ballade",""],["ringo","Beatles","Ringo"],["ringo7","Beatles 7/8","Ringo"],["punk","Punk","d-beat"],["rockabilly","Rockabilly","train beat"],["psychobilly","Psychobilly","slap"]]],
    ["Funk",[["funk","Funk","doubles croches"],["funkJB","The One","le 1 d'abord"],["funkFusion","The One","kit fusion"],["funkrock","Funk-rock",""],["disco","Disco","octaves"],["funk7","Funk 7/8","2 + 2 + 3"]]],
    ["Jazz",[["jazz","Jazz swing",""],["swingLent","Swing lent",""],["bossa","Bossa",""],["pompe","Pompe","traditionnelle"],["pompeSeche","Pompe","sèche"],["pompeSwing","Pompe swing","à trois"],["pompeModerne","Pompe","moderne"],["valse","Valse musette",""]]],
    ["Blues",[["shuffleBlues","Blues shuffle",""],["shuffleStudio","Shuffle de studio","guitare nette"],["boogieShuffle","Boogie shuffle",""],["shuffleHalf","Half-time shuffle",""]]],
    ["Fusion",[["fusionDroit","Fusion droite","feutrée"],["lentPose","Lent, posé","accords et relances"],["fusionEgrene","Fusion égrenée","guitare qui sonne"],["progCycle3","Prog-fusion","cycle de 3"],["progGhost","Prog-fusion","notes fantômes"],["progDemi","Prog-fusion","demi-temps aéré"]]],
    ["Metal",[["metal","Metal","en croches"],["gallop","Heavy","galop"],["djent16","Djent","syncopé"],["breakdown","Metalcore","breakdown"],["doom","Doom","lourd"],["blast","Black","blast"]]],
    ["Prog",[["prog3","Prog 3/4","arpèges"],["prog5","Prog 5/4","arpèges"],["prog6","Prog 6/8","arpèges"],["prog7","Prog 7/8","arpèges"],["prog9","Prog 9/8","arpèges"],["prog9b","Prog 9/8","2 + 2 + 2 + 3"]]],
    ["Voyages",[["tientos","Tientos 4/4","Andalousie"],["solea","Soleá 12 temps","Andalousie"],["alegria","Alegría 12 temps","Andalousie"],["zambra","Zambra 4/4","Grenade"],["sevillanas","Sevillanas 3/4","Séville"],["nouba","Nouba 6/8","Fès"],["gnaoua","Gnaoua 12/8","Essaouira"],["chaabi","Chaâbi 12/8","Maroc"],["maqsum","Maqsoum 4/4","Égypte"],["karsilama","Karşılama 9/8","Turquie"],["tarentelle","Tarentelle 6/8","Italie"],["venise","Venise 3/4","Italie"],["caravane","La caravane 4/4","refrain"],["xian","Xi'an 4/4","bloc de bois"],["doira","Doïra 6/8","Samarcande"],["tombak","Tombak 6/8","Ispahan"]]],
    ["Ambiance",[["atmos","Atmosphérique",""],["atmos3","Atmosphérique 3/4",""],["cinema","Cinéma","nappe"],["cinema68","Cinéma 6/8","nappe"],["cinema7","Cinéma 7/8","nappe"],["cinemaOst","Cinéma","ostinato"],["cinema5","Cinéma 5/4","ostinato"],["classique","Classique","sans batterie"]]],
    ["Reggae, ska",[["reggaeOneDrop","Reggae","one drop"],["reggaeSteppers","Reggae","steppers"],["dub","Dub","spacieux"],["ska","Ska","upstroke rapide"]]]];
  { const la=new Set(FAM.flatMap(f=>f[1].map(x=>x[0]))), reste=Object.keys(DRUM_GROOVES).filter(k=>k!=="none" && k!=="perso" && !DRUM_GROOVES[k].hidden && !la.has(k)); if(reste.length) FAM.push(["Autres",reste.map(k=>[k,DRUM_GROOVES[k].label||k,""])]); }
  const famDe=k=>FAM.findIndex(f=>f[1].some(x=>x[0]===k)), nomDe=k=>{ const f=FAM[famDe(k)], x=f && f[1].find(x=>x[0]===k); return x ? x[1] : k==="perso" ? "Ma batterie" : (DRUM_GROOVES[k] && DRUM_GROOVES[k].label) || k; };
  let vue="choisir", fam=0, moitie=1, basseAuto=false, ancien=null; try{ const v=localStorage.getItem(CLE); if(V.some(x=>x[0]===v)) vue=v; }catch(e){}
  const el=(t,id,cl,h)=>{ const e=document.createElement(t); if(id) e.id=id; if(cl) e.className=cl; if(h!==undefined) e.innerHTML=h; if(t==="button") e.type="button"; return e; };
  const cls=(e,c,v)=>{ if(e.classList.contains(c)!==!!v) e.classList.toggle(c,!!v); }, txt=(e,t)=>{ if(e.textContent!==t) e.textContent=t; };
  const boucle=()=>typeof _gridPlayOn!=="undefined" && _gridPlayOn, bat=()=>boucle() ? _gridDrumsOn : (drumsEnabled || _drumPreviewOn), gui=()=>boucle() ? _gridGuitarOn : (guitarRhythmOn || _guitarPreviewOn);
  // ---- la barre, ▶ et le tempo
  const B=el("div","ryBarre"), J=el("div","ryJeu"); B.setAttribute("role","group"); B.setAttribute("aria-label","Rythme");
  V.forEach(([id,ic,nom])=>{ const b=el("button",null,null,"<i>"+ic+"</i>"+nom); b.dataset.v=id; b.addEventListener("click",()=>{ aller(id); scrollTo(0,0); }); B.appendChild(b); });
  const dt=$("drumsToggle"), gt=$("guitarRhythmToggle"), pm=(s,l)=>{ const b=el("button",null,"ry-pm",s); b.setAttribute("aria-label",l); return b; }, mo=pm("−","Moins vite"), pl=pm("+","Plus vite"), te=el("span","ryTempo"); mo.id="ryMoins"; pl.id="ryPlusVite";
  J.append(dt,gt,mo,te,pl); DR.before(B,J);
  const bpm=()=>!boucle() && _activeGrid && window._ue ? Math.round(_ue.tempoDe(_activeGrid)) : Math.round(backingBpm);
  function tempo(d){ const v=bpm()+d; if(window._ue && _ue.regler) _ue.regler(v); else backingBpm=v; txt(te,"♩ "+bpm()); }
  [[mo,-1],[pl,1]].forEach(([b,d])=>{ let t=0; const fin=()=>{ clearTimeout(t); t=0; }, suite=()=>{ tempo(d); t=setTimeout(suite,70); };   // appui long : le tempo file
    b.addEventListener("pointerdown",e=>{ if(e.button) return; fin(); tempo(d); t=setTimeout(suite,420); }); ["pointerup","pointerleave","pointercancel"].forEach(x=>b.addEventListener(x,fin)); b.addEventListener("contextmenu",e=>e.preventDefault()); b.addEventListener("click",e=>{ if(e.detail===0) tempo(d); }); });
  // ▶ : au tempo affiché ; dans « Ma batterie », c'est elle qu'on entend, avec sa basse
  J.addEventListener("click",e=>{ const b=e.target.closest(".rythme-toggle"); if(!b || (b===dt ? bat() : gui())) return; if(!boucle() && !backingOn) tempo(0); if(b===dt && vue==="dessiner") mienne(); },true);
  // ---- Rythmes
  const corps=DR.querySelector(".acc-body"), L=el("div","ryListe"), F=el("div","ryFam"), T=el("div","ryTuiles"), rendre=el("button","ryRendre","ry-gros ry-or"), ret=el("button","ryRetoucher","ry-gros"), gros=$("grooveSelect"), kit=$("kitSelect"), gk=$("gallopKickBtn");
  F.setAttribute("role","group"); F.setAttribute("aria-label","Familles de rythmes");
  FAM.forEach((f,i)=>{ const b=el("button"); b.textContent=f[0]; b.addEventListener("click",()=>{ fam=i; liste(); }); F.appendChild(b); });
  const ligne=(lab,...e)=>{ const l=el("div",null,"ry-ligne"+(e.length>1?" ry-3":"")); l.append(lab,...e); return l; }, lb=t=>{ const b=el("b"); b.textContent=t; return b; };
  const vieux=gros.parentNode; vieux.classList.add("ry-cache"); dt.isConnected && [...corps.children].filter(e=>e.contains($("drumPreviewBtn"))).forEach(e=>e.classList.add("ry-cache"));
  gk.style.fontSize=""; gk.classList.add("ry-gros"); L.append(F,T,gk,rendre,ligne(vieux.querySelector('label[for="kitSelect"]'),kit),ret); corps.prepend(L);
  function liste(){ T.innerHTML=""; FAM[fam][1].forEach(([k,n,s])=>{ if(!DRUM_GROOVES[k]) return; const b=el("button",null,"ry-tuile"); b.dataset.k=k; b.textContent=n; if(s){ const m=el("small"); m.textContent=s; b.appendChild(m); } b.addEventListener("click",()=>toucher(k)); T.appendChild(b); }); maj();
    const o=F.children[fam]; if(o) F.scrollLeft=Math.max(0,o.offsetLeft-F.offsetLeft-60); }
  function poser(k){ _setGroove(k,"onglet Rythme",{lock:true, restart:true}); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); }
  function toucher(k){ if(k===currentGroove && bat()){ dt.click(); return; }   // le même encore : il se tait
    poser(k); if(!bat()) dt.click(); maj(); }
  rendre.innerHTML="↩ Remettre le rythme de la grille"; rendre.addEventListener("click",()=>{ const g=sien(); if(g) _setGroove(g,"onglet Rythme (celui de la grille)",{unlock:true, restart:true}); else _gridGrooveLock=null; if(typeof _gridSyncToggles==="function") _gridSyncToggles(); const f=famDe(g); if(f>=0) fam=f; liste(); });
  const sien=()=>{ const g=_activeGrid, f=g && STYLE_FAMILIES.find(f=>!f.nouveautes && f.grids && f.grids.indexOf(g)>=0); return (g && g.groove) || (f && f.groove) || ""; };
  ret.addEventListener("click",()=>{ garder(); seqCopyCurrent(); if(_activeGrid) _gridGrooveLock="perso"; if(bat()) mienne(); aller("dessiner"); scrollTo(0,0); });
  // ---- Ma batterie
  const P=$("seqPanel"), M=el("div","ryMoities"), entendre=el("button","ryEntendre","ry-gros ry-or"), ba=el("div","ryBasse"), bp=$("seqBassPlayBtn"), brosse=$("seqBassBrush"), leg=el("div","ryLegende",null,'<span><i style="background:#24407a"></i>léger</span><span><i style="background:#3f78e8"></i>normal</span><span><i style="background:#ff8a2b"></i>accent</span><span>puis rien</span>');
  P.open=true; P.dataset.moitie=1; [1,2].forEach(n=>{ const b=el("button"); b.dataset.n=n; b.innerHTML="<span></span><svg></svg>"; b.addEventListener("click",()=>{ moitie=n; motif(); }); M.appendChild(b); });
  const A=el("div","ryActions"), Pa=el("div","ryPartir","ry-cache"), Pl=el("div","ryPlus","ry-cache"), bA=el("button",null,null,"Partir d'un rythme"), bP=el("button",null,null,"⋯"), vider=$("seqClearBtn"), an=el("button","ryAnnuler","ry-gros ry-or","↩ Reprendre le motif d'avant"), copie=$("seqCopyBtn");
  bA.id="ryBtnPartir"; bP.id="ryBtnPlus"; bP.setAttribute("aria-label","Autres réglages"); vider.className=""; A.append(bA,vider,bP);
  [[bA,Pa,Pl,bP],[bP,Pl,Pa,bA]].forEach(([b,x,y,c])=>{ b.setAttribute("aria-expanded","false"); b.addEventListener("click",()=>{ const o=x.classList.contains("ry-cache"); cls(x,"ry-cache",!o); cls(y,"ry-cache",true); b.setAttribute("aria-expanded",o?"true":"false"); c.setAttribute("aria-expanded","false"); if(o) x.scrollIntoView({block:"nearest"}); }); });
  P.append(A,Pa,Pl);   // dans la page d'abord : on y retrouve les boutons par leur nom
  const d2=(...e)=>{ const d=el("div",null,"ry-deux"); d.append(...e); return d; };
  Pa.append($("seqPresetSel"),d2($("seqPresetAllBtn"),$("seqPresetBassBtn")),copie); copie.style.marginTop="8px"; $("seqPresetAllBtn").textContent="Tout charger"; $("seqPresetBassBtn").textContent="La basse seule";
  $("seqGridSw").classList.add("ry-seg"); $("seqBassMode").classList.add("ry-seg"); { const g=$("seqGridSw").children; g[0].textContent="Doubles"; g[1].textContent="Triolets"; const m=$("seqBassMode").children; m[0].textContent="Tonique"; m[1].textContent="Degrés"; }
  $("seqBassClearBtn").textContent="Effacer la basse"; $("seqBassTestBtn").textContent="🔊 Essayer la basse";
  Pl.append(ligne(lb("Cases"),$("seqGridSw")),ligne(lb("Basse"),$("seqBassMode")),d2($("seqBassTestBtn"),$("seqBassClearBtn")),$("seqBassDiag"),$("seqHint"));
  ba.append(bp,$("seqBassGrid")); const regle=$("seqRuler"), cases=$("seqGrid"), barres=[...P.querySelectorAll(".seq-toolbar,.seq-bassbar")]; P.append(entendre,M,regle,cases,ba,brosse,leg,an,A,Pa,Pl); barres.forEach(b=>b.remove()); bp.style.fontSize="";
  entendre.addEventListener("click",()=>{ mienne(); maj(); });
  function mienne(){ if(!(currentGroove==="perso" && (!_activeGrid || _gridGrooveLock!==null))) poser("perso"); if(!boucle() && !seqBassOn && DRUM_GROOVES.perso.bass.hits.length) basse(true); }
  function basse(v){ basseAuto=v; seqBassOn=v; bp.innerHTML=v?"&#9208;":"&#9654;"; cls(bp,"on",v); }   // allumée avec ▶, éteinte avec lui : sur une grille, elle prendrait la place de la basse écrite
  bp.addEventListener("click",()=>{ basseAuto=false; },true);
  // le motif d'avant : Vider, charger ou retoucher ne perdent rien
  function garder(){ const G=DRUM_GROOVES.perso; if(!Object.keys(G.drum||{}).length && !(G.bass && G.bass.hits.length)) return; ancien=JSON.stringify({G:{drum:G.drum,bass:G.bass,kit:G.kit,guitar:G.guitar,label:G.label,_guitarFromPreset:!!G._guitarFromPreset},s:seqSteps}); }
  P.addEventListener("click",e=>{ if(e.target.closest("#seqClearBtn,#seqCopyBtn,#seqPresetAllBtn,#seqPresetBassBtn,#seqBassClearBtn")) garder(); else if(e.target.closest(".seq-cell")) ancien=null; },true);
  an.addEventListener("click",()=>{ if(!ancien) return; const a=JSON.parse(ancien); ancien=null; Object.assign(DRUM_GROOVES.perso,a.G); seqSteps=a.s; document.querySelectorAll("#seqGridSw button").forEach(b=>cls(b,"on",+b.dataset.steps===seqSteps)); document.querySelectorAll("#seqBassMode button").forEach(b=>cls(b,"on",b.dataset.bmode===a.G.bass.mode)); brosse.style.display=a.G.bass.mode==="deg"?"flex":"none"; seqRender(); saveConfig(); if(currentGroove==="perso") _grooveRestartLayers(); });
  function motif(){ const n=seqSteps/2; P.dataset.moitie=moitie; P.dataset.pas=seqSteps; const R=[...document.querySelectorAll("#seqGrid .seq-cells,#seqBassGrid .seq-cells")], l=112/n;
    [...M.children].forEach((b,i)=>{ cls(b,"on",i+1===moitie); b.setAttribute("aria-pressed",i+1===moitie?"true":"false"); txt(b.firstChild,"temps "+(2*i+1)+" · "+(2*i+2)); let g=""; R.forEach((r,j)=>{ for(let k=0;k<n;k++){ const c=r.children[i*n+k], s=c && ["acc","norm","ghost"].find(x=>c.classList.contains(x)); if(s) g+='<rect x="'+(k*l+1).toFixed(1)+'" y="'+(j*3.3).toFixed(1)+'" width="'+(l-2).toFixed(1)+'" height="2.5" rx="1" fill="'+(c.classList.contains("bass")?"#46d3a3":s==="acc"?"#ff8a2b":s==="norm"?"#8fb4ff":"#5b7fc4")+'"/>'; } }); g+='<rect class="ry-tete" y="0" width="2" height="20" fill="#ffcf4d" visibility="hidden"/>'; const v=b.lastChild; v.setAttribute("viewBox","0 0 112 20"); v.innerHTML=g; });
    maj(); }
  function tete(pas){ const n=seqSteps/2; M.querySelectorAll(".ry-tete").forEach((t,i)=>{ const la=pas>=0 && Math.floor(pas/n)===i; t.setAttribute("visibility",la?"visible":"hidden"); if(la) t.setAttribute("x",((pas%n)*112/n).toFixed(1)); }); }
  // ---- Guitare : une ligne par réglage
  { const c=GU.querySelector(".acc-body"), q=s=>GU.querySelector('label[for="'+s+'"]'), amp=$("ampPanel"), info=$("rythmeProgInfo"), sw=$("rythmeProgSw"), v0=[...c.children]; sw.classList.add("ry-seg"); q("chordVoiceSelect").textContent="Son"; q("leadDriveSlider").textContent="Chaleur du lead"; sw.children[0].textContent="Mes accords";
    c.prepend(ligne(q("guitarModeSelect"),$("guitarModeSelect")),ligne(q("chordVoiceSelect"),$("chordVoiceSelect")),ligne(lb("Accords"),sw),info,ligne(q("leadDriveSlider"),$("leadDriveSlider"),$("leadDriveVal")),ligne($("chugToneLabel"),$("chugToneSelect")),amp);
    v0.filter(e=>e!==amp).forEach(e=>e.classList.add("ry-cache")); }
  // ---- l'état affiché
  function maj(){
    dt.dataset.mot=boucle() ? "Batterie" : bat() ? "Arrêter" : "Jouer"; gt.dataset.mot=boucle() ? "Guitare" : gui() ? "Arrêter" : "Jouer";
    if(basseAuto && (boucle() || !bat() || currentGroove!=="perso")) basse(false);
    if(!document.body.classList.contains("ry-barre")) return;
    txt(te,"♩ "+bpm()); [...F.children].forEach((b,i)=>{ cls(b,"on",i===fam); b.setAttribute("aria-pressed",i===fam?"true":"false"); });
    [...T.children].forEach(b=>{ const o=b.dataset.k===currentGroove; cls(b,"on",o); cls(b,"joue",o && bat()); b.setAttribute("aria-pressed",o?"true":"false"); });
    cls(rendre,"ry-cache",!(_activeGrid && _gridGrooveLock!==null));
    const g=DRUM_GROOVES[currentGroove]||{}, m=g.mesure||4; cls(ret,"ry-cache",currentGroove==="perso" || !Object.keys(g.drum||{}).length); const h="🎛️ Retoucher « "+nomDe(currentGroove)+" »"+((m!==4 || _grooveEmpan(currentGroove)>=4) ? "<small>Il ne dure pas 4 temps : ma batterie le ramène à 4</small>" : ""); if(ret.dataset.h!==h){ ret.dataset.h=h; ret.innerHTML=h; }
    cls(copie,"ry-cache",currentGroove==="perso" || !Object.keys(g.drum||{}).length); txt(copie,"Copier « "+nomDe(currentGroove)+" »");
    const moi=currentGroove==="perso" && (!boucle() || _gridGrooveLock!==null || _gridBandOn); cls(entendre,"ry-cache",moi || !bat()); const e="▶ Entendre ma batterie<small>En ce moment : « "+(boucle() && currentGroove==="perso" ? "celle de la grille" : nomDe(currentGroove))+" »</small>"; if(entendre.dataset.h!==e){ entendre.dataset.h=e; entendre.innerHTML=e; }
    cls(an,"ry-cache",!ancien);
  }
  function sync(){ const app=document.body.classList.contains("in-app"), la=V.filter(v=>v[3].classList.contains("tab-active") && !v[3].classList.contains("tab-hidden")), o=app && la.length>0, deja=document.body.classList.contains("ry-barre"), v=o ? (la.find(x=>x[0]===vue)||la[0]) : null;
    cls(document.body,"ry-barre",o); [DR,GU].forEach(s=>cls(s,"ry-off",o && s!==v[3])); if(!o) return;
    [...B.children].forEach((b,i)=>{ b.style.display=la.includes(V[i])?"":"none"; const x=V[i]===v; cls(b,"on",x); b.setAttribute("aria-pressed",x?"true":"false"); });
    cls(L,"ry-cache",v[0]!=="choisir"); cls(P,"ry-cache",v[0]!=="dessiner"); cls(dt,"ry-cache",v[0]==="guitare"); cls(gt,"ry-cache",v[0]!=="guitare"); if(!v[3].open) v[3].open=true;
    { const h=$("homeBtn"), f=$("appBackBtn"), op=f && (f.offsetParent||document.body); if(h && f && h.offsetParent){ const r=h.getBoundingClientRect(); document.body.style.setProperty("--ry-haut",Math.round(r.top+(r.height-44)/2-(op===document.body ? -scrollY : op.getBoundingClientRect().top))+"px"); } }   // ← à la hauteur de 🏠
    if(!deja){ const f=famDe(currentGroove); if(f>=0) fam=f; liste(); } maj(); }
  function aller(v){ if(!V.some(x=>x[0]===v)) return; vue=v; try{ localStorage.setItem(CLE,v); }catch(e){} sync(); }
  { const a=_syncLayerBtns; _syncLayerBtns=function(){ const r=a.apply(this,arguments); maj(); return r; }; const b=_setGroove; _setGroove=function(){ const r=b.apply(this,arguments); maj(); return r; }; const c=seqRender; seqRender=function(){ const r=c.apply(this,arguments); motif(); return r; }; }
  const obs=new MutationObserver(sync); [DR,GU,document.body].forEach(s=>obs.observe(s,{attributes:true,attributeFilter:["class"]}));
  liste(); motif(); sync();
  return {aller, toucher, tete, familles:FAM, auto:()=>basseAuto, etat:()=>({vue,fam:FAM[fam][0],moitie})};
})();
