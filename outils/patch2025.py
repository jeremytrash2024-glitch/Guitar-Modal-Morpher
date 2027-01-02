# python3 outils/patch2025.py [base v2024] — v2025 : « Two of Us, néo-soul » (fus-two-of-us), Jérémy : « Mets la basse encore un peu plus forte. J'essaierai bien la basse "Stern" pour voir. » Höfner poussée de « La tierce absente », mêmes notes ; niveau au-dessus de la v2024 (−17,9 en 300-3000 Hz).
import sys; sys.path.insert(0,'outils')
from recette import *
DB=float(sys.argv[2]) if len(sys.argv)>2 else 6
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
i=s.index('{id:"fus-two-of-us"'); e=fin_grille(s,i); g=s[i:e]
g=rep(g,'basseSon:"fingerReel", basseHauteurReelle:true,','basseSon:"hofner",'); g=rep(g,'basseSortieDb:9,','basseSortieDb:%g,'%DB); assert 'basseDbSynth:12.6' in g
s=s[:i]+g+s[e:]; s=rep(s,'v2024 : Two of Us, néo-soul, basse plus forte','v2025 : Two of Us, néo-soul, la basse de Stern, plus forte')
s=rep(s,'>v2024 · 02/01</div>','>v2025 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
