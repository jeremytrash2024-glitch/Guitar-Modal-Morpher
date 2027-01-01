# python3 outils/patch1998.py [base v1997] — v1998 : « Megadeth en duel » dans ❤️ Préférées, 25 grilles (Jérémy : « Mets la dans les préférées et suivante »).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau metal-megadeth-mi ')
s=rep(s,'>v1997 · 31/12</div>','>v1998 · 01/01</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
