# python3 outils/patch1928.py [base v1927] — v1928 : « La mixolydien b6 — deux formes qui glissent » dans ❤️ Préférées, juste après la berceuse. Jérémy : « elle passe directement dans mes préférées ».
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1927 · 28/12</div>','>v1928 · 28/12</div>')
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau prog-echmel-mixo-b6 ')
open('essai/complet.html','w',encoding='utf-8').write(s)
