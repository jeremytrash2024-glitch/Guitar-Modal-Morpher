#!/usr/bin/env python3
"""v1663 — Méthode Morpher, palier 4 (choix de Jérémy) :
- « La substitution tritonique » : Mi m7 x-7-9-7-8-x (même écart que celui refusé en leçon 1.1) devient x-7-5-7-8-x,
  la forme du Ré m7 x-5-3-5-6-x deux cases plus haut (Mi Sol Ré Sol).
- « La note qui frotte » : Mi m7 0-2-0-0-0-0 (cinq cordes à vide) devient 0-2-2-0-3-0 (trois cordes à vide), comme en leçon 1.1."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def cut(a, b):
    i = s.find(a); j = s.find(b, i)
    if i < 0 or j < 0: sys.exit('ERREUR : bornes introuvables ' + a)
    return i, j
def rep_in(i, j, a, b, n):
    global s
    seg = s[i:j]
    if seg.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (seg.count(a), a[:80]))
    s = s[:i] + seg.replace(a, b) + s[j:]
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1662 · 13/12</div>', '>v1663 · 13/12</div>')
i, j = cut('id:"jz-substitution-triton"', 'id:"jz-notes-qui-frottent"')
rep_in(i, j, '{name:"Em7",beats:4,voicing:"x-7-9-7-8-x",scale:"E:2",', '{name:"Em7",beats:4,voicing:"x-7-5-7-8-x",scale:"E:2",', 2)
i, j = cut('id:"jz-notes-qui-frottent"', '{name:"Cmaj7#11"')
rep_in(i, j, '{name:"Em7",beats:8,voicing:"0-2-0-0-0-0",scale:"E:2",', '{name:"Em7",beats:8,voicing:"0-2-2-0-3-0",scale:"E:2",', 1)
open(F, 'w', encoding='utf-8').write(s); print('v1663 appliquée')
