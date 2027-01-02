# python3 outils/patch2024.py [base v2023] — v2024 : titre de « Just The Two Of Us (néo-soul) » coupé par le ♡ (17 px de trop à 360 px de large) → « Two of Us, néo-soul », le nom entier passe dans le sous-titre (la recherche le trouve toujours).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'name:"Just The Two Of Us (néo-soul) — le même geste','name:"Two of Us, néo-soul — Just the Two of Us, le même geste'); s=rep(s,'v2023 : Just The Two Of Us (néo-soul), basse plus forte','v2024 : Two of Us, néo-soul, basse plus forte')
s=rep(s,'>v2023 · 02/01</div>','>v2024 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
