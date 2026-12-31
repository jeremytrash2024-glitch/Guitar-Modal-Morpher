# python3 outils/patch1981.py [base v1980] — v1981 : les deux derniers accords de la forme détestée x-N-(N−2)-(N−3)-(N−2)-x (Jérémy : « remplace aussi les autres »).
# Le quatuor sous la pluie : Fa# m x-9-7-6-7-x → 2-x-4-2-2-x (même main que son Sol m 3-x-5-3-3-x). La aug/Fa le suit (x-8-7-6-6-x → 1-x-3-2-2-x) pour garder le geste : les deux Fa# descendent d'une case, La et Do# ne bougent pas.
# Bach, Toccata : 2e Ré m x-5-3-2-3-x → x-x-0-2-3-1 (la corde de Ré à vide = la pédale). Mélodies, basses, rythmes et volumes inchangés.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def grille(ID,ch):
    global s
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]
    for a,b in ch: g=rep(g,a,b)
    s=s[:i]+g+s[k:]
grille('bea-quatuor-pluie',[('voicing:"x-9-7-6-7-x"','voicing:"2-x-4-2-2-x"'),('voicing:"x-8-7-6-6-x"','voicing:"1-x-3-2-2-x"'),
 ("le Fa# du bas et celui du haut glissent ensemble d'une case ; les deux doigts du milieu restent.","les deux Fa# (cordes de Mi grave et de Ré) descendent ensemble d'une case ; La et Do# ne bougent pas.")])
grille('cla-bach-toccata',[('voicing:"x-5-3-2-3-x"','voicing:"x-x-0-2-3-1"'),
 ('deux formes de Ré mineur fermées, en haut puis plus bas sur le manche, puis','Ré mineur en case 5, puis tout en bas du manche (la corde de Ré à vide, comme la pédale), puis')])
s=rep(s,'>v1980 · 31/12</div>','>v1981 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
