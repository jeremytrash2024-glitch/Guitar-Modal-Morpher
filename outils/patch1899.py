# python3 outils/patch1899.py [base v1898] — v1899 : « Le Sib chante en haut », Solo +2 dB (Jérémy : « le monter mais juste un peu »). Rien d'autre.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
a=s.index('{id:"prog-sib-en-haut"'); z=fin_grille(s,a)
s=s[:a]+rep(s[a:z],'soloDb:-8.5,','soloDb:-6.5,')+s[z:]
s=rep(s,'>v1898 · 26/12</div>','>v1899 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
