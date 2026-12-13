#!/usr/bin/env python3
"""v1661 — « Échelle des modes 4/7 · La dorien » (Funk) : Mi m7 en 0-2-2-0-3-0 au lieu de x-7-9-7-8-x (demande de Jérémy,
pour que la Méthode et l'app montrent le même doigté). La main descend avec la basse de la case 5 jusqu'au sillet.
Un seul accord change ; la description suit."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1660 · 13/12</div>', '>v1661 · 13/12</div>')
i = s.find('id:"fk-echelle-dorien"'); j = s.find('{name:"Em7",beats:8,voicing:"x-7-9-7-8-x",scale:"A:1"}]}', i)
if i < 0 or j < 0 or j - i > 3000: sys.exit('ERREUR : grille introuvable')
g = s[i:j + 60]
g2 = g.replace('{name:"Em7",beats:8,voicing:"x-7-9-7-8-x",scale:"A:1"}', '{name:"Em7",beats:8,voicing:"0-2-2-0-3-0",scale:"A:1"}   /* v1661 */', 1)
A = ('Le geste : quatre formes fermées, basse sur la grosse corde puis sur la corde de La, et la main descend le manche avec la basse : '
     'Am7 (5-x-5-5-5-x), Gmaj7 (3-x-4-4-3-x), F#m7b5 (2-x-2-2-1-x), Em7 (x-7-9-7-8-x). L\'Em7 est la forme compacte de quatre cordes, '
     'sans corde étouffée au milieu, pour que le scratch du funk reste propre.')
B = ('Le geste : la main descend le manche avec la basse, de la case 5 jusqu\'au sillet : trois formes fermées, basse sur la grosse corde, '
     'puis Mi m7 ouvert : Am7 (5-x-5-5-5-x), Gmaj7 (3-x-4-4-3-x), F#m7b5 (2-x-2-2-1-x), Em7 (0-2-2-0-3-0).')
if g2.count(A) != 1: sys.exit('ERREUR : description')
g2 = g2.replace(A, B)
s = s[:i] + g2 + s[j + 60:]
open(F, 'w', encoding='utf-8').write(s)
print('v1661 appliquée')
