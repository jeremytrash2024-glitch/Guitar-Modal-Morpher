# python3 outils/patch1964.py [base v1963] — v1964 : « La phrygien b4 — Do ou Do# ? » dans ❤️ Préférées (Jérémy : « Excellent. Maintenant tu peux la mettre dans mes préférées »).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const PREFEREES="cin-berceuse-chateau metal-main-lit-gamme ','const PREFEREES="cin-berceuse-chateau metal-echhmaj-phrygien-b4 metal-main-lit-gamme ')
s=rep(s,'>v1963 · 30/12</div>','>v1964 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
