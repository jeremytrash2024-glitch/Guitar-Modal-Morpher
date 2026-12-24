// v1845 — ← revient à l'écran d'avant (Jérémy : « quand on atterrit sur cet écran et qu'on veut revenir à celui d'avant »). Menu ouvert : il se referme.
// On ne retient que les touchers de la personne ; un écran déjà visité coupe la pile : jamais de tour en rond. Au bout : l'écran d'où l'on est entré, sinon l'accueil. 🏠 : toujours l'accueil.
window._retour=(function(){
  const B=document.body; let pile=[], origine=null;
  const cle=()=>(typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.id) || "";
  const outil=()=>{ const a=[...document.querySelectorAll(".acc[data-tab=entrainement]")].find(e=>!e.classList.contains("ent-off")); return a?a.id:""; };
  const ici=()=>{ const t=document.querySelector("#tabBar .tab-btn.active"), tab=t?t.dataset.target:"manche"; return {tab, outil:tab==="entrainement"&&B.classList.contains("ent-barre")?outil():"", grille:cle()}; };
  const meme=(a,b)=>a.tab===b.tab&&a.outil===b.outil&&a.grille===b.grille;
  document.addEventListener("click",e=>{ if(!e.isTrusted||!e.target.closest||!e.target.closest("#tabBar .tab-btn,#entBarre button")) return; const av=ici();
    setTimeout(()=>{ const ap=ici(); if(meme(av,ap)) return; pile=pile.filter(x=>x.grille===ap.grille); if(!pile.some(x=>meme(x,av))) pile.push(av); const k=pile.findIndex(x=>meme(x,ap)); if(k>=0) pile.length=k; },0); },true);
  function retour(){
    if(B.classList.contains("land-bar")){ B.classList.remove("land-bar"); return; }
    if(B.classList.contains("ent-menu")){ B.classList.remove("ent-menu"); return; }
    let x; while((x=pile.pop()) && x.grille!==cle());
    if(x){ document.querySelector('#tabBar .tab-btn[data-target="'+x.tab+'"]').click(); if(x.outil && window._entrain) _entrain.choisir(x.outil); scrollTo(0,0); return; }
    const o=origine; showHome(); if(o==="penta" && window._pentagam) _pentagam.rouvrir(); }
  { const a=_pentaMapOpenTraining; _pentaMapOpenTraining=function(){ const r=a.apply(this,arguments); pile=[]; origine="penta"; return r; }; }   // venu d'Arpège et gammes : ← y ramène
  new MutationObserver(()=>{ if(B.classList.contains("home-open")){ pile=[]; origine=null; } }).observe(B,{attributes:true,attributeFilter:["class"]});
  retour.pile=()=>pile.map(x=>x.tab+(x.outil?"/"+x.outil:"")); return retour;
})();
