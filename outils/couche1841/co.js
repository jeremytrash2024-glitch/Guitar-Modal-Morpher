// v1841 — couché : l'état « Rafales à l'écran » (body.rafales), le menu des outils, les réglages, et la grille qui joue encore (body.grille-joue)
window._couche=(function(){
  const $=id=>document.getElementById(id), B=document.body, cls=(e,c,v)=>{ if(e.classList.contains(c)!==!!v) e.classList.toggle(c,!!v); };
  let vus=null; const obs=new MutationObserver(()=>sync());
  function sync(){ const p=$("rfPanel"), a=$("accRafales"); if(p && vus!==p){ vus=p; obs.observe(p,{attributes:true,attributeFilter:["class"]}); }
    const app=B.classList.contains("in-app"), o=!!p && (p.classList.contains("rf-onglet") ? app && a.open && a.classList.contains("tab-active") && !a.classList.contains("tab-hidden") && !a.classList.contains("ent-off") : !app && !p.classList.contains("hidden"));
    const avant=B.classList.contains("rafales"); cls(B,"rafales",o); if(!o){ cls(B,"ent-menu",false); if(p) regl(false); } if(o!==avant && o) setTimeout(()=>window._raf && _raf.rendre(),0); }
  function regl(v){ const p=$("rfPanel"), b=$("rfRegl"); cls(p,"regl",v); if(b){ const t=v?"✓ Fini":"Réglages"; if(b.textContent!==t) b.textContent=t; } }
  const pays=()=>matchMedia("(orientation:landscape) and (max-height:600px)").matches;
  document.addEventListener("click",e=>{ const t=e.target; if(!t.closest) return;
    if(t.closest("#rfMenu")){ cls(B,"ent-menu",!B.classList.contains("ent-menu")); return; }
    if(t.closest("#rfRegl")){ regl(!$("rfPanel").classList.contains("regl")); return; }
    if(!t.closest("#landBarBtn,#tabBar")) cls(B,"ent-menu",false); });   // un outil choisi, ou un appui ailleurs : le menu se referme
  { let t=0; addEventListener("resize",()=>{ clearTimeout(t); t=setTimeout(()=>{ if(B.classList.contains("rafales") && window._raf) _raf.rendre(); },120); }); }
  { const a=toggleGridPlay, b=stopGridPlay, m=()=>cls(B,"grille-joue",typeof _gridPlayOn!=="undefined" && _gridPlayOn); toggleGridPlay=function(){ const r=a.apply(this,arguments); m(); return r; }; stopGridPlay=function(){ const r=b.apply(this,arguments); m(); return r; }; }
  // la largeur d'une case, couché : le manche remplit la place à gauche
  function largeurCase(n,x0,haut){ sync(); const z=$("rfManche"); if(!B.classList.contains("rafales") || !pays() || !z) return 40; const r=z.getBoundingClientRect(); if(r.width<50 || r.height<50) return 40; return Math.max(34,Math.min(66,(r.width/r.height*haut-x0-10)/n)); }
  [B,$("accRafales")].forEach(e=>e && obs.observe(e,{attributes:true,attributeFilter:["class","open"]})); sync();
  return {sync, largeurCase, regl};
})();
