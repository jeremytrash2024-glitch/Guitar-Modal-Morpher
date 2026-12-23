// v1836 — commandes du manche de l'Étude modale debout. Le manche lui-même est dessiné par renderFretboard (_epDebout) ; ici : les modes au-dessus, la légende, ‹ Forme › ▶ ⋯ dessous. Les réglages de ⋯ passent par les anciens boutons.
window._epManche=(function(){
  const $=id=>document.getElementById(id), nh=$("neckHead"), bs=$("boardScroll"); if(!nh || !bs) return null;
  const H=document.createElement("div"), B=document.createElement("div"); H.id="epHaut"; B.id="epBas"; H.setAttribute("data-nofr",""); B.setAttribute("data-nofr",""); H.innerHTML='<div role="group" aria-label="Le mode montré"></div>';
  B.innerHTML='<div class="em-leg"><i></i><span></span></div><div class="em-jeu"><button type="button" class="em-fl em-f" id="emPrec" aria-label="Forme précédente">‹</button><span class="em-f" id="emForme"></span><button type="button" class="em-fl em-f" id="emSuiv" aria-label="Forme suivante">›</button><button type="button" id="emJouer" aria-label="Écouter la gamme"></button><button type="button" id="emPlus" aria-expanded="false" aria-label="Autres réglages du manche">⋯</button></div><div class="em-plus"></div>';
  bs.before(H); bs.after(B);
  const clic=id=>{ const b=$(id); if(b) b.click(); }, FR=n=>typeof _noteFr==="function" ? _noteFr(n) : n, rac=r=>(r && r.root) || appState.root, court=r=>modeOf(r).name.replace(/ \((?:Majeur|Mineur nat\.|Altéré|Mineur naturel)\)$/,"");
  const PLUS=[["grand",()=>_epGrand ? "Tout le manche" : "Une forme en grand",()=>{ _epGrand=!_epGrand; try{ localStorage.setItem("gmmEpGrand",_epGrand?"1":"0"); }catch(e){} renderFretboard(); },null],
    ["note",()=>"Écrit : "+({deg:"degrés",note:"notes",fret:"cases"})[_labelMode],()=>clic("boardLabelBtn"),null],
    ["penta",()=>"✦ Penta",()=>clic("pentaSimplifyBtn"),()=>pentaSimplifyOn],["isole",()=>"🔍 Seulement ce qui change",()=>clic("morphIsolateBtn"),()=>_morphIsolate],["suite",()=>"⏯ Les modes à la suite",()=>clic($("epJoueTous")?"epJoueTous":"chainScaleBtn"),null]];
  PLUS.forEach(([k,,f])=>{ const b=document.createElement("button"); b.type="button"; b.dataset.k=k; b.addEventListener("click",()=>{ f(); setTimeout(maj,0); }); B.querySelector(".em-plus").appendChild(b); });
  $("emPrec").addEventListener("click",()=>_npsDecaler(-1)); $("emSuiv").addEventListener("click",()=>_npsDecaler(1)); $("emJouer").addEventListener("click",jouer);
  // ▶ : les notes affichées, du grave à l'aigu, chacune s'allume ; tout le manche : la gamme sur une octave
  let to=null; const fin=()=>{ if(to) to.forEach(clearTimeout); to=null; document.querySelectorAll("#board .em-joue").forEach(e=>e.classList.remove("em-joue")); maj(); };
  function jouer(){ if(to){ fin(); return; } initAudio(); to=[]; const M=appState.chain[montre()], base=getNoteMidi(rac(M),appState.instrument==="bass4"?3:4);
    const L=_epGrand ? [...new Set([...document.querySelectorAll("#board g.note-hit")].map(g=>+g.dataset.midi))].sort((a,b)=>a-b) : [...effFormula(modeOf(M)),12].map(x=>base+x), pas=260;
    L.forEach((m,i)=>to.push(setTimeout(()=>{ try{ playSoloTouche(m); }catch(e){} document.querySelectorAll("#board .em-joue").forEach(e=>e.classList.remove("em-joue")); document.querySelectorAll('#board g.note-hit[data-midi="'+m+'"]').forEach(e=>e.classList.add("em-joue")); },60+i*pas))); to.push(setTimeout(fin,60+L.length*pas+500)); maj(); }
  $("emPlus").addEventListener("click",()=>{ const v=B.classList.toggle("ouvert"); $("emPlus").setAttribute("aria-expanded",v?"true":"false"); });
  const montre=()=>appState.morphProgress<50 ? appState.chainStep : Math.min(appState.chain.length-1, appState.chainStep+1);
  // l'orange compare toujours avec le mode d'où l'on vient
  function choisir(i){ const k=montre(), n=appState.chain.length; if(i===k || !window._etudeParcours) return; const v=window._etudeParcours.versPassage; if(i===k-1 || (i===0 && n>1)) v(i,0); else v(i-1,100); }
  let sig="";
  function maj(){
    const oui=_epDebout(); if(document.body.classList.contains("ep-debout")!==oui) document.body.classList.toggle("ep-debout",oui); if(document.body.classList.contains("ep-grand")!==(oui && _epGrand)) document.body.classList.toggle("ep-grand",oui && _epGrand); if(!oui){ if(to){ to.forEach(clearTimeout); to=null; } return; }
    const c=appState.chain, k=montre(), G=H.firstElementChild, s=JSON.stringify([c,appState.root]), racines=new Set(c.map(rac)).size>1;
    if(s!==sig){ sig=s; G.innerHTML=""; G.style.gridTemplateColumns="repeat("+(c.length===4?2:Math.min(3,c.length))+",minmax(0,1fr))"; G.classList.toggle("trois",c.length>2 && c.length!==4); c.forEach((r,i)=>{ const b=document.createElement("button"); b.type="button"; b.textContent=court(r)+(racines?" ("+FR(rac(r))+")":""); b.addEventListener("click",()=>choisir(i)); G.appendChild(b); }); }
    [...G.children].forEach((b,i)=>{ b.classList.toggle("on",i===k); b.setAttribute("aria-pressed",i===k?"true":"false"); });
    const M=c[k], j=k===appState.chainStep ? k+1 : k-1, X=c[j], L=B.querySelector(".em-leg"), t=L.querySelector("span"), pt=L.querySelector("i"); let txt="";
    if(X){ const pcs=r=>new Set(effFormula(modeOf(r)).map(x=>(NOTES.indexOf(rac(r))+x)%12)), Y=pcs(X), m=modeOf(M), r0=NOTES.indexOf(rac(M)), ch=effFormula(m).filter(x=>!Y.has((r0+x)%12)), nom=x=>_labelMode==="note" ? FR(_spellPc((r0+x)%12,rac(M),m.formula)) : m.intervals[m.formula.indexOf(x)];
      pt.style.display=ch.length?"":"none"; txt=ch.length ? (c.length>2?"change avec "+court(X)+(racines?" ("+FR(rac(X))+")":""):"ce qui change")+" : "+ch.map(nom).join(", ") : rac(M)!==rac(X) ? "Mêmes notes, la tonique passe de "+FR(rac(X))+" à "+FR(rac(M)) : "Mêmes notes"; }
    L.style.display=X?"":"none"; if(t.textContent!==txt) t.textContent=txt;
    B.querySelector(".em-jeu").classList.toggle("tout",!_epGrand); $("emForme").textContent="Forme "+(_npsDerniere.i+1); $("emJouer").textContent=to?"■":_epGrand?"▶":"▶ Gamme";
    PLUS.forEach(([q,lib,,on])=>{ const b=B.querySelector('[data-k="'+q+'"]'); b.textContent=lib(); if(on) b.setAttribute("aria-pressed",on()?"true":"false"); });
  }
  let att=0; const suivre=()=>{ if(att) return; att=1; Promise.resolve().then(()=>{ att=0; if(_epDebout()!==document.body.classList.contains("ep-debout")) renderFretboard(); }); };
  new MutationObserver(suivre).observe(document.body,{attributes:true,attributeFilter:["class"]}); window.addEventListener("resize",()=>setTimeout(suivre,120));
  return {maj, choisir, montre};
})();
if(window._epManche) try{ renderFretboard(); }catch(e){}
