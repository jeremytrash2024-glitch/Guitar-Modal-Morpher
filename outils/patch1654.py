#!/usr/bin/env python3
"""v1654 — Montée jazz : le m7 du début devient x-R-5-b7-b3-x (en La : Sim7 x-2-4-2-3-x, en Do : Rém7 x-5-7-5-6-x),
demandé par Jérémy le 13/12 (il proposait x-x-4-4-3-5 ou x-2-4-2-3-x ; on garde celui qui a la fondamentale en basse).
Un seul accord change."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1653 · 11/12</div>', '>v1654 · 13/12</div>')
rep('steps:[{deg:1,seventh:true,mode:"Dorien b2 (ii)",voicing:"x-5-x-5-6-5"},{deg:4,seventh:true,mode:"Mixo b13 (V)",voicing:"3-x-3-4-3-x"}',
    'steps:[{deg:1,seventh:true,mode:"Dorien b2 (ii)",voicing:"x-5-7-5-6-x"},{deg:4,seventh:true,mode:"Mixo b13 (V)",voicing:"3-x-3-4-3-x"}')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
