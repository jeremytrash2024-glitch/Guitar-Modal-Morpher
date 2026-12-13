#!/usr/bin/env python3
"""v1655 — Montée jazz : le Sol7 devient 10-x-9-10-8-x (forme « 5 x 3 b7 R x » de la fiche Django ; en La : Mi7 7-x-6-7-5-x),
choisi par Jérémy le 13/12 : la main glisse de la case 5 vers la case 8 et y reste, au lieu de redescendre en case 3.
La quinte (Ré) est en basse. Un seul accord change."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1654 · 13/12</div>', '>v1655 · 13/12</div>')
rep('{deg:1,seventh:true,mode:"Dorien b2 (ii)",voicing:"x-5-7-5-6-x"},{deg:4,seventh:true,mode:"Mixo b13 (V)",voicing:"3-x-3-4-3-x"}',
    '{deg:1,seventh:true,mode:"Dorien b2 (ii)",voicing:"x-5-7-5-6-x"},{deg:4,seventh:true,mode:"Mixo b13 (V)",voicing:"10-x-9-10-8-x"}')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
