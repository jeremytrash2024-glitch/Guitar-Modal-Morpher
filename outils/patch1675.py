#!/usr/bin/env python3
"""v1675 — « Un diminué, quatre sorties », partie B : Mi m7 x-7-9-7-8-x → x-7-5-7-8-x (choix de Jérémy pour la leçon 5.2 de la Méthode, comme en 4.2). La note grave (Mi, corde de La case 7) ne bouge pas : la basse écrite reste juste."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1674 · 13/12</div>', '>v1675 · 13/12</div>')
i = s.index('{id:"jz-diminue-quatre-sorties"'); j = s.index('{id:"jz-modulations-tierces-min"', i)
bloc = s[i:j]
if bloc.count('{name:"Em7",beats:4,voicing:"x-7-9-7-8-x"') != 1: sys.exit('ERREUR Em7')
s = s[:i] + bloc.replace('{name:"Em7",beats:4,voicing:"x-7-9-7-8-x"', '{name:"Em7",beats:4,voicing:"x-7-5-7-8-x"') + s[j:]
open(F, 'w', encoding='utf-8').write(s); print('OK v1675')
