// v1835 — « ? » de Positions ; l'étude de guitariste chargée, rappelée en tête de l'Étude modale (on touche pour relire quoi travailler)
(function(){
  const a=document.getElementById("accNps"), n=document.getElementById("npsNextBtn");
  if(a && n){ const b=document.createElement("button"); b.type="button"; b.className="en-aide"; b.id="npsAide"; b.textContent="?"; b.setAttribute("aria-label","Expliquer"); b.setAttribute("aria-pressed","false");
    b.addEventListener("click",()=>{ const v=a.classList.toggle("aide"); b.setAttribute("aria-pressed",v?"true":"false"); }); n.after(b); }
  let vu=null;
  window._etudeChargee=function(){
    const box=document.getElementById("etudeParcours"); if(!box) return; let e=document.getElementById("epEtude");
    if(!e){ e=document.createElement("div"); e.id="epEtude"; e.hidden=true; e.innerHTML='<button type="button" aria-expanded="false">🎓<span></span><i>▾</i></button><p></p>'; box.prepend(e);
      e.querySelector("button").addEventListener("click",()=>{ const o=e.classList.toggle("ouvert"); e.querySelector("i").textContent=o?"▴":"▾"; e.querySelector("button").setAttribute("aria-expanded",o?"true":"false"); }); }
    const s=_loadedStudyName && STYLE_STUDIES.find(x=>x.name===_loadedStudyName), sig=L=>L.map(m=>[m.family,m.idx,m.root||""].join()).join("|"), ok=!!s && appState.root===s.root && sig(appState.chain)===sig(s.chain), v=ok?s.name:"";   // on a changé un mode ou la tonique : ce n'est plus l'étude
    if(v===vu) return; vu=v; e.hidden=!ok; if(ok){ const fr=t=>typeof _frTraduire==="function" ? _frTraduire(t) : t; e.querySelector("span").textContent="Étude : "+s.name; e.querySelector("p").textContent=fr(s.degrees.replace(/^Étude par degrés : /,"").replace(/^./,x=>x.toUpperCase())); e.classList.remove("ouvert"); e.querySelector("i").textContent="▾"; }
  };
})();
