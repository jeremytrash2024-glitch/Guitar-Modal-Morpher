import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1769 — plein écran, téléphone couché (Jérémy : « plein écran à améliorer » ; maquette choisie : colonne à droite, petites ‹ › en bas,
# plus de noms sur les côtés ; puis « diagrammes plus grands », « nom de l'accord en double »). Le manche tenait plus haut que l'écran :
# il cachait le nom du mode et les diagrammes / boutons se posaient sur les cordes graves.
rep('>v1768 · 21/12</div>','>v1769 · 21/12</div>')
rep('''.perf-bpm { font-size: .8rem; color: var(--text-dim); margin-left: auto; }''','''.perf-bpm { font-size: .8rem; color: var(--text-dim); margin-left: auto; }
@media (orientation: landscape) and (max-height: 600px){   /* v1769 : manche à gauche, colonne à droite */
.perf-overlay.active{ display:grid; grid-template-columns:minmax(0,1fr) 252px; grid-template-rows:auto minmax(0,1fr); column-gap:12px; row-gap:6px; padding:10px 12px; }
.perf-stage{ grid-column:1; grid-row:1 / 3; min-height:0; height:100%; }
.perf-side-arrow, .perf-side-chord{ display:none !important; }
.perf-chord-now{ display:none; }
.perf-board-wrap{ height:100%; overflow:hidden; }
.perf-board-wrap svg{ width:100% !important; height:100% !important; max-height:100%; min-width:0 !important; }
.perf-top{ grid-column:2; grid-row:1; gap:0; }
.perf-mode{ font-size:.85rem; line-height:1.25; color:#e8eefc; font-weight:700; }
.perf-bottom{ grid-column:2; grid-row:2; display:grid; grid-template-columns:repeat(4,1fr); gap:6px; align-content:space-between; min-height:0; }
.perf-bottom .perf-diagram{ grid-column:1 / 5; order:-1; justify-content:center; }
.perf-bottom .pill-btn{ min-width:0 !important; width:100%; padding:8px 0; font-size:1.2rem; }
.perf-bottom #perfPrevBtn{ order:1 } .perf-bottom #perfBackingBtn{ order:2 } .perf-bottom #perfNextBtn{ order:3 } .perf-bottom #perfExitBtn{ order:4 }
.perf-bpm{ grid-column:1 / 5; order:5; text-align:center; margin:0; }
.perf-acc{ width:118px; }
.perf-acc-nom{ font-size:.9rem; }
}''')
open(p,'w',encoding='utf-8').write(s); print("ok")
