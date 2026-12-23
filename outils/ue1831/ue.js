// v1831 — deux interfaces au choix (Jérémy : « l'ancienne me plaisait plus, il faudrait pouvoir switcher ») : la grille s'ouvre sur la dernière utilisée, la page complète la première fois.
// v1827 — UNE GRILLE EN UN ÉCRAN (Jérémy, 23/12). Téléphone debout : manche, accords, interrupteurs, lecture, sans défiler.
// v1828 — la taille des accords au choix, du plus gros au plus petit (un bouton qui tourne) : Par 1, Par 2 (l'accord et le suivant), Par 4, Par 8, Tout.
// En Par 1 et Par 2 les autres accords restent là par leur nom, sur une ligne qui suit la lecture ; toucher cette ligne → Tout.
// v1829 — à l'arrêt ou en pause : ‹ › autour du nom du mode, ou glisser le doigt sur le manche ou les accords, tourne les écrans ; le manche suit et ▶ part de l'accord encadré.
// ⤡ rend la page complète, le bouton bleu en haut y ramène. Rien n'est recréé côté son : on pilote les mêmes drapeaux et les mêmes boutons.
window._ue=(function(){
  let on=false, taille0=2, E=null, vis=null, tempo=null, cle="", cleN="", cleM="", cleB="", cleL="", etait=false, popT=false, prevu=0, obs=null;
  try{ const t=localStorage.getItem("gmmUeTaille"); taille0=t!==null ? +t : (localStorage.getItem("gmmUeVue")==="B"?0:2); if(![1,2,4,8,0].includes(taille0)) taille0=2; }catch(e){}   // 0 = Tout
  const tailles=()=>{ const L=G().chords.length; return [[1,2],[2,4],[4,6],[8,13]].filter(x=>L>=x[1]).map(x=>x[0]).concat(0); };   // un cran n'existe que s'il change vraiment la taille
  const par=()=>{ const T=tailles(); return T.includes(taille0) ? taille0 : 0; };
  const SVG=(d,t)=>'<svg width="'+(t||22)+'" height="'+(t||22)+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+d+'</svg>';
  const IC={ sortir:SVG('<path d="M10 4v6H4M14 20v-6h6M10 10L3 3M14 14l7 7"/>'), entrer:SVG('<path d="M9 3H3v6M15 21h6v-6M3 3l7 7M21 21l-7-7"/>'),
    regl:SVG('<path d="M6 4v7M6 17v3M12 4v3M12 13v7M18 4v9M18 19v1"/><circle cx="6" cy="14" r="2.5"/><circle cx="12" cy="10" r="2.5"/><circle cx="18" cy="16" r="2.5"/>',24),
    stop:'<svg width="18" height="18" aria-hidden="true"><rect width="18" height="18" rx="3" fill="currentColor"/></svg>',
    play:'<svg width="17" height="19" viewBox="0 0 17 19" aria-hidden="true"><path d="M1 1l15 8.5L1 18z" fill="currentColor"/></svg>',
    pause:'<svg width="16" height="18" aria-hidden="true"><rect width="5.5" height="18" rx="1.5" fill="currentColor"/><rect x="10.5" width="5.5" height="18" rx="1.5" fill="currentColor"/></svg>' };
  const G=()=>(typeof _activeGrid!=="undefined" && _activeGrid && Array.isArray(_activeGrid.chords) && _activeGrid.chords.length) ? _activeGrid : null;
  const debout=()=>{ try{ return window.matchMedia("(orientation: portrait)").matches; }catch(e){ return true; } };
  const magic=()=>(typeof homeMode!=="undefined" && homeMode==="magic");
  const visible=()=>{ const c=document.body.classList; return on && !!G() && c.contains("in-app") && c.contains("grid-mode") && debout(); };
  function indice(){ const L=G().chords.length; if(_gridPlayOn) return ((_gridAudibleIdx%L)+L)%L; if(vis!==null && vis<L) return vis; return _gridReprise!==null ? ((_gridAudibleIdx%L)+L)%L : 0; }
  const COUCHES=[
    ["Basse",()=>_gridBassOn,v=>{ _gridBassOn=v; }],
    ["Nappe",()=>_gridNappeOn,v=>{ _gridNappeOn=v; _nappeLock=v; }],
    ["Chœur",()=>_gridChoeurOn,v=>{ _gridChoeurOn=v; if(!v) _choeurCouper(); }],
    ["Solo",()=>_gridSoloOn,v=>{ _gridSoloOn=v; if(v) _soloReset(); else _soloEffacerTraces(); }],
    [()=>_phraseNom(),()=>_gridPhraseOn,v=>{ _gridPhraseOn=v; _phraseAuto=false; if(!v) _phraseCouper(); }],
    ["Rafales",()=>_gridRafOn,v=>{ if(v && _gridAToi) window._aToi.regler(false); _gridRafOn=v; if(v) _soloReset(); if(window._rafG){ if(v) window._rafG.renouveler(); else window._rafG.effacer(); } }],
    ["Exercice",()=>_gridAToi,v=>window._aToi.regler(v),1],
    ["À toi",()=>_gridAToi && window._aToi.moi(),v=>{ if(v && !_gridAToi) window._aToi.regler(true); window._aToi.moi(v); },1]];
  function construire(){
    E=document.createElement("div"); E.id="ueVue"; E.setAttribute("role","group"); E.setAttribute("aria-label","La grille en un écran");
    E.innerHTML='<div class="ue-tete"><button type="button" class="ue-rond" id="ueRetour" aria-label="Retour">←</button><div class="ue-titre"><div class="ue-tt"><span></span><small></small></div><i>▾</i><select id="ueGrilles" aria-label="Choisir une autre grille"></select></div><button type="button" class="ue-rond ue-bleu" id="ueSortir" aria-label="Voir la page complète">'+IC.sortir+'</button></div>'
     +'<div class="ue-place"></div><div class="ue-rubplace"></div><div class="ue-mode"><button type="button" class="ue-fl" id="uePrec" aria-label="Accords précédents">‹</button><div class="ue-lib"><b><i></i> <span></span></b><em></em></div><button type="button" class="ue-fl" id="ueSuiv" aria-label="Accords suivants">›</button><button type="button" class="ue-bascule" id="ueBascule"></button></div>'
     +'<div class="ue-accords"></div><button type="button" class="ue-noms" id="ueNoms" aria-label="Voir tous les diagrammes"></button>'
     +'<div class="ue-tempo-pop"><button type="button" data-d="-2" aria-label="Moins vite">−</button><input type="range" min="40" max="220" aria-label="Tempo"><button type="button" data-d="2" aria-label="Plus vite">+</button><button type="button" class="ue-t0" data-d="0"></button></div>'
     +'<div class="ue-couches"></div><div class="ue-bas"><button type="button" id="ueStop" style="width:54px" aria-label="Arrêter">'+IC.stop+'</button><button type="button" class="ue-jouer" id="ueJouer"></button><button type="button" id="ueTempo" style="width:70px"></button><button type="button" id="ueRegl" style="width:54px" aria-label="Tous les réglages">'+IC.regl+'</button></div>';
    document.body.appendChild(E);
    { const v=document.getElementById("versionBadge"), t=E.querySelector(".ue-tt small"); if(v){ t.textContent=v.textContent.trim(); t.style.color=getComputedStyle(v).color; } }   // la version, comme sur la page complète
    const q=s=>E.querySelector(s);
    q("#ueRetour").addEventListener("click",()=>document.getElementById("appBackBtn").click());
    q("#ueSortir").addEventListener("click",()=>{ retenir("page"); fermer(); });
    q("#ueBascule").addEventListener("click",()=>{ const T=tailles(); choisir(T[(T.indexOf(par())+1)%T.length]); });
    q("#uePrec").addEventListener("click",()=>feuilleter(-1)); q("#ueSuiv").addEventListener("click",()=>feuilleter(1));
    glisser(q(".ue-accords")); glisser(document.getElementById("boardScroll"));
    q("#ueNoms").addEventListener("click",()=>choisir(0));
    q("#ueGrilles").addEventListener("change",e=>{ const j=_gridPlayOn; _switchVamp(+e.target.value); maj(true); if(j) setTimeout(()=>{ const b=document.getElementById("gridPlayBtn"); if(b && !_gridPlayOn) b.click(); maj(); },120); });
    q("#ueJouer").addEventListener("click",()=>{ const b=document.getElementById("gridPlayBtn"); if(b) b.click(); maj(); });
    q("#ueStop").addEventListener("click",()=>{ const b=document.getElementById("gridStopBtn"); if(b && !b.disabled) b.click(); else if(_gridPlayOn) stopGridPlay(); vis=null; montrer(0); maj(); });
    q("#ueTempo").addEventListener("click",()=>{ popT=!popT; q(".ue-tempo-pop").classList.toggle("ouvert",popT); E.querySelector("#ueTempo").setAttribute("aria-expanded",popT?"true":"false"); });
    q(".ue-tempo-pop input").addEventListener("input",e=>regleTempo(+e.target.value));
    E.querySelectorAll(".ue-tempo-pop button").forEach(b=>b.addEventListener("click",()=>{ const d=+b.dataset.d; regleTempo(d ? bpm()+d : (G().tempo||80)); }));
    q("#ueRegl").addEventListener("click",e=>{ e.stopPropagation(); if(window._couchesOuvrir) window._couchesOuvrir(document.getElementById("couchesPanel").classList.contains("hidden")); });
    const cs=q(".ue-couches"); COUCHES.forEach((c,k)=>{ const b=document.createElement("button"); b.type="button"; b.className="ue-c"+(c[3]?" or":""); b.dataset.k=k;
      b.addEventListener("click",()=>{ initAudio(); c[2](!c[1]()); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); maj(); }); cs.appendChild(b); });
    const cg=document.getElementById("chordGrid"); if(cg && window.MutationObserver){ obs=new MutationObserver(()=>{ cle=""; plusTard(); }); obs.observe(cg,{childList:true,subtree:true}); }   // Note en tête change la forme dans la carte
    const pan=document.getElementById("couchesPanel"); if(pan && pan.parentNode!==document.body) document.body.appendChild(pan);
  }
  function plusTard(){ if(prevu) return; prevu=requestAnimationFrame(()=>{ prevu=0; maj(); }); }
  const bpm=()=>_gridPlayOn ? Math.round(backingBpm) : Math.round(tempoDe(G()));
  function tempoDe(g){ return (tempo && tempo.gr===g) ? tempo.bpm : (g && g.tempo) || backingBpm; }
  function regleTempo(v){ v=Math.max(40,Math.min(220,Math.round(v))); tempo={gr:G(), bpm:v}; backingBpm=v; const s=document.getElementById("tempoSlider"), t=document.getElementById("tempoVal"); if(s) s.value=Math.min(200,v); if(t) t.textContent=v+" bpm"; maj(); }
  function montrer(i){ const c=G().chords[i]; if(!c || _gridPlayOn) return; _gridAudibleIdx=i;
    if(_fbArpMode>0){ _fbArp=_fbArpDepuisAccord(c); if(_fbArp) _fbArp._ch=c; }
    if(c.scale && SCALES[c.scale.family]) _gridMontrerGamme(c); else if(typeof renderFretboard==="function") renderFretboard(); }
  function aller(j){   // à l'arrêt ou en pause : on se place sur l'accord j ; ▶ partira de là
    vis=j; if(!_gridBoucle){ _gridReprise=null; if(window._aToi) window._aToi.maj(); _gridReprise=j||null;   // le ruban de l'exercice montrait la phrase d'un autre accord : on l'enlève
      const b=document.getElementById("gridPlayBtn"), t=document.getElementById("gridStopBtn"); if(b) b.innerHTML=j?"&#9654; Reprendre":"&#9654; Jouer la grille"; if(t) t.disabled=!j; if(typeof _syncGlobalStop==="function") _syncGlobalStop(); }
    montrer(j); if(_gridRafOn && window._rafG) window._rafG.renouveler(); }
  function feuilleter(d){ if(!visible() || _gridPlayOn) return; const L=G().chords.length, n=par(), i=indice(), P=Math.ceil(L/(n||L));
    aller(n===4 || n===8 ? (((Math.floor(i/n)+d)%P+P)%P)*n : ((i+d)%L+L)%L); maj(); }   // Par 4 et Par 8 : la page suivante ; sinon l'accord suivant
  function glisser(el){ let x=0,y=0,un=false; el.addEventListener("touchstart",e=>{ un=e.touches.length===1; x=e.touches[0].clientX; y=e.touches[0].clientY; },{passive:true});
    el.addEventListener("touchend",e=>{ if(!un || !visible()) return; const t=e.changedTouches[0], dx=t.clientX-x, dy=t.clientY-y; if(Math.abs(dx)>45 && Math.abs(dx)>1.5*Math.abs(dy)) feuilleter(dx<0?1:-1); },{passive:true}); }
  function toucher(i, arp){ const c=G().chords[i]; initAudio(); const tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();
    playMidiNotes(voicingToMidi(_parseVoicing(c.voicing),tun), chordSoundMode==="block"?"block":"sweep", "guitar");
    if(arp){ if(_fbArpMode===0) _fbArpMode=2; } else _fbArpMode=0;
    if(!_gridPlayOn) aller(i); else { if(_fbArpMode>0){ _fbArp=_fbArpDepuisAccord(c); if(_fbArp) _fbArp._ch=c; } renderFretboard(); }
    if(typeof _syncArpBtn==="function") _syncArpBtn(); maj(); }
  function gestes(el,i){ let t=0, fait=false; const long=()=>{ if(fait) return; clearTimeout(t); fait=true; toucher(i,true); };   // comme les cartes : toucher = accord et gamme, appui long = son arpège
    el.addEventListener("pointerdown",()=>{ fait=false; clearTimeout(t); t=setTimeout(long,400); }); ["pointerup","pointerleave"].forEach(v=>el.addEventListener(v,()=>clearTimeout(t)));
    el.addEventListener("touchmove",()=>clearTimeout(t),{passive:true}); el.addEventListener("contextmenu",e=>{ e.preventDefault(); long(); });
    el.addEventListener("click",()=>{ clearTimeout(t); if(fait){ fait=false; return; } toucher(i,false); }); }
  const taille=(n,l,max)=>Math.max(8.5,Math.min(max,l/(Math.max(3,n)*0.55)));
  function base(l,max){ const T=G().chords.map(c=>_accFr(c.name).length).sort((a,b)=>a-b); return taille(T[Math.floor((T.length-1)*0.8)],l,max); }   // une seule taille pour la rangée ; seuls les noms très longs rétrécissent
  function ajuste(el,l,max){ el.style.fontSize=taille(el.textContent.length,l,max).toFixed(1)+"px"; }
  // Le diagramme de la carte. Avec une corde à vide et la main plus haut, la carte part du sillet et les doigts deviennent minuscules : ici on part de la main, la corde à vide reste marquée ○ en haut.
  function diagramme(c){ const src=_gridCarteDe(c), w=src && src.querySelector(".chord-diagram-wrap"); if(w && w.querySelector(".nt-forme")) return w.cloneNode(true);
    const v=_parseVoicing(c.voicing), F=v.map(x=>x.fret).filter(f=>f>0), tun=[...INSTRUMENTS[appState.instrument].tunings].reverse(), cr=_degRootPc(c.name.split("/")[0]), haut=F.length && Math.min(...F)>=3 && v.some(x=>x.fret===0);
    const svg=buildChordDiagramSVG(haut?v.map(x=>x.fret===0?Object.assign({},x,{fret:null}):x):v,{rootString:v.findIndex(x=>x.fret!==null),highlightTuning:tun,cmLabelMode:_diagLabelMode(),rolesRootPc:cr?cr.pc:null});
    if(haut){ const pas=80/(v.length-1), X=[...svg.querySelectorAll("text")].filter(t=>t.textContent==="\u00d7"); v.forEach((x,k)=>{ if(x.fret!==0) return; const t=X.find(t=>Math.abs(+t.getAttribute("x")-(26+k*pas))<1); if(!t) return;
      const o=document.createElementNS("http://www.w3.org/2000/svg","circle"); o.setAttribute("cx",26+k*pas); o.setAttribute("cy",17); o.setAttribute("r",4); o.setAttribute("fill","none"); o.setAttribute("stroke","#c9cdd6"); o.setAttribute("stroke-width",1.5); t.replaceWith(o); }); }
    { const n=svg.querySelector('text[text-anchor="end"]'); if(n) n.setAttribute("x",14); }   // le numéro de case ne passe plus sous un doigt posé sur la corde grave
    svg.setAttribute("viewBox","-9 6 125 "+(+svg.getAttribute("viewBox").split(" ")[3]-10)); return svg; }
  function carte(i,ici,l,max){ const g=G(), c=g.chords[i], b=document.createElement("button"); b.type="button"; b.className="ue-carte"+(ici?" ici":""); b.dataset.i=i;
    const n=document.createElement("span"); n.className="ue-nom"; n.textContent=_accFr(c.name); ajuste(n,l,max); b.appendChild(n);
    const d=document.createElement("span"); d.className="ue-dia"; d.appendChild(diagramme(c)); b.appendChild(d);
    gestes(b,i); return b; }
  function choisir(n){ taille0=n; try{ localStorage.setItem("gmmUeTaille",String(n)); }catch(e){} maj(true); }
  function suivre(boite,el){ if(!boite || !el || boite.scrollHeight<=boite.clientHeight+2) return; boite.scrollTop=Math.max(0, el.offsetTop-boite.offsetTop*(el.offsetParent===boite?0:1)-(boite.clientHeight-el.offsetHeight)/2); }
  function accords(i){ const g=G(), L=g.chords.length, A=E.querySelector(".ue-accords"), N=E.querySelector("#ueNoms"), W=A.clientWidth;
    const n=par(), noms=L>2 && (n===1 || n===2); N.style.display=noms?"":"none"; { const b=E.querySelector("#ueBascule"), t=n?"Par "+n:"Tout"; b.textContent=t; b.setAttribute("aria-label","Taille des accords : "+t); }
    if(noms){
      const v=Math.min(L,6), lc=(W-(v-1)*4)/v, k=g.id+"|"+Math.round(W)+"|"+g.chords.map(c=>c.name).join();
      if(k!==cleN){ cleN=k; N.style.gridAutoColumns=lc.toFixed(1)+"px"; N.innerHTML=""; const bz=base(lc-5,14); g.chords.forEach(c=>{ const s=document.createElement("span"); s.textContent=_accFr(c.name); ajuste(s,lc-5,bz); N.appendChild(s); }); }
      [...N.children].forEach((s,j)=>s.classList.toggle("ici",j===i)); N.scrollLeft=Math.max(0,(i-1)*(lc+4)); }   // l'accord en cours, celui d'avant, et la suite
    // les accords montrés : Par 1 et Par 2 partent de l'accord en cours ; Par 4 et Par 8 tournent la page ; Tout montre la grille
    const H=A.clientHeight, I=n===0 ? g.chords.map((c,j)=>j) : n<=2 ? Array.from({length:n},(x,j)=>(i+j)%L) : Array.from({length:Math.min(n,L-Math.floor(i/n)*n)},(x,j)=>Math.floor(i/n)*n+j), nb=n||L, mini=n?0:82;
    const cote=nb===1 || nb===4, C0=nb<=3?nb:nb===4?2:0;   // nom à côté du diagramme (toute la hauteur pour les doigts), ou au-dessus
    let m=null; for(let c=C0||1;c<=(C0||Math.min(nb,7));c++){ const r=Math.ceil(nb/c), w=(W-(c-1)*5)/c, h=(H-(r-1)*5)/r; if(!C0 && h<mini) continue; const s=Math.min(w/125,(h-24)/130); if(!m||s>m.s+0.001) m={c,w,h,s}; }
    if(!m){ const c=Math.min(L,H<190?7:6), w=(W-(c-1)*5)/c; m={c,w,h:Math.max(82,H/2.35)}; }   // trop d'accords pour un écran : 6 par rangée, la liste défile et suit l'accord en cours
    const old=A.querySelector(".ue-tout"), k=[g.id,n,Math.round(W),Math.round(H),m.c,I[0],I.length].join(); let T=old && old.dataset.k===k && cle!=="" ? old : null;
    if(!T){ T=document.createElement("div"); T.className="ue-tout"+(nb<=4?" ue-gros":"")+(cote?" ue-cote":""); T.dataset.k=k; T.style.gridTemplateColumns="repeat("+m.c+",minmax(0,1fr))"; T.style.gridAutoRows=m.h.toFixed(1)+"px";
      const ld=cote?Math.min(m.w*0.62,(m.h-10)*125/130):0, ln=cote?m.w-ld-16:m.w-(nb<=3?14:6), mx=nb===1?30:nb<=3?21:nb===4?18:16; T.style.setProperty("--ue-ld",ld.toFixed(1)+"px");
      I.forEach(j=>{ const b=carte(j,false,ln,nb<=2?mx:base(ln,mx)); if(n===1){ const s=document.createElement("small"); s.textContent="puis "+_accFr(g.chords[(j+1)%L].name); b.querySelector(".ue-nom").appendChild(s); } T.appendChild(b); }); A.innerHTML=""; A.appendChild(T); }
    [...T.children].forEach(s=>s.classList.toggle("ici",+s.dataset.i===i)); const el=T.children[I.indexOf(i)]; if(el && T.scrollHeight>T.clientHeight+2) T.scrollTop=Math.max(0,el.offsetTop-(T.clientHeight-el.offsetHeight)/2);
  }
  function mode(i){ const g=G(), c=g.chords[i], sc=(c.scale && SCALES[c.scale.family]) ? c.scale : appState.source, m=sc && SCALES[sc.family] && SCALES[sc.family].modes[sc.idx]; if(!m) return ["","",""];
    const nom=_racineAffichee(sc.root,c.name); let n=String(m.name).replace(/ \((Majeur|Mineur[^)]*)\)$/,""); if(c.pays) n=n.replace(/ \([^)]*\)$/,""); n=n.charAt(0).toLowerCase()+n.slice(1);
    const rp=NOTES.indexOf(sc.root), s=_caracSemis(m.formula)[0], note=(s!==undefined && rp>=0) ? _noteFr(_spellPc(rp+s,nom,m.formula)) : "";
    return [_noteFr(nom), n+(c.pays?" · "+c.pays:""), note?(c.pays?note:"couleur : "+note):""]; }
  function poser(){ if(!E) return; const H=window.innerHeight, W=E.clientWidth-12, h=Math.round(Math.min(W*340/406, H*(H<720?0.345:0.375))); document.body.style.setProperty("--ue-bh",h+"px");
    const p=E.querySelector(".ue-place").getBoundingClientRect(); document.body.style.setProperty("--ue-bt",Math.round(p.top)+"px"); document.body.style.setProperty("--ue-rt",Math.round(p.bottom+7)+"px"); cle=""; cleN=""; }
  function maj(force){
    document.body.classList.toggle("ue-non", magic());
    if(!visible()) return; if(!E) return;
    const g=G(); if(force===true){ cle=""; cleN=""; cleM=""; cleB=""; cleL=""; }
    if(_gridPlayOn) vis=null;
    if(etait && !_gridPlayOn && _gridReprise===null && vis===null){ etait=false; montrer(0); } etait=_gridPlayOn || (etait && _gridReprise!==null);
    const l=[g.id,window.innerHeight,window.innerWidth,document.body.classList.contains("at-ruban")].join(); if(l!==cleL){ if(cleL && cleL.split(",")[0]!==String(g.id)) vis=null; cleL=l; poser(); titre(g); }
    const ex=Array.isArray(g.aToi), et=COUCHES.map(c=>(c[3] && !ex)?"-":(typeof c[0]==="function"?c[0]():c[0])+(c[1]()?1:0)), t=bpm(), kb=[g.id,et,_gridPlayOn,_gridReprise!==null,t,g.tempo].join();
    if(kb!==cleB){ cleB=kb; const cs=E.querySelector(".ue-couches"); cs.style.gridTemplateColumns="repeat("+(ex?4:3)+",minmax(0,1fr))";
      [...cs.children].forEach((b,j)=>{ const c=COUCHES[j]; b.style.display=(c[3] && !ex)?"none":""; const o=!!c[1](); b.textContent=typeof c[0]==="function"?c[0]():c[0]; b.classList.toggle("on",o); b.setAttribute("aria-pressed",o?"true":"false"); });
      E.querySelector("#ueJouer").innerHTML=_gridPlayOn ? IC.pause+"<span>Pause</span>" : IC.play+"<span>"+(_gridReprise!==null?"Reprendre":"Jouer")+"</span>";
      E.querySelectorAll(".ue-fl").forEach(b=>{ b.style.visibility=(_gridPlayOn || L1())?"hidden":""; }); E.querySelector("#ueTempo").textContent="♩ "+t; E.querySelector(".ue-tempo-pop input").value=t; E.querySelector(".ue-t0").textContent="♩ "+(g.tempo||80); E.querySelector(".ue-t0").setAttribute("aria-label","Tempo d'origine"); }
    const A=E.querySelector(".ue-accords"), i=indice(), clef=()=>[g.id,i,par(),_labelMode,A.clientWidth,A.clientHeight].join();   // v1830 : la place disponible fait partie de la clé : si elle change, les accords se remesurent
    if(clef()!==cle){ accords(i); cle=clef(); }
    const M=mode(i), km=M.join("|"); if(km!==cleM){ cleM=km; const x=E.querySelector(".ue-lib"); x.querySelector("i").textContent=M[0]; x.querySelector("span").textContent=M[1]; x.querySelector("em").textContent=M[2];
      for(const t of [17,16,15,14]){ x.style.fontSize=t+"px"; if(x.querySelector("b").scrollWidth<=x.querySelector("b").clientWidth) break; } }
  }
  const L1=()=>G().chords.length<2;
  function titre(g){ E.querySelector(".ue-titre span").textContent=String(g.name||"").split(" — ")[0]; const s=E.querySelector("#ueGrilles"), L=(typeof _currentFamily!=="undefined" && _currentFamily && _currentFamily.grids)||[];
    s.innerHTML=""; L.forEach((x,j)=>{ const o=new Option(x.name,j); if(x===g) o.selected=true; s.appendChild(o); }); s.disabled=L.length<2; E.querySelector(".ue-titre i").style.display=L.length<2?"none":""; }
  function ouvrir(){ if(!G() || magic()) return; if(!E) construire(); on=true; vis=null;
    const t=document.querySelector('#tabBar .tab-btn[data-target="manche"]'); if(t && !t.classList.contains("active")) t.click();
    const a=document.getElementById("accChords"); if(a) a.open=true; if(window._couchesOuvrir) window._couchesOuvrir(false);
    document.body.classList.add("ue"); window.scrollTo(0,0); if(!_gridPlayOn && _gridReprise===null && debout()) montrer(0); maj(true); if(window._boardZoom) window._boardZoom(); }
  function retenir(v){ try{ localStorage.setItem("gmmVue",v); }catch(e){} }
  function entree(){ let v="page"; try{ v=localStorage.getItem("gmmVue")||"page"; }catch(e){} if(v==="un") ouvrir(); else if(on) fermer(); }   // à l'ouverture d'une grille
  function fermer(){ on=false; document.body.classList.remove("ue"); if(window._couchesOuvrir) window._couchesOuvrir(false); window.scrollTo(0,0); }
  function bouton(){ const h=document.getElementById("homeBtn"); if(!h || document.getElementById("ueBtn")) return; const b=document.createElement("button"); b.type="button"; b.id="ueBtn"; b.title="Tout en un écran"; b.setAttribute("aria-label","Tout en un écran"); b.innerHTML=IC.entrer; b.addEventListener("click",()=>{ retenir("un"); ouvrir(); }); h.parentNode.insertBefore(b,h); }
  // « La » et « dorien » de deux couleurs partout où une grille annonce sa gamme : bandeau du haut (debout et couché) et ligne sous ▶
  const TON=/^(\s*🎯\s*)((?:Do|Ré|Mi|Fa|Sol|La|Si|[A-G])[#♯b♭]?) ([^→]+)$/;
  function deuxCouleurs(el){ if(!el || el.querySelector(".ton")) return; const m=TON.exec(el.textContent); if(!m) return; el.textContent=m[1]; [["ton",m[2]],["mod",m[3]]].forEach(([c,t],k)=>{ if(k) el.append(" "); const x=document.createElement("span"); x.className=c; x.textContent=t; el.append(x); }); }
  function surveiller(){ const el=document.getElementById("boardScaleNow"); if(el && window.MutationObserver){ new MutationObserver(()=>deuxCouleurs(el)).observe(el,{childList:true,characterData:true,subtree:true}); deuxCouleurs(el); }
    const p=document.getElementById("progressionList"); if(p && window.MutationObserver) new MutationObserver(()=>deuxCouleurs(document.getElementById("gridScaleNow"))).observe(p,{childList:true,characterData:true,subtree:true}); }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",()=>{ bouton(); surveiller(); }); else { bouton(); surveiller(); }
  setInterval(()=>{ try{ maj(); }catch(e){} },250);   // filet : tout ce qui change ailleurs (réglages, paysage, autre grille) se voit ici
  let sens=debout(); window.addEventListener("resize",()=>setTimeout(()=>{ try{ if(debout()!==sens){ sens=debout(); if(G() && document.body.classList.contains("grid-mode")) renderFretboard(); } maj(true); }catch(e){} },80));   // le manche se redessine quand on tourne le téléphone (avant : coupé aux bords jusqu'au prochain accord)
  return {ouvrir, entree, fermer, maj, tempoDe, etat:()=>({on, par:G()?par():null, visible:visible(), i:G()?indice():null})};
})();
