# python3 outils/patch1970.py [base v1969] — v1970 : « La croche volée » dans ❤️ Préférées (Jérémy, 31/12 : « Maintenant tu peux la mettre dans les préférées »).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau metal-croche-volee ')
s=rep(s,'>v1969 · 31/12</div>','>v1970 · 31/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
