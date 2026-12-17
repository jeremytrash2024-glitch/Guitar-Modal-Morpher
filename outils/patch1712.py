#!/usr/bin/env python3
"""v1712 — manche cadré du portrait, « arpège seul » : toutes les cases de l'arpège dans les 5 cases montrées, comme l'outil Arpèges
(Jérémy : « mais il en manque » — Mi m11 7e : une seule case par hauteur, choisie sur tout le manche, laissait des cordes vides
dans le cadre). Manche entier (paysage, sans grille) : inchangé, une case par hauteur."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1711 · 17/12</div>', '>v1712 · 17/12</div>')
rep('''const _arpGarde = (_arpSeul && _arpSeul.pcs) ? (()=>{   // v1575''', '''const _arpGarde = (_arpSeul && _arpSeul.pcs && (window._FW||50)!==80) ? (()=>{   // v1712 : cadré (portrait), toutes les cases — v1575''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1712')
