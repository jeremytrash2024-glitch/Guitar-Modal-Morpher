# python3 outils/patch1982.py [base v1981] — v1982 : « Le quatuor sous la pluie », La aug/Fa revient à x-8-7-6-6-x (Jérémy : « je préfère largement celui d'avant »). Fa# m reste 2-x-4-2-2-x.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
i=s.index('{id:"bea-quatuor-pluie"'); k=fin_grille(s,i); g=s[i:k]
g=rep(g,'voicing:"1-x-3-2-2-x"','voicing:"x-8-7-6-6-x"')
g=rep(g,"de Fa# m à La aug/Fa, les deux Fa# (cordes de Mi grave et de Ré) descendent ensemble d'une case ; La et Do# ne bougent pas.","de Fa# m à La aug/Fa, la main monte de la case 2 à la case 6 ; La et Do# gardent la même hauteur, le Fa# descend sur le Fa.")
s=s[:i]+g+s[k:]; s=rep(s,'>v1981 · 31/12</div>','>v1982 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
