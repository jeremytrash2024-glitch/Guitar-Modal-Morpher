#!/usr/bin/env python3
"""v1653 — Couleurs modales : doigtés pris dans les fiches d'accords de Jérémy (Djangolizer « Jazz Manouche Chords »
+ jazz-guitar-licks.com « 4 Minor 7 Chords » et « add9, maj9, 9 », 11/12). 101 des 119 doigtés étaient déjà des formes
des fiches ; on ne change que les autres, plus ce qu'il faut autour pour garder le mécanisme de la grille (choix de Jérémy :
garder la note tenue / le geste, accord absent des fiches → le plus proche des fiches, « Tension altérée » tout en case 7-8)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
def grille(nom, changes, com=None):
    """remplace à l'intérieur de l'objet de la grille seulement"""
    global s
    a = s.index('{ name:"%s"' % nom); b = s.index('] },', a) + 4; g = s[a:b]
    for x, y, n in changes:
        if g.count(x) != n: sys.exit('ERREUR %s : %d occurrence(s) pour %s' % (nom, g.count(x), x))
        g = g.replace(x, y)
    if com:
        i = g.index('//'); j = g.index('\n', i); g = g[:i] + '// ' + com + g[j:]
    s = s[:a] + g + s[b:]
rep('>v1652 · 09/12</div>', '>v1653 · 11/12</div>')
grille('Le Si reste au cœur', [('{explicit:true,rootDeg:3,iv:[0,4,7,11,6],nom:"maj7#11",mode:"Lydien",voicing:"x-8-9-9-10-x"}',
                                '{explicit:true,rootDeg:3,iv:[0,4,7,11,2],nom:"maj9",mode:"Lydien",voicing:"x-8-7-9-8-x"}', 1)],
       'v1615 : le Si, corde de Ré case 9, sous 7 accords sur 8 ; v1653 : Fa maj7#11 absent des fiches → Fa maj9 (fiche jazz-guitar-licks)')
grille('Ascension lydienne', [('voicing:"x-8-10-10-10-8"', 'voicing:"x-8-10-10-10-x"', 1)],
       'v1618 : de vrais barrés, cases 8 à 12 ; v1653 : Fa en forme de La de la fiche (Mi aigu étouffé)')
grille('Boucle phrygienne', [('voicing:"x-4-6-6-6-4"', 'voicing:"x-4-6-6-6-x"', 1)],
       'v1619 : un barré monte d\'une case et redescend ; v1653 : Réb en forme de La de la fiche (Mi aigu étouffé)')
grille('Cadence classique mineure', [('voicing:"8-x-9-8-8-x"', 'voicing:"8-10-9-8-8-8"', 2), ('voicing:"x-10-9-10-9-x"', 'voicing:"10-x-9-10-9-x"', 1)],
       'v1619 ; v1653 : mMaj7 et 7b9 des fiches (la 7b9 des fiches a la quinte en basse)')
grille('Mineur-majeur signature', [('voicing:"8-x-9-8-8-x"', 'voicing:"8-10-9-8-8-8"', 3)],
       'v1616 : le Mib, corde de Sol case 8 ; v1653 : mMaj7 en barré de la fiche, le Mib reste en case 8')
grille('Montée jazz', [('voicing:"x-3-x-4-4-3"', 'voicing:"8-10-9-8-8-8"', 1), ('voicing:"x-3-x-2-4-3"', 'voicing:"8-x-7-8-8-x"', 1)],
       'v1617 ; v1653 : le Dom6 des fiches est en case 8, le Dom(maj7) monte avec lui : le Si (corde de Ré case 9) descend sur le La (case 7)')
grille('Tension altérée', [('{deg:6,seventh:true,mode:"Altéré (VII)",voicing:"x-2-3-2-3-x"}', '{deg:6,seventh:true,mode:"Altéré (VII)",voicing:"7-x-7-7-6-x"}', 1),
       ('voicing:"x-3-x-2-4-3"', 'voicing:"8-x-7-8-8-x"', 4),
       ('{explicit:true,rootDeg:6,iv:[0,4,10,1],nom:"7b9",mode:"Altéré (VII)",voicing:"x-2-1-2-1-x"}', '{explicit:true,rootDeg:6,iv:[0,4,7,10,1],nom:"7b9",mode:"Altéré (VII)",borrowed:true,voicing:"8-x-7-8-7-x"}', 2),
       ('{explicit:true,rootDeg:6,iv:[0,4,10,3],nom:"7#9",mode:"Altéré (VII)",voicing:"x-2-1-2-3-x"}', '{explicit:true,rootDeg:6,iv:[0,4,7,10,3],nom:"7#9",mode:"Altéré (VII)",borrowed:true,voicing:"7-6-7-7-7-x"}', 1)],
       'v1653 : tout en case 7-8 avec les fiches (choix de Jérémy) ; le La reste tenu, corde de Ré case 7 ; les Si7 des fiches ont la quinte Fa#, hors gamme → « emprunté »')
grille('Modale montante', [('voicing:"x-3-x-4-5-3"', 'voicing:"x-3-5-4-5-x"', 1),
       ('{explicit:true,rootPc:2,iv:[0,4,7,10],mode:"Lydien (II7)",borrowed:true,voicing:"x-5-x-5-7-5"}', '{explicit:true,rootPc:2,iv:[0,4,7,10,2],nom:"9",mode:"Lydien (II7)",borrowed:true,voicing:"x-5-4-5-5-x"}', 1)],
       'v1618 : fondamentale sur la corde de La, la main monte de 2 cases à chaque accord ; v1653 : les fiches n\'ont pas de 7 sur la corde de La → Ré9')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
