# python3 outils/patch1960.py [base v1959] — v1960 : « La main lit la gamme » dans ❤️ Préférées (Jérémy : « Tu avais raison pour la A : direction les préférées »).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau metal-main-lit-gamme ')
s=rep(s,'>v1959 · 30/12</div>','>v1960 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
