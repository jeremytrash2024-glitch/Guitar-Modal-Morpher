#!/usr/bin/env python3
"""v1692 — « Note en tête » et « 📖 Formes » aussi dans le panneau 🎚 du paysage (demande de Jérémy), en tête des interrupteurs, en rose,
visibles seulement sur les grilles où Note en tête est proposé ; l'état suit celui du bouton du portrait."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1691 · 16/12</div>', '>v1692 · 16/12</div>')
rep('''    { const sb=document.createElement("button"); sb.type="button"; sb.className="cp-ch cp-ouvre cp-ouvre1"; sb.textContent="📖 Solfège";''',
'''    { const okG=()=>!!(window._nt && typeof _activeGrid!=="undefined" && _activeGrid && window._nt.grilleOk(_activeGrid));   // v1692 : Note en tête et Formes, en tête du panneau, en rose
      const nb=document.createElement("button"); nb.type="button"; nb.className="cp-ch nt-rose"; nb.id="cpNoteTete"; nb.textContent="Note en tête";
      const fb=document.createElement("button"); fb.type="button"; fb.className="cp-ch nt-rose"; fb.id="cpFormes"; fb.textContent="📖 Formes";
      const paintN=()=>{ const v=okG(); nb.style.display=fb.style.display=v?"":"none"; nb.classList.toggle("on", !!_gridNtOn); nb.setAttribute("aria-pressed", _gridNtOn?"true":"false"); };
      nb.addEventListener("click",e=>{ e.stopPropagation(); _gridNtOn=!_gridNtOn; if(!_gridNtOn && window._nt) window._nt.effacer(); if(typeof renderFretboard==="function") renderFretboard(); paintN(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); });
      fb.addEventListener("click",e=>{ e.stopPropagation(); if(okG()) window._nt.guide(_activeGrid); });
      paintN(); queueMicrotask(()=>{ rangee.insertBefore(fb, rangee.firstChild); rangee.insertBefore(nb, rangee.firstChild); _gridToggleSync.push({b:nb, paint:paintN}); paintN(); }); }   // inscrit une fois posé (le tri des boutons débranchés l'enlèverait sinon)
    { const sb=document.createElement("button"); sb.type="button"; sb.className="cp-ch cp-ouvre cp-ouvre1"; sb.textContent="📖 Solfège";''')
rep('''.grid-toggle.nt-rose{border-color:#ff6fae !important;color:#ff6fae !important;font-weight:700;}''', '''.grid-toggle.nt-rose,#couchesPanel .cp-ch.nt-rose{border-color:#ff6fae !important;color:#ff6fae !important;font-weight:700;}
#couchesPanel .cp-ch.nt-rose.on{background:#ff6fae !important;color:#2a0016 !important;}''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1692')
