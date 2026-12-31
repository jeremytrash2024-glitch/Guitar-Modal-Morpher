# python3 outils/patch1992.py [base v1991] — v1992 : le nom de « Malmsteen, Baroque and roll » était coupé par le ♡ dans la liste ; il devient « Baroque and roll — le diminué qui grimpe sur le Mi (Malmsteen) ».
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'name:"Malmsteen, Baroque and roll — le diminué qui grimpe sur le Mi"','name:"Baroque and roll — le diminué qui grimpe sur le Mi (Malmsteen)"')
s=rep(s,'>v1991 · 31/12</div>','>v1992 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
