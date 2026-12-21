import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1767 — Étude modale en paysage, d'après la maquette v2 validée par Jérémy (« comme la deuxième maquette, c'est bien ») :
# manche à gauche (59 %), l'étape choisie à droite sans défilement, les 4 étapes en onglets avec ← à leur gauche ;
# le manche ne montre qu'un mode (celui du curseur), les notes qui vont changer en orange / celles qui sont arrivées en vert,
# tout en bleu à l'étape 4 et pendant l'accompagnement ; légende courte ; plus de phrase d'intro ; étape 4 avec les diagrammes.
rep('>v1766 · 21/12</div>','>v1767 · 21/12</div>')
# 1. le manche : un mode à la fois
rep('''const _perfSeul=document.body.classList.contains("perf-on");   // v1759 : plein écran = le mode seul
if(_perfSeul && !(p<50 ? inS : inT)) continue;''','''const _perfSeul=document.body.classList.contains("perf-on");   // v1759 : plein écran = le mode seul
const _paysSeul=!_perfSeul && document.body.classList.contains("ep-pays");   // v1767 : l'Étude en paysage, un mode à la fois
const _paysAccent=_paysSeul && window._epOnglet!==4 && !(typeof backingOn!=="undefined" && backingOn);
if((_perfSeul||_paysSeul) && !(p<50 ? inS : inT)) continue;''')
rep('''if((inS&&inT) || _magicSeul || _perfSeul){''','''if(_paysSeul){   // bleu ; à gauche du curseur, en orange les notes qui vont changer ; à droite, en vert celles qui sont arrivées
label = p<50 ? srcLabel : tgtLabel; fill="#4d82e8"; stroke="#6f9cf0"; strokeW=2;
if(_paysAccent && !(inS&&inT)){ if(p<50){ fill="#f0851f"; stroke="#f5a623"; } else { fill="#2fb36a"; stroke="#5fd08e"; } }
} else if((inS&&inT) || _magicSeul || _perfSeul){''')
rep('''const _estCarac = !_arpSeul && !isRoot''','''const _estCarac = !_paysSeul && !_arpSeul && !isRoot''')
# 2. la légende courte, qui suit le curseur et l'étape
rep(''' $("epLegende").innerHTML=`<span><i style="background:#4d82e8"></i>Dans les deux modes</span>''',''' if(document.body.classList.contains("ep-pays")) legendePays(); else $("epLegende").innerHTML=`<span><i style="background:#4d82e8"></i>Dans les deux modes</span>''')
rep('''function rendreEtat(){
 if(!$("etudeParcours")) return;''','''function legendePays(){   // v1767
 const c=appState.chain, st=appState.chainStep, p=appState.morphProgress, m=p<50?c[st]:c[st+1]; if(!m) return;
 const joue=window._epOnglet===4 || backingOn;
 $("epLegende").innerHTML = joue ? `<span><i style="background:#4d82e8"></i>${nomMode(m)}, le mode qui joue</span>`
   : p<50 ? `<span><i style="background:#4d82e8"></i>${nomMode(m)}</span><span><i style="background:#f0851f"></i>les notes qui vont changer</span>`
          : `<span><i style="background:#4d82e8"></i>${nomMode(m)}</span><span><i style="background:#2fb36a"></i>les notes qui sont arrivées</span>`;
}
window._epLegendePays=legendePays;
function ongletPays(n){   // v1767 : en paysage, une étape à la fois
 window._epOnglet=n;
 ["epC1","epC2","epC3","epC4"].forEach((id,i)=>{ const c=$(id); if(c) c.classList.toggle("ep-on", i===n-1); });
 document.querySelectorAll("#epRail button[data-n]").forEach(b=>b.classList.toggle("ep-on", +b.dataset.n===n));
 const ep=$("etudeParcours"); if(ep) ep.scrollTop=0;
 legendePays(); if(typeof _ebCarte==="function") _ebCarte(); renderFretboard();
}
function paysage(){   // téléphone couché : l'Étude passe en deux colonnes
 const oui=document.body.classList.contains("etude-parcours") && !document.body.classList.contains("etude-sousvue") && window.matchMedia("(orientation: landscape) and (max-height: 600px)").matches;
 const avant=document.body.classList.contains("ep-pays");
 document.body.classList.toggle("ep-pays", oui);
 if(oui){ if(!window._epOnglet) window._epOnglet=1; ongletPays(window._epOnglet); }
 else if(avant){ rendre(); renderFretboard(); }
}
window.addEventListener("resize",()=>setTimeout(paysage,80));
window.addEventListener("orientationchange",()=>setTimeout(paysage,200));
function rendreEtat(){
 if(!$("etudeParcours")) return;
 if(document.body.classList.contains("ep-pays")) legendePays();''')
