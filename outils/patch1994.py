# python3 outils/patch1994.py [base v1993] — v1994 : « Ballade à l'orgue » dans ❤️ Préférées, 24 grilles (Jérémy : « Oui »).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau metal-malmsteen-bach ')
s=rep(s,'>v1993 · 31/12</div>','>v1994 · 31/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
