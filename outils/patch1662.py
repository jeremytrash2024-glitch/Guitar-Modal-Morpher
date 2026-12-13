#!/usr/bin/env python3
"""v1662 — « Mi phrygien dominant, détour hongrois » : le Mi(b13) d'ouverture x-x-2-4-1-4 (casse-doigts, Jérémy)
devient x-7-6-5-5-x (Mi Sol# Do Mi, petit barré case 5), choisi par Jérémy. Un seul accord change."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1661 · 13/12</div>', '>v1662 · 13/12</div>')
rep('{name:"E(b13)",beats:7,sig:3.5,voicing:"x-x-2-4-1-4",scale:"E:harmonicMinor:4"}',
    '{name:"E(b13)",beats:7,sig:3.5,voicing:"x-7-6-5-5-x",scale:"E:harmonicMinor:4"}   /* v1662 */')
open(F, 'w', encoding='utf-8').write(s); print('v1662 appliquée')
