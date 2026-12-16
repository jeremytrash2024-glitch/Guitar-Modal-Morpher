#!/usr/bin/env python3
"""v1686 — « Le mineur à tiroirs » en tête des Nouveautés (demande de Jérémy : nappe, basse, Solo et sax écrits en v1682,
Note en tête v1680-1685)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1685 · 16/12</div>', '>v1686 · 16/12</div>')
rep('const NOUVEAUTES=[\n', 'const NOUVEAUTES=[\n["fus-mineur-tiroirs-la","v1682 : le mineur à tiroirs, nappe, basse, Solo et sax réécrits ; essaie l\'interrupteur Note en tête"],   // v1686\n')
open(F, 'w', encoding='utf-8').write(s); print('OK v1686')
