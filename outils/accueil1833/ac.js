// v1833 — ACCUEIL EN TUILES. Les 15 cartes existantes restent (mêmes ids, mêmes écouteurs) ; en plus : ▶ Reprendre (dernière grille ouverte), ? (les explications d'avant), la version.
window._accueil=(function(){
  const hs=document.getElementById("homeScreen"), box=document.getElementById("homeCards"), CLE="gmmDerniereGrille"; if(!hs || !box) return {};
  const trouver=id=>{ for(const f of STYLE_FAMILIES){ if(f.nouveautes || !f.grids) continue; const g=f.grids.find(g=>g.id===id); if(g) return {f,g}; } return null; };
  const derniere=()=>{ try{ const id=localStorage.getItem(CLE); return id ? trouver(id) : null; }catch(e){ return null; } };
  function noter(gr){ if(gr && gr.id && trouver(gr.id)) try{ localStorage.setItem(CLE,gr.id); }catch(e){} }
  const T=document.createElement("div"); T.className="ac-tete"; T.innerHTML='<div class="ac-nom">Guitar Modal Morpher<small id="acVersion"></small></div><button type="button" id="acAide" aria-pressed="false" aria-label="Expliquer chaque outil">?</button>';
  hs.prepend(T);
  const R=document.createElement("button"); R.type="button"; R.id="acReprendre"; R.innerHTML='<span class="hc-emoji">▶</span><span class="hc-title">Reprendre</span><span class="ac-court"></span>';
  const c=document.createElement("span"); c.className="ac-court"; c.textContent="Choisir une grille et improviser"; document.querySelector("#homeStyle .hc-title").after(c);
  T.querySelector("#acAide").addEventListener("click",()=>{ const v=hs.classList.toggle("aide"); document.getElementById("acAide").setAttribute("aria-pressed",v?"true":"false"); });
  R.addEventListener("click",()=>{ const d=derniere(); if(!d) return; document.getElementById("homeStyle").click();   // même chemin que « Jouer sur un style » : tout l'état est remis comme il faut
    _currentFamily=d.f; _selectedGrid=d.g; enterPlay(); });
  function maj(){ const ici=!box.classList.contains("hidden"); if(hs.classList.contains("ac")!==ici) hs.classList.toggle("ac",ici); if(!ici) return;
    if(box.firstElementChild!==R) box.prepend(R);
    const d=derniere(), t=d ? d.g.name.split(" — ")[0] : "", s=R.querySelector(".ac-court"); if(s.textContent!==t) s.textContent=t;
    R.classList.toggle("vide",!d); if(hs.classList.contains("premiere")===!!d) hs.classList.toggle("premiere",!d);
    const v=document.getElementById("versionBadge"), n=document.getElementById("acVersion"), vt=v?v.textContent.trim():""; if(n.textContent!==vt) n.textContent=vt; }
  const mo=new MutationObserver(maj); mo.observe(box,{attributes:true,attributeFilter:["class"]}); mo.observe(hs,{attributes:true,attributeFilter:["class"]});
  maj(); setTimeout(maj,1600);
  return {noter, maj, derniere};
})();
