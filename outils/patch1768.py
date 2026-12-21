import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1768 — Étude en paysage (Jérémy : « bon travail, mais je voudrais retrouver mon bouton play / pause ») : à l'étape 4, le bouton
# de l'accompagnement fait lecture / pause comme en plein écran (⏸ garde la mesure, ▶ Reprendre repart de là) ; ‹ › autour du nom
# du mode choisissent d'où repartir (à l'arrêt) ou y sautent (en lecture).
rep('>v1767 · 21/12</div>','>v1768 · 21/12</div>')
rep('''let _ebSonne=0, _ebReprise=null;''','''let _ebSonne=0, _ebReprise=null;
function _ebModeAffiche(){   // v1768 : le mode qui joue, celui de la pause, sinon celui du curseur
  const n=Math.max(1,appState.chain.length);
  if(backingOn) return _ebEtat.mode%n;
  if(_ebReprise!==null) return Math.floor(_ebReprise/4)%n;
  return Math.min(n-1, appState.chainStep+(appState.morphProgress>=50?1:0));
}
function _ebPlayPause(){
  const n=Math.max(1,appState.chain.length);
  if(backingOn){ _ebReprise=_ebSonne%(4*n); stopBacking(); }
  else { const d=(_ebReprise!==null) ? _ebReprise : _ebModeAffiche()*4; _ebReprise=null; startBacking(d); }
}
function _ebChoisirMode(sens){
  const n=Math.max(1,appState.chain.length), k=((_ebModeAffiche()+sens)%n+n)%n;
  if(backingOn){ stopBacking(); startBacking(k*4); }
  else { _ebReprise=null; const segs=Math.max(1,n-1); updateMorphUI(Math.min(100,k/segs*100)); renderFretboard(); }
  if(typeof _ebCarte==="function") _ebCarte(); if(window._epRendreEtat) window._epRendreEtat();
}''')
rep('''    const n=P.length, k=backingOn ? _ebEtat.mode : Math.min(n-1, appState.chainStep+(appState.morphProgress>=50?1:0)), M=P[k], N=P[(k+1)%n];''',
'''    const n=P.length, k=_ebModeAffiche(), M=P[k], N=P[(k+1)%n];''')
rep('''    box.innerHTML=`<div class="ep-vamp on"><span class="ep-vamp-m">${modeOf(M.ref).name}${backingOn?" · joue":""}</span><div class="ep-dd"></div></div>`''',
'''    const etat=backingOn ? " · joue" : (_ebReprise!==null ? " · en pause" : "");
    box.innerHTML=`<div class="ep-vamp on"><span class="ep-vamp-m ep-mtete">${n>1?'<button type="button" class="ep-mnav" data-s="-1" aria-label="Mode précédent">‹</button>':''}<span>${modeOf(M.ref).name}${etat}</span>${n>1?'<button type="button" class="ep-mnav" data-s="1" aria-label="Mode suivant">›</button>':''}</span><div class="ep-dd"></div></div>`''')
rep('''    const dd=box.querySelector(".ep-dd");''','''    box.querySelectorAll(".ep-mnav").forEach(b=>b.addEventListener("click",()=>_ebChoisirMode(+b.dataset.s)));
    const dd=box.querySelector(".ep-dd");''')
rep(''' const acc=bouton("","primary",()=>{ clic("backingBtn"); setTimeout(rendreEtat,50); },"epBacking");''',
''' const acc=bouton("","primary",()=>{ if(document.body.classList.contains("ep-pays")) _ebPlayPause(); else clic("backingBtn"); setTimeout(rendreEtat,50); },"epBacking");''')
rep(''' $("epBacking").textContent = backingOn ? "■ Arrêter l'accompagnement" : "▶ Accompagnement";''',
''' $("epBacking").textContent = document.body.classList.contains("ep-pays")
   ? (backingOn ? "⏸ Pause" : (_ebReprise!==null ? "▶ Reprendre" : "▶ Jouer"))   // v1768 : lecture / pause en paysage
   : (backingOn ? "■ Arrêter l'accompagnement" : "▶ Accompagnement");''')
rep('''window._epLegendePays=legendePays;''','''window._epLegendePays=legendePays; window._epRendreEtat=()=>rendreEtat();''')
rep('''.ep-vamp .ep-acc svg{width:100%;height:auto;}''','''.ep-vamp .ep-acc svg{width:100%;height:auto;}
.ep-mtete{display:flex !important;align-items:center;gap:8px;}
.ep-mnav{width:30px;height:30px;border-radius:50%;border:0;background:#171a26;color:#e8eef8;font-size:1.1rem;line-height:1;padding:0;}''')
open(p,'w',encoding='utf-8').write(s); print("ok")
