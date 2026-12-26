# python3 outils/patch1909.py [base v1908] — v1909 : « La mixolydien b2 » (rock-echhmaj-mixo-b2), La 7 x-0-x-0-2-x → x-0-2-0-2-x (Jérémy : « j'ai fait une faute de frappe […] c'est quand même mieux »). Rien d'autre.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
a=s.index('{id:"rock-echhmaj-mixo-b2"'); z=fin_grille(s,a); g=s[a:z]
g=rep(g,'{name:"A7",beats:8,voicing:"x-0-x-0-2-x"','{name:"A7",beats:8,voicing:"x-0-2-0-2-x"')
s=s[:a]+g+s[z:]
s=rep(s,'>v1908 · 26/12</div>','>v1909 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
