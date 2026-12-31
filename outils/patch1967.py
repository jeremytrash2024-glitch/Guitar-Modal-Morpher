# python3 outils/patch1967.py [base v1966] — v1967 : « La basse mène la danse » dans ❤️ Préférées (demande de Jérémy, 31/12).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau fus-basse-mene ')
s=rep(s,'>v1966 · 30/12</div>','>v1967 · 31/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
