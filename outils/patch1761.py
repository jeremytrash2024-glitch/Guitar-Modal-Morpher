import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1761 — plein écran, un vrai lecture / pause (Jérémy : « plutôt un play / pause pour repartir d'où on veut »).
# ⏸ garde la mesure qui sonne ; ▶ repart de là. ‹ › choisit un mode : à l'arrêt, ▶ repart de ce mode ; en lecture, on y saute sans s'arrêter.
rep('>v1760 · 21/12</div>','>v1761 · 21/12</div>')
rep('''function startBacking(){''','''let _ebSonne=0, _ebReprise=null;   // v1761 : la mesure qui sonne ; d'où repartir en plein écran
function startBacking(depart){''')
rep('''_ebPlanCourant=_ebPlan(appState.chain); _ebNum=0; _ebEtat={mode:0, mesure:0};''','''_ebPlanCourant=_ebPlan(appState.chain); _ebNum=(typeof depart==="number" && depart>0) ? Math.floor(depart) : 0;
  _ebEtat={mode:Math.floor(_ebNum/4)%_ebPlanCourant.length, mesure:_ebNum%4}; _ebSonne=_ebNum;''')
rep('''backingTimers.push(setTimeout(()=>{ if(!backingOn) return; _ebEtat={mode:k, mesure:j}; _ebEcran(k, j, bar); }, dt));''','''backingTimers.push(setTimeout(()=>{ if(!backingOn) return; _ebEtat={mode:k, mesure:j}; _ebSonne=num; _ebEcran(k, j, bar); }, dt));''')
rep('''document.getElementById("perfBackingBtn").addEventListener("click",()=>{ backingOn ? stopBacking() : startBacking(); });''',
'''document.getElementById("perfBackingBtn").addEventListener("click",()=>{   // v1761 : lecture / pause
  if(backingOn){ const n=Math.max(1,appState.chain.length); _ebReprise=_ebSonne%(4*n); stopBacking(); const b=document.getElementById("perfBackingBtn"); if(b) b.innerHTML="▶"; }
  else { const d=(_ebReprise!==null) ? _ebReprise : Math.max(0,perfIdx)*4; _ebReprise=null; startBacking(d); } });''')
rep('''i=((i%n)+n)%n;
perfIdx=i;
stopBacking();''','''i=((i%n)+n)%n;
perfIdx=i;
const _etait=backingOn;   // v1761 : en lecture, on saute au mode choisi sans s'arrêter ; à l'arrêt, ▶ repartira de là
stopBacking();''')
rep('''updatePerfDisplay(appState.target, c[0], appState.source);
}
}''','''updatePerfDisplay(appState.target, c[0], appState.source);
}
if(_etait) startBacking(i*4); else { _ebReprise=i*4; const b=document.getElementById("perfBackingBtn"); if(b) b.innerHTML="▶"; }
}''')
rep('''function exitPerf(){
perfActive=false;''','''function exitPerf(){
perfActive=false; _ebReprise=null;''')
rep('''<button class="pill-btn" id="perfBackingBtn">&#9654;</button>''','''<button class="pill-btn" id="perfBackingBtn">▶</button>''')
open(p,'w',encoding='utf-8').write(s); print("ok")
