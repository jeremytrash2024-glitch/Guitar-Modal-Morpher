/* v1890 — TWIN : les paires de grilles. [a, b, ce qui change de a vers b, et de b vers a]. En lecture, la jumelle prend le relais à la fin de l'accord, sur ce même accord. */
window._twin=(function(){
  const PAIRES=[
    ["cin-la-mineur-harmonique","cin-la-majeur-harmonique","Do → Do#","Do# → Do"],
    ["cin-la-mineur-harmonique","cin-la-mineur-melodique","Fa → Fa#","Fa# → Fa"],
    ["cin-la-majeur-harmonique","cin-la-majeur-melodique","Sol# → Sol","Sol → Sol#"],
    ["cin-la-ukrainien","cin-la-dorien","Ré# → Ré","Ré → Ré#"],
    ["rock-re-ombre","rock-re-soleil","Sib → Si","Si → Sib"],   // v1894
    ["fus-carlton-seule-dominante","fus-carlton-dominante-sombre","la dominante s'assombrit","la dominante s'éclaire"],
    ["fus-side-slip-la","fus-side-slip-la-bas","on sort vers le bas","on sort vers le haut"],
    ["fus-hmaj-vers-lydom","fus-lydom-vers-hmaj","le chemin inverse","le chemin inverse"],
    ["jz-harris-sixte-dim","jz-harris-sixte-min","en mineur","en majeur"],
    ["jz-trois-paliers","jz-paliers-quarte","les paliers montent d'une quarte","les paliers glissent d'un demi-ton"],
    ["cla-grieg-matin","cine-grieg-matin","version Cinéma","version Classique"],
    ["cla-grieg-roi","metal-grieg-roi","version Metal","version Classique"],
    ["cla-haendel-quintes","metal-haendel-ballade","version Metal, en ballade","version Classique"],
    ["fk-echelle-phrygien","metal-echelle-phrygien","version Metal","version nylon"],
    ["fk-echelle-locrien","metal-echelle-locrien","version Metal","version nylon"]];
  const reelles=()=>STYLE_FAMILIES.filter(f=>!f.nouveautes);
  const famille=g=>reelles().find(f=>(f.grids||[]).includes(g));
  const grille=id=>{ for(const f of reelles()){ const g=(f.grids||[]).find(x=>x.id===id); if(g) return g; } return null; };
  function jumelles(g){ if(!g) return []; const R=[]; PAIRES.forEach(([a,b,ab,ba])=>{ const id=g.id===a?b:g.id===b?a:null, t=id && grille(id); if(t) R.push({g:t, txt:g.id===a?ab:ba}); }); return R; }
  const court=g=>{ const n=String(g.name||"").split(" — ")[0]; return /^Échelle/.test(n) ? n.replace(/^[^·]*· /,"") : n; };
  const actuelle=()=>(typeof _activeGrid!=="undefined" && document.body.classList.contains("grid-mode")) ? _activeGrid : null;
  let venu=null, cle="";   // {de, sur} : la grille d'où Twin nous a amenés
  const memeForme=(a,b)=>a.chords.length===b.chords.length;

  /* la jumelle devient la grille de l'app ; ce que le joueur a allumé, coupé ou ralenti reste comme il l'a mis */
  function prendre(de, t){
    const solo=_gridSoloOn, phr=_gridPhraseOn, sa=_soloAutoAllume, pa=_phraseAuto, lent=(_gridPlayOn ? backingBpm : (window._ue ? _ue.tempoDe(de) : de.tempo))/(de.tempo||backingBpm);
    const f=famille(t); if(f && !(_currentFamily && (_currentFamily.grids||[]).includes(t))) _currentFamily=f;
    _loadGridOntoBoard(t);
    if(!!de.soloAuto===!!t.soloAuto){ _gridSoloOn=solo; _soloAutoAllume=sa; } if(!!de.phraseAuto===!!t.phraseAuto){ _gridPhraseOn=phr; _phraseAuto=pa; }
    if(typeof _gridSyncToggles==="function") _gridSyncToggles();
    venu={de, sur:t}; return Math.abs(lent-1)>0.01 ? Math.round((t.tempo||80)*lent) : null;
  }
  function redessiner(){ if(typeof renderChords==="function") renderChords(); _gridCartesRelire(); if(typeof renderFretboard==="function") renderFretboard(); if(window._ue) _ue.maj(true); maj(); }
  /* les sons de la jumelle se préparent pendant que l'accord en cours finit */
  function preparer(t){ try{ const f=famille(t), B=!_bassTimbreManuel && (t.basseSon || (f && FAMILLE_BASSE_DEFAUT[f.id])); if(B && BASS_ECH[B]) _bassEchPrepare(B);
    const G=new Set(); if(t.voix==="nylon" || (!t.voix && f && _rhythmVoiceForFamily(f.id)==="nylon")) G.add("nylon"); else G.add("acier"); if(t.soloGuitare==="electric" || t.guitare==="electric") G.add("claire"); if(t.son==="crunch" || t.soloSon==="saturee" || t.soloSon==="legere" || (t.chords||[]).some(c=>c.son==="crunch") || Array.isArray(t.riff)) G.add("saturee"); if(t.phraseSon==="sax" || (f && PHRASE_SON_FAMILLE[f.id]==="sax")) G.add("saxAlto"); G.forEach(id=>_guitEchPrepare(id)); }catch(e){} }

  function aller(t){ fermer(); const de=actuelle(); if(!de || !t) return;
    if(_gridPlayOn){ preparer(t); _twinAttend={de:_gridJoue||de, gr:t, n:0}; maj(); return; }
    const rep=_gridReprise!==null, i=rep ? _gridReprise : (window._ue && _ue.etat().visible ? _ue.etat().i||0 : 0), garde=memeForme(de,t);
    stopGridPlay(); const v=prendre(de,t); redessiner(); if(v && window._ue) _ue.regler(v);
    if(garde && i>0 && window._ue) _ue.placer(i); maj(true); }

  /* appelé par le moteur, juste avant de planifier l'accord suivant : le relais, sans couper le son */
  function basculer(){ const A=_twinAttend; if(typeof _sonsVol!=="undefined" && _sonsVol.size && A.n<3){ A.n++; return A.de; }   // sons encore en route : on laisse passer un accord
    _twinAttend=null; const de=A.de, t=A.gr, L=de.chords.length, dernier=Math.max(0,_gridCursor-1), quand=_gridNextTime;
    const v=prendre(de,t);
    _gridSlapBass=false; _gridMetalTight=false; if(_amBusReady && _amGains.guitarDry) _amGains.guitarDry.gain.value=0.7; _setDrumBus("defaut");
    _gridPreparer(t); if(v) backingBpm=v;
    if(memeForme(de,t)){ const tour=Math.max(Math.floor(dernier/L)-(de.intro|0), -(t.intro|0)); _gridCursor=(tour+(t.intro|0))*L+dernier%L; if(_gridBoucle && _gridBoucle.gr===de){ _gridBoucle.gr=t; _gridBoucle.k=Math.max(0,_gridBoucle.k-1); } }
    else { _gridCursor=0; _gridBoucle=null; _gridResetBarIndex(); }
    _gridJoue=t;
    setTimeout(()=>{ if(_activeGrid!==t) return; redessiner(); if(v && window._ue) _ue.regler(v); }, Math.max(0,(quand-audioCtx.currentTime)*1000-70));
    return t; }

  function fermer(){ const m=document.getElementById("twMenu"); if(m) m.remove(); }
  function toucher(){ if(_twinAttend){ _twinAttend=null; maj(true); return; }   // encore une fois : on reste
    const J=jumelles(actuelle()); if(!J.length) return; if(J.length===1){ aller(J[0].g); return; }
    fermer(); const m=document.createElement("div"); m.id="twMenu"; const b=document.createElement("div"); b.className="tw-boite"; m.append(b);
    J.forEach(j=>{ const x=document.createElement("button"); x.type="button"; x.dataset.id=j.g.id; const n=document.createElement("b"), s=document.createElement("small"); n.textContent=(venu && venu.sur===actuelle() && venu.de===j.g ? "↩ " : "")+court(j.g); s.textContent=j.txt; x.append(n,s); x.addEventListener("click",e=>{ e.stopPropagation(); aller(j.g); }); b.append(x); });
    m.addEventListener("click",fermer); document.body.append(m); }

  function poser(){ const faire=(id,ou)=>{ if(document.getElementById(id)) return; const p=ou(); if(!p) return; const b=document.createElement("button"); b.type="button"; b.id=id; b.className="tw-btn"; b.textContent="Twin"; b.addEventListener("click",e=>{ e.stopPropagation(); toucher(); }); p[0].insertBefore(b,p[1]); cle=""; };
    faire("twPage",()=>{ const h=document.getElementById("ueBtn")||document.getElementById("homeBtn"); return h && [h.parentNode,h]; });
    faire("twUe",()=>{ const s=document.getElementById("ueSortir"); return s && [s.parentNode,s]; }); faire("twLand",()=>[document.body,null]); }
  function maj(force){ poser(); const g=actuelle(), J=jumelles(g); if(_twinAttend && !_gridPlayOn) _twinAttend=null; if(!J.length) fermer();
    const on=!!(venu && g && venu.sur===g), att=!!_twinAttend, k=[g&&g.id,J.length,on,att].join(); if(k===cle && !force) return; cle=k;
    document.body.classList.toggle("a-twin",J.length>0); const dit=att ? "Twin : la jumelle arrive au prochain accord. Toucher pour annuler" : J.length===1 ? "Twin : passer à "+court(J[0].g)+", "+J[0].txt : "Twin : choisir une jumelle";
    document.querySelectorAll(".tw-btn").forEach(b=>{ b.classList.toggle("on",on&&!att); b.classList.toggle("attend",att); b.setAttribute("aria-label",dit); b.setAttribute("aria-pressed",on?"true":"false"); b.title=dit; }); }
  setInterval(()=>{ try{ maj(); }catch(e){} },300);
  return {PAIRES, jumelles, aller, basculer, toucher, maj, court};
})();
