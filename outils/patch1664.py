#!/usr/bin/env python3
"""v1664 — la gamme altérée (Superlocrien) écrit ses degrés comme une dominante : R b9 #9 3 #11 b13 b7
(au lieu de R b2 b3 b4 b5 b6 b7), demandé par Jérémy pour la Méthode (leçons 4.1 et 4.3) : la carte d'accord
dit 3 et b13, le manche disait b4 et b6. Seuls les noms changent ; la formule et les notes ne bougent pas."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1663 · 13/12</div>', '>v1664 · 13/12</div>')
rep('{ name: "Superlocrien (Altéré)", formula: [0,1,3,4,6,8,10], intervals: ["R","b2","b3","b4","b5","b6","b7"] }',
    '{ name: "Superlocrien (Altéré)", formula: [0,1,3,4,6,8,10], intervals: ["R","b9","#9","3","#11","b13","b7"] }   /* v1664 */')
open(F, 'w', encoding='utf-8').write(s); print('v1664 appliquée')
