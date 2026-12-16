#!/usr/bin/env python3
"""v1691 — « Note en tête » et « 📖 Formes » plus visibles (demande de Jérémy : roses, comme la note du haut). Les deux boutons passent
en tête des interrupteurs de la grille, côte à côte, bordure et texte roses ; « Note en tête » se remplit de rose quand il est sur oui."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1690 · 16/12</div>', '>v1691 · 16/12</div>')
rep('''if(window._nt && window._nt.grilleOk(gr)){ const bg=document.createElement("button"); bg.type="button"; bg.className="grid-toggle"; bg.textContent="📖 Formes"; bg.addEventListener("click",()=>window._nt.guide(gr)); toggles.appendChild(bg); }   // v1690 : le guide des formes
if(window._nt && window._nt.grilleOk(gr)) toggles.appendChild(mk("Note en tête",()=>_gridNtOn,v=>{ _gridNtOn=v; if(!v) window._nt.effacer(); if(typeof renderFretboard==="function") renderFretboard(); }));   // v1680 ; v1681 : manche 15 cases''',
'''if(window._nt && window._nt.grilleOk(gr)){   // v1691 : en tête des interrupteurs, en rose
  const bn=mk("Note en tête",()=>_gridNtOn,v=>{ _gridNtOn=v; if(!v) window._nt.effacer(); if(typeof renderFretboard==="function") renderFretboard(); }); bn.classList.add("nt-rose");   // v1680 ; v1681 : manche 15 cases
  const bg=document.createElement("button"); bg.type="button"; bg.className="grid-toggle nt-rose"; bg.textContent="📖 Formes"; bg.addEventListener("click",()=>window._nt.guide(gr));   // v1690 : le guide des formes
  toggles.insertBefore(bg, toggles.firstChild); toggles.insertBefore(bn, toggles.firstChild); }''')
rep('''const b=document.createElement("button");
const paint=()=>{
b.className="grid-toggle"+(on()?" on":"");''', '''const b=document.createElement("button");
const paint=()=>{
b.className="grid-toggle"+(on()?" on":"")+(b.classList.contains("nt-rose")?" nt-rose":"");   // v1691 : la couleur rose reste''')
rep('''.chord-diagram-wrap.nt-actif > svg{display:none !important;}   /* v1683''', '''.grid-toggle.nt-rose{border-color:#ff6fae !important;color:#ff6fae !important;font-weight:700;}
.grid-toggle.nt-rose.on{background:#ff6fae !important;color:#2a0016 !important;}
.chord-diagram-wrap.nt-actif > svg{display:none !important;}   /* v1683''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1691')
