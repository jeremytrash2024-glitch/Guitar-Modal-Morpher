# python3 outils/patch1975.py [base v1974] — v1975 : « Descente phrygienne » et « Ceux qui se croisent » dans ❤️ Préférées (Jérémy, 31/12 : « Les deux dans mes préférées »).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau metal-heavy-phrygien metal-ceux-qui-se-croisent ')
s=rep(s,'>v1974 · 31/12</div>','>v1975 · 31/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
