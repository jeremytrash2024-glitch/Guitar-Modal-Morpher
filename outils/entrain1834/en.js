// v1834 — ONGLET ENTRAÎN. : une barre de cinq outils, un seul affiché ; l'onglet rouvre sur le dernier utilisé. Les sections existantes ne bougent pas, on cache les quatre autres.
window._entrain=(function(){
  const O=[["accRafales","⚡","Rafales"],["accMemOreille","🧠","Oreille"],["accNps","🎯","Positions"],["accStudies","🎓","Études"],["accQuiz","❓","Quiz"]], $=id=>document.getElementById(id), CLE="gmmEntrain";
  const S=O.map(o=>$(o[0])); if(S.some(x=>!x)) return {};
  let cur="accRafales"; try{ const v=localStorage.getItem(CLE); if(O.some(o=>o[0]===v)) cur=v; }catch(e){}
  const B=document.createElement("div"); B.id="entBarre"; B.setAttribute("role","group"); B.setAttribute("aria-label","Outils d'entraînement");
  O.forEach(([id,ic,nom])=>{ const b=document.createElement("button"); b.type="button"; b.dataset.id=id; b.innerHTML="<i>"+ic+"</i>"+nom; b.addEventListener("click",()=>{ choisir(id); scrollTo(0,0); }); B.appendChild(b); });
  S[0].before(B);
  const cls=(e,c,v)=>{ if(e.classList.contains(c)!==v) e.classList.toggle(c,v); };
  function sync(){
    const la=S.filter(s=>s.classList.contains("tab-active") && !s.classList.contains("tab-hidden")), app=document.body.classList.contains("in-app"), barre=app && la.length>1;   // une seule section demandée (raccourci du parcours) : pas de barre
    const v=!barre ? "" : la.some(s=>s.id===cur) ? cur : la[0].id;
    cls(document.body,"ent-barre",barre); S.forEach((s,i)=>{ cls(s,"ent-off",barre && s.id!==v); const b=B.children[i], d=la.includes(s)?"":"none"; if(b.style.display!==d) b.style.display=d; cls(b,"on",s.id===v); b.setAttribute("aria-pressed",s.id===v?"true":"false"); });
    const vu=app && la.some(s=>!barre || s.id===v ? s.id==="accRafales" : false), dans=$("rfPanel") && $("rfAccBody").contains($("rfPanel"));
    if(vu && !dans && window._raf) window._raf.deplier();   // la carte de l'accueil avait repris le panneau
    if(!vu && dans && window._raf) window._raf.arreter();   // on quitte les Rafales : elles se taisent
    if(barre && !$(v).open) $(v).open=true;
  }
  function choisir(id){ if(!O.some(o=>o[0]===id)) return; cur=id; try{ localStorage.setItem(CLE,id); }catch(e){} sync(); }
  const mo=new MutationObserver(sync); S.forEach(s=>mo.observe(s,{attributes:true,attributeFilter:["class"]})); mo.observe(document.body,{attributes:true,attributeFilter:["class"]});
  // « ? » : les longues explications
  const aide=(btn,cible)=>btn.addEventListener("click",()=>{ const v=cible().classList.toggle("aide"); btn.setAttribute("aria-pressed",v?"true":"false"); });
  const tete=(corps,titre,cible)=>{ const t=document.createElement("div"); t.className="en-tete"; t.innerHTML="<b>"+titre+'</b><button type="button" class="en-aide" aria-pressed="false" aria-label="Expliquer">?</button>'; corps.prepend(t); aide(t.querySelector("button"),cible); };
  tete(S[1].querySelector(".acc-body"),"Mémoire d'oreille",()=>$("memBody")); tete(S[3].querySelector(".acc-body"),"Études de guitaristes",()=>S[3].querySelector(".acc-body"));
  sync();
  return {choisir, aide, etat:()=>cur};
})();