# 3. les onglets : en paysage ils montrent l'étape, en portrait ils font défiler comme avant ; ← à leur gauche
rep('''   b.addEventListener("click",()=>$(c).scrollIntoView({behavior:"smooth",block:"start"})); $("epRail").appendChild(b); });''',
'''   b.dataset.n=n; b.addEventListener("click",()=>{ if(document.body.classList.contains("ep-pays")) ongletPays(+n); else $(c).scrollIntoView({behavior:"smooth",block:"start"}); }); $("epRail").appendChild(b); });
 { const r=document.createElement("button"); r.type="button"; r.className="ep-retour"; r.textContent="←"; r.setAttribute("aria-label","Retour à l'accueil");
   r.addEventListener("click",()=>{ const a=document.getElementById("appBackBtn"); if(a) a.click(); }); $("epRail").prepend(r); }   // v1767''')
rep('''function entrer(){
 construire();''','''function entrer(){
 construire(); setTimeout(paysage,60);''')
# 4. la mise en page
rep('''body.etude-parcours #epLegende{display:flex;}''','''body.etude-parcours #epLegende{display:flex;}
/* v1767 — paysage : deux colonnes (maquette v2) */
.ep-retour{display:none;}
body.ep-pays{overflow:hidden;}
body.ep-pays::before{content:"";position:fixed;inset:0;background:#000;z-index:40;}
body.ep-pays #boardScroll{position:fixed !important;left:4px;top:4px;width:calc(59vw - 8px);height:calc(100vh - 34px);height:calc(100dvh - 34px);overflow:hidden !important;z-index:41;margin:0 !important;}
body.ep-pays svg#board{width:100% !important;min-width:0 !important;height:100% !important;max-height:none !important;}
body.ep-pays #epLegende{position:fixed;left:4px;bottom:4px;width:calc(59vw - 8px);justify-content:center;z-index:41;padding:2px;font-size:.68rem;}
body.ep-pays #etudeParcours{position:fixed;right:0;top:0;width:41vw;height:100vh;height:100dvh;overflow-y:auto;padding:6px 10px 14px;box-sizing:border-box;background:#0d0f16;border-left:1px solid #1f2436;z-index:42;}
body.ep-pays .ep-intro{display:none !important;}
body.ep-pays .ep-carte{display:none;margin:6px 0;}
body.ep-pays .ep-carte.ep-on{display:block;}
body.ep-pays .ep-rail{position:sticky;top:-6px;z-index:2;background:#0d0f16;padding:2px 0 4px;}
body.ep-pays .ep-rail button{padding:3px 2px;font-size:.58rem;}
body.ep-pays .ep-rail button b{font-size:.85rem;}
body.ep-pays .ep-rail button.ep-on{border-color:#4d82e8;background:#1e2a4a;color:#fff;}
body.ep-pays .ep-retour{display:block;flex:0 0 38px;border-radius:50%;border:2px solid #2b3a66;background:#141a2e;color:#fff;font-size:1rem;}
body.ep-pays .ep-oreille{display:none !important;}
body.ep-pays #etudeParcours{zoom:.72;width:calc(41vw / .72);height:calc(100vh / .72);height:calc(100dvh / .72);}   /* la colonne en plus petit : tout tient sans défiler */
body.ep-pays .ep-carte{background:none;border:0;padding:2px 0;}
body.ep-pays .ep-carte .ep-titre, body.ep-pays .ep-carte > .ep-sous{display:none;}
body.ep-pays #epArpTxt{display:block !important;font-size:.75rem;margin:2px 0;}
body.ep-pays .ep-ligne{gap:6px;margin:5px 0;}
body.ep-pays .ep-ligne button, body.ep-pays #etudeParcours .pill-btn{padding:6px 11px !important;font-size:.82rem !important;min-height:0 !important;}
body.ep-pays .ep-change{font-size:.85rem;padding:6px 9px;line-height:1.45;}
body.ep-pays .ep-vamp{font-size:.8rem;}
body.ep-pays .ep-vamp .ep-acc{width:124px;}
body.ep-pays .ep-rail .ep-retour{height:38px;align-self:center;padding:0;}
body.ep-pays .ep-rail{align-items:stretch;}
body.ep-pays #appBackBtn, body.ep-pays #landBarBtn, body.ep-pays #transportFlottant{display:none !important;}
.ep-vamp .ep-dd{display:flex;gap:10px;margin-top:4px;flex:1 1 100%;}
.ep-vamp .ep-acc{width:84px;text-align:center;border:1px solid transparent;border-radius:9px;padding:2px 3px;opacity:.6;font-size:.75rem;}
.ep-vamp .ep-acc.joue, .ep-vamp .ep-dd:not(:has(.joue)) .ep-acc{opacity:1;}
.ep-vamp .ep-acc.joue{border-color:#ffd54a;background:rgba(255,213,74,.08);}
.ep-vamp .ep-acc b{display:block;white-space:nowrap;}
.ep-vamp .ep-acc svg{width:100%;height:auto;}''')
# 5. étape 4 en paysage : les deux accords du mode qui joue en diagrammes, le suivant en texte
rep('''function _ebCarte(){
  const box=document.getElementById("epVamp"); if(!box) return;
  let P; try{ P=_ebPlan(appState.chain); }catch(e){ box.innerHTML=""; return; }
  const fr=s=>(typeof _accFr==="function") ? _accFr(s) : s;''','''function _ebCarte(){
  const box=document.getElementById("epVamp"); if(!box) return;
  let P; try{ P=_ebPlan(appState.chain); }catch(e){ box.innerHTML=""; return; }
  const fr=s=>(typeof _accFr==="function") ? _accFr(s) : s;
  if(document.body.classList.contains("ep-pays")){   // v1767 : en paysage, le mode qui joue en diagrammes, le suivant en texte
    const n=P.length, k=backingOn ? _ebEtat.mode : Math.min(n-1, appState.chainStep+(appState.morphProgress>=50?1:0)), M=P[k], N=P[(k+1)%n];
    const jA=backingOn && _ebEtat.mesure%2===0, jB=backingOn && !jA, dA=_ebDoigte(M.A,null), dB=_ebDoigte(M.B, dA?dA.moy:null);
    box.innerHTML=`<div class="ep-vamp on"><span class="ep-vamp-m">${modeOf(M.ref).name}${backingOn?" · joue":""}</span><div class="ep-dd"></div></div>`
      +`<div class="ep-vamp"><span class="ep-vamp-m">ensuite : ${modeOf(N.ref).name}</span><span class="ep-vamp-a">${fr(N.A.nom)}</span><span class="ep-vamp-f">↔</span><span class="ep-vamp-a">${fr(N.B.nom)}</span></div>`;
    const dd=box.querySelector(".ep-dd");
    [[M.A,dA,jA],[M.B,dB,jB]].forEach(([acc,d,j])=>{ const c=document.createElement("div"); c.className="ep-acc"+(j?" joue":"");
      const b=document.createElement("b"); b.textContent=fr(acc.nom); c.appendChild(b);
      if(d){ const v=d.f.map(x=>({fret:x})); c.appendChild(buildChordDiagramSVG(v,{rootString:v.findIndex(o=>o.fret!==null)})); }
      else { const s=document.createElement("div"); s.className="perf-acc-sans"; s.textContent="pas de doigté écrit"; c.appendChild(s); }
      dd.appendChild(c); });
    return;
  }''')
# 6. l'accompagnement qui démarre ou s'arrête redessine le manche (tout bleu pendant qu'il joue)
rep('''  if(typeof _ebCarte==="function") _ebCarte();
}
let _ebJeton=0;''','''  if(typeof _ebCarte==="function") _ebCarte();
  if(document.body.classList.contains("ep-pays")){ try{ renderFretboard(); window._epLegendePays && window._epLegendePays(); }catch(e){} }   // v1767
}
let _ebJeton=0;''')
rep('''if(btn) btn.innerHTML="&#9654; Backing";
});
}''','''if(btn) btn.innerHTML="&#9654; Backing";
});
if(document.body.classList.contains("ep-pays")){ try{ renderFretboard(); window._epLegendePays && window._epLegendePays(); if(typeof _ebCarte==="function") _ebCarte(); }catch(e){} }   // v1767
}''')
open(p,'w',encoding='utf-8').write(s); print("ok")
