# python3 outils/patch2015.py [base v2014] — v2015 : « Une seule fois, le Ré# » validée (Jérémy : « Super, elle est validée »), sortie de la liste « À écouter ».
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const REFAITES="fus-mi-mixob6-harmonique ','const REFAITES="'); s=rep(s,'>v2014 · 01/01</div>','>v2015 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
