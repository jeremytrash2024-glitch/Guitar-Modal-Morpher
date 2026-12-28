# python3 outils/patch1935.py [base v1934] — v1935 : La dim7 en x-0-4-5-4-x dans toutes les grilles (Jérémy : « Oui, mon doigté partout »). Mêmes notes, même basse, trois doigts au lieu de quatre.
import sys,re; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s,n=re.subn(r'(\{name:"Adim7",beats:[\d.]+,voicing:")5-x-4-5-4-x"',r'\1x-0-4-5-4-x"',s); assert n==6,n
s=rep(s,"Le geste : un seul doigt à la fois. La m6 → La dim7, celui de la corde de Si recule d'une case ;","Le geste : un petit pas à chaque fois. La m6 → La dim7, le doigt de la corde de Si recule d'une case et la basse se joue à vide ;")
s=rep(s,"Le geste : la forme du diminué monte de trois cases en trois cases, 5, 8, 11.","Le geste : le premier diminué a sa basse à vide, puis la même forme de trois doigts monte de trois cases en trois cases.")
s=rep(s,'>v1934 · 28/12</div>','>v1935 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',n)
