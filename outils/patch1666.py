#!/usr/bin/env python3
"""v1666 — « Deux noms, un seul accord » (Méthode, leçon 4.3) : le Sol m9 x-10-x-10-10-10 (Sol Fa La Ré, sans tierce)
devient x-10-8-10-10-x (Sol Sib Fa La), choisi par Jérémy. Les deux Sol m9 de la grille changent, rien d'autre."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1665 · 13/12</div>', '>v1666 · 13/12</div>')
i = s.find('id:"jz-deux-noms-un-accord"'); j = s.find('id:"', i + 10)
seg = s[i:j]; a = '{name:"Gm9",beats:8,voicing:"x-10-x-10-10-10",scale:"G:1",'
if seg.count(a) != 2: sys.exit('ERREUR : %d Sol m9 dans la grille' % seg.count(a))
s = s[:i] + seg.replace(a, '{name:"Gm9",beats:8,voicing:"x-10-8-10-10-x",scale:"G:1",') + s[j:]
open(F, 'w', encoding='utf-8').write(s); print('v1666 appliquée')
