// v1832 — PAGE COMPLÈTE RANGÉE. On déplace les boutons existants (mêmes écouteurs, mêmes ids) : rien n'est recréé, rien ne disparaît.
// Un instrument par ligne : le bouton allume ou coupe, son réglage principal est écrit à côté, ▾ ouvre le reste. Ce qui n'est rangé nulle part tombe dans « Autres réglages ».
window._rang=(function(){
  let ouvert="";   // la ligne ouverte reste ouverte quand on change de grille
  const tx=e=>String(e.tagName==="SELECT" ? ((e.selectedOptions[0]||{}).textContent||"") : e.textContent).trim();
  const OUI="(?:ON|OFF|oui|non)$", court=s=>s.replace(/^[^:]*:\s*/,"").replace(/^./,x=>x.toUpperCase());
  function ranger(gr,card){
    const T=card.querySelector(".grid-toggles"), I=card.querySelector(".grid-inst-row"); if(!T || !I || T.querySelector(".rg")) return;
    const avis=[...card.children].find(x=>x!==T && x.classList.contains("grid-toggles")), R=document.createElement("div"); R.className="rg";
    const reste=()=>[...T.children,...I.children].filter(e=>e!==R), prendre=rx=>reste().filter(e=>!e.dataset.rg && rx.test(tx(e))).map(e=>{ e.dataset.rg="1"; return e; });
    const nu=e=>{ const d=e.style.display; e.removeAttribute("style"); if(d) e.style.display=d; return e; }, resumes=[];
    const titre=t=>{ const d=document.createElement("div"); d.className="rg-t"; d.textContent=t; R.appendChild(d); };
    function boite(cle,tete,details,resume){
      const l=document.createElement("div"), h=document.createElement("div"), o=document.createElement("button"), f=document.createElement("i"), d=document.createElement("div");
      l.className="rg-l"; l.dataset.cle=cle; h.className="rg-h"; o.type="button"; o.className="rg-o"; d.className="rg-d"; if(tete) h.appendChild(tete);
      if(resume){ const s=document.createElement("span"); o.appendChild(s); resumes.push(()=>{ const t=resume(); if(s.textContent!==t) s.textContent=t; }); } else { const b=document.createElement("b"); b.textContent=cle; o.appendChild(b); }
      o.appendChild(f); h.appendChild(o); details.forEach(e=>d.appendChild(e)); l.append(h,d); R.appendChild(l);
      l._maj=()=>{ const v=ouvert===cle && details.length>0; l.classList.toggle("ouvert",v); f.textContent=details.length?(v?"▴":"▾"):""; o.setAttribute("aria-expanded",v?"true":"false"); o.setAttribute("aria-label",(resume?"Réglages : ":"")+cle); };
      o.addEventListener("click",()=>{ if(!details.length) return; ouvert=ouvert===cle?"":cle; R.querySelectorAll(".rg-l").forEach(x=>x._maj()); }); l._maj();
    }
    function ligne(cle,rx,rxs,resume,avant){ const t=prendre(new RegExp("^"+rx+" : "+OUI))[0]; if(!t) return; const nom=tx(t).replace(/ :.*/,""), D=(avant||[]).concat(rxs.flatMap(r=>prendre(r)).map(nu)); nu(t).dataset.nom=nom; boite(cle,t,D,resume?()=>resume(D):()=>""); }
    const premier=D=>D.length?court(tx(D[0])):"";

    titre("Le groupe");
    const V=document.createElement("div"); V.className="rg-voix rg-large"; [...I.children].filter(e=>e.classList.contains("grid-inst-select") || /^[‹›]$/.test(tx(e))).forEach(e=>{ e.dataset.rg="1"; V.appendChild(e); });
    ligne("Rythmique","Rythmique",[/^Rythmique :/,/^Articulation :/,/^Notes :/,/^Clavier :/,/^Arpège :/],()=>tx(V.querySelector("select")),[V]);
    ligne("Basse","Basse",[/^Son basse :/,/^Basse :/,/^Basse HP/],premier);
    ligne("Batterie","Batterie",[/^Batterie :/,/^Feel :/,/^Taiko :/],premier);
    ligne("Nappe","Nappe",[/^Son nappe/,/^Nappe :/],premier);
    ligne("Chœur","Chœur",[/^Chœur :/,/^Voyelle :/,/^Niveau chœur :/],premier);
    titre("Les solistes");
    ligne("Solo","Solo",[/^Solo :/,/^Niveau solo :/,/^Voix solo :/,/^(?:Registre|Solo libre|Position)/],D=>{ const e=D.find(x=>/^Solo :/.test(tx(x)) && x.style.display!=="none"); return e?court(tx(e)):"Improvisé"; });
    ligne("Phrase","(?:Sax|Phrase|Synthé|Shakuhachi)",[/^Niveau (?:sax|phrase|synthé|shakuhachi) :/i,/^Phrase libre :/],premier);
    ligne("Koto","Koto",[]);
    titre("Pour s'entraîner");
    const ent=document.createElement("div"); ent.className="rg-e"; R.appendChild(ent);
    [e=>/^🎷/.test(tx(e)), e=>e.id==="aToiMoi", e=>e.classList.contains("at-aide"), e=>/^Note en tête/.test(tx(e)), e=>/^📖/.test(tx(e)), e=>/^⚡ Rafales/.test(tx(e)), e=>/^rfg/.test(e.id||"")].forEach(f=>reste().filter(e=>!e.dataset.rg && f(e)).forEach(e=>{ e.dataset.rg="1"; ent.appendChild(e); }));

    const autres=reste().filter(e=>!e.dataset.rg && !/^grid-inst-break/.test(e.className) && (e.tagName!=="DIV" || e.childNodes.length)).map(e=>{ e.dataset.rg="1"; return e.id==="diagSonTxt" ? e : nu(e); });
    if(avis){ avis.classList.add("rg-large"); avis.style.marginTop="0"; autres.push(avis); }
    boite("Autres réglages",null,autres,null);
    T.prepend(R); I.style.display="none";
    // les menus disent ce qu'ils règlent, sans répéter le nom de l'instrument
    [["Basse",/^Son basse : /,"Son : "],["Basse",/^Basse : /,"Jeu : "],["Rythmique",/^Rythmique : /,"Niveau : "],["Batterie",/^Batterie : /,"Niveau : "],["Nappe",/^Nappe : /,"Niveau : "]].forEach(([c,rx,mot])=>R.querySelectorAll('.rg-l[data-cle="'+c+'"] .rg-d option').forEach(o=>{ if(rx.test(o.textContent)) o.textContent=o.textContent.replace(rx,mot); }));
    const maj=()=>resumes.forEach(f=>{ try{ f(); }catch(e){} }); maj(); setTimeout(maj,60);   // 60 ms : après la mise en français
    R.addEventListener("click",()=>setTimeout(maj,0)); R.addEventListener("change",()=>setTimeout(maj,0)); _gridToggleSync.push({b:R, paint:()=>setTimeout(maj,0)});
  }
  function jouer(card){   // ▶ 🛑 🖨️ 📋 juste sous le manche
    const lb=document.getElementById("chordModeLabel"); if(!lb) return; let S=document.getElementById("sousManche"); if(!S){ S=document.createElement("div"); S.id="sousManche"; }
    lb.after(S); S.textContent=""; const b=card && card.querySelector("#gridPlayBtn"); if(b) S.appendChild(b.parentNode); }
  return {ranger, jouer, vider:()=>{ const S=document.getElementById("sousManche"); if(S) S.textContent=""; }};
})();
