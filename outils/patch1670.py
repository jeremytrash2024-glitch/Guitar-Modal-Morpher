#!/usr/bin/env python3
"""v1670 — « Deux notes changent de pays » : la rythmique passe de la nylon à l'électrique claire (Jérémy : on ne la distingue pas du koto,
deux cordes pincées dans le même registre)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1669 · 13/12</div>', '>v1670 · 13/12</div>')
i = s.find('{id:"prog-byzantin-koto"'); j = s.find('name:"Deux notes changent de pays', i)
seg = s[i:j]; a = 'voix:"nylon", basseSon:"fretlessReel"'
if seg.count(a) != 1: sys.exit('ERREUR voix')
s = s[:i] + seg.replace(a, 'voix:"guitar", guitare:"electric", basseSon:"fretlessReel"') + s[j:]   # v1670
open(F, 'w', encoding='utf-8').write(s); print('v1670 appliquée')
