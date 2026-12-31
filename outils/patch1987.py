# python3 outils/patch1987.py [base v1986] — v1987 : « Polymétrie en Mi — la roue à trois dents » et « L'horloge et le cœur » dans ❤️ Préférées, 22 grilles (Jérémy : « En fait mets les deux dans les préférées. J'hésite depuis le début »).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau metal-djent-poly metal-horloge-coeur ')
s=rep(s,'>v1986 · 31/12</div>','>v1987 · 31/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
