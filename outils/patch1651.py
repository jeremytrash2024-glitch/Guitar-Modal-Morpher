#!/usr/bin/env python3
"""v1651 — badge seulement : la v1650 contient maintenant aussi le correctif du grand manche (v1650b, playPluck → son du Solo).
Badge changé pour que Jérémy voie la différence avec la v1650 déjà ouverte."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
a = '>v1650 · 09/12</div>'
if s.count(a) != 1: sys.exit('ERREUR badge')
s = s.replace(a, '>v1651 · 09/12</div>')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
