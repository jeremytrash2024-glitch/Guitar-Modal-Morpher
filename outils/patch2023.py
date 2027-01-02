# python3 outils/patch2023.py [base v2022] — v2023 : « Just The Two Of Us (néo-soul) », Jérémy : « Elle est très bien et elle va aller dans mes préférées mais avant monte un peu la basse que ça groove. » Basse +3 dB (volume seul : mêmes notes, même son), et dans ❤️ Préférées (28).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
i=s.index('{id:"fus-two-of-us"'); e=fin_grille(s,i); s=s[:i]+rep(s[i:e],'basseSortieDb:6,','basseSortieDb:9,')+s[e:]
s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau fus-two-of-us '); s=rep(s,'["fus-two-of-us","v2022 : Just The Two Of Us (néo-soul) — le même geste, deux cases plus bas (remise et réécrite)"]','["fus-two-of-us","v2023 : Just The Two Of Us (néo-soul), basse plus forte"]')
s=rep(s,'>v2022 · 02/01</div>','>v2023 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
