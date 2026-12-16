#!/usr/bin/env python3
"""v1683 — Note en tête : les diagrammes restaient couchés en portrait (Jérémy, captures 16/12).
Cause : la forme jouée était glissée DANS .chord-diagram-wrap ; en passant de paysage (Par 6 : diagrammes couchés) à portrait,
_accOrienter redressait le premier svg trouvé — celui de la forme jouée — et laissait l'accord de la grille couché.
Correctif : _accOrienter ne prend que le diagramme de la carte (enfant direct du cadre) et traite à part celui de la forme jouée ;
le diagramme de la carte est masqué par une classe du cadre (plus par son style, qu'un redressement remplace) ;
la forme jouée suit l'orientation du moment (couchée en Par 6 / Par 8, debout sinon)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1682 · 16/12</div>', '>v1683 · 16/12</div>')
rep('''  cartes.forEach(c=>{ const sv=c.querySelector(".chord-diagram-wrap svg"); if(!sv) return;
    if(coucher && !c.classList.contains("acc-hors")) _diagCoucher(sv); else if(!coucher && sv.dataset.couche) _diagRedresser(sv); });''',
'''  cartes.forEach(c=>{ [c.querySelector(".chord-diagram-wrap > svg"), c.querySelector(".nt-forme svg")].forEach(sv=>{ if(!sv) return;   // v1683 : le diagramme de la carte, et à part celui de la forme jouée (Note en tête)
    if(coucher && !c.classList.contains("acc-hors")) _diagCoucher(sv); else if(!coucher && sv.dataset.couche) _diagRedresser(sv); }); });''')
rep('''#ntSeq svg{max-width:124px;cursor:pointer;}''', '''#ntSeq svg{max-width:124px;cursor:pointer;}
.chord-diagram-wrap.nt-actif > svg{display:none !important;}   /* v1683 : la forme jouée remplace le diagramme de la carte */''')
rep(''' document.querySelectorAll("[data-nt-cache]").forEach(e=>{ e.style.display=e.dataset.ntCache; e.removeAttribute("data-nt-cache"); });''',
    ''' document.querySelectorAll(".nt-actif").forEach(e=>e.classList.remove("nt-actif"));''')
rep(''' const orig=cc.querySelector(".chord-diagram-wrap svg")||cc.querySelector("svg"); let svg=null;''', ''' const wrap=cc.querySelector(".chord-diagram-wrap"), orig=wrap ? wrap.querySelector(":scope > svg") : null; let svg=null;''')
rep(''' if(orig && orig.parentNode){ orig.dataset.ntCache=orig.style.display||""; orig.style.display="none"; orig.parentNode.insertBefore(box, orig); } else cc.appendChild(box);''',
    ''' if(wrap){ wrap.classList.add("nt-actif"); wrap.insertBefore(box, wrap.firstChild); } else cc.appendChild(box);
 if(document.body.classList.contains("acc-couche") && !cc.classList.contains("acc-hors") && typeof _diagCoucher==="function") _diagCoucher(svg);   // v1683 : couchée en Par 6 / Par 8, comme les autres''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1683')
