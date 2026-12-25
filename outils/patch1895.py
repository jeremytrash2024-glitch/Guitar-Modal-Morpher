# python3 outils/patch1895.py [base v1894] — v1895 : « Le Ré dans l'ombre » et « Le Ré au soleil » : synthé et Solo un poil plus forts, +2 dB chacun (demande de Jérémy). Rien d'autre ne bouge.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for id in ('rock-re-ombre','rock-re-soleil'):
    a=s.index('{id:"%s"'%id); z=fin_grille(s,a); g=s[a:z]
    s=s[:a]+rep(rep(g,'soloDb:-10,','soloDb:-8,'),'phraseDb:4,','phraseDb:6,')+s[z:]
s=rep(s,'>v1894 · 25/12</div>','>v1895 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
