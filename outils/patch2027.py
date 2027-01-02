# python3 outils/patch2027.py [base v2026] [dB] — v2027 : « Le 13 qui soupire » (fus-asato-soupir), la basse de Stern au niveau de « Two of Us, néo-soul » (Jérémy : « Le 13 qui soupire pour voir »). Mêmes notes.
import sys; sys.path.insert(0,'outils')
from recette import *
DB=float(sys.argv[2]) if len(sys.argv)>2 else 3.9
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
i=s.index('{id:"fus-asato-soupir"'); e=fin_grille(s,i); g=s[i:e]
g=rep(g,'basseSon:"fingerReel", basseHauteurReelle:true,','basseSon:"hofner",'); g=rep(g,'basseSortieDb:6.3,','basseSortieDb:%g,'%DB); assert 'basseDbSynth:12.6' in g
s=s[:i]+g+s[e:]; s=rep(s,'const REFAITES=""','const REFAITES="fus-asato-soupir"')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-asato-soupir","v2027 : la basse de Stern, plus forte"],   // v2027\n')
s=rep(s,'>v2026 · 02/01</div>','>v2027 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
