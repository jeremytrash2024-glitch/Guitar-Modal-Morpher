import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
rep('>v1762 · 21/12</div>','>v1763 · 21/12</div>')
code=open('outils/etude1763-doigtes.js',encoding='utf-8').read()
rep('''let _ebSonne=0, _ebReprise=null;''', code+'''let _ebSonne=0, _ebReprise=null;''')
rep('''  document.getElementById("perfNext").textContent=fr(P[(k+1)%n].A.nom); document.getElementById("perfPrev").textContent=fr(P[(k-1+n)%n].A.nom); diag.innerHTML=""; }''',
'''  document.getElementById("perfNext").textContent=fr(P[(k+1)%n].A.nom); document.getElementById("perfPrev").textContent=fr(P[(k-1+n)%n].A.nom); _ebPerfDiagrammes(); }   // v1763 : les deux accords du mode''')
rep('''  if(typeof _ebCarte==="function") _ebCarte();
}
function _ebPlanifier(){''','''  if(typeof _ebCarte==="function") _ebCarte();
  if(perfActive) _ebPerfSurbrillance();   // v1763
}
function _ebPlanifier(){''')
rep('''.perf-diagram { width: 78px; flex-shrink: 0; }''','''.perf-diagram { width: 78px; flex-shrink: 0; }
.perf-diagram:has(.perf-acc) { width:auto; display:flex; gap:10px; align-items:flex-start; }   /* v1763 : les deux accords du mode */
.perf-acc { width:84px; border-radius:10px; padding:4px 4px 2px; border:1px solid transparent; opacity:.6; text-align:center; }
.perf-acc.joue, .perf-diagram:not(:has(.joue)) .perf-acc { opacity:1; }
.perf-acc.joue { border-color:#ffd54a; background:rgba(255,213,74,.08); }
.perf-acc-nom { font-size:.8rem; font-weight:700; color:#e8eefc; margin-bottom:2px; white-space:nowrap; }
.perf-acc-sans { font-size:.7rem; color:#8a93a8; padding:18px 2px; }''')
open(p,'w',encoding='utf-8').write(s); print("ok")
