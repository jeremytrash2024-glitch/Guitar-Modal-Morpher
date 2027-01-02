# python3 outils/patch2028.py [base v2027] — v2028 : Jérémy, sur « Le 13 qui soupire » : « Phrase et solo jouent trop fort. La basse ça va, applique aux deux autres. » Solo et sax −3 dB sur les trois lentes de la v2020 (elles avaient les mêmes niveaux) ; basse de Stern sur fu-backdoor-do et fu-neosoul-sib. Mêmes notes.
import sys; sys.path.insert(0,'outils')
from recette import *
B={"fu-backdoor-do":3.9,"fu-neosoul-sib":3.9}; PH={"fus-asato-soupir":5.5,"fu-backdoor-do":5.7,"fu-neosoul-sib":5.5}; AV={"fu-backdoor-do":6,"fu-neosoul-sib":5.5}
if len(sys.argv)>2: B=dict(zip(B,map(float,sys.argv[2].split(','))))
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for ID in PH:
    i=s.index('{id:"%s"'%ID); e=fin_grille(s,i); g=s[i:e]
    g=rep(g,'soloDb:11.5, phraseDb:%g,'%PH[ID],'soloDb:8.5, phraseDb:%g,'%(PH[ID]-3))
    if ID in B: g=rep(g,'basseSon:"fingerReel", basseHauteurReelle:true,','basseSon:"hofner",'); g=rep(g,'basseSortieDb:%g,'%AV[ID],'basseSortieDb:%g,'%B[ID])
    s=s[:i]+g+s[e:]
s=rep(s,'const REFAITES="fus-asato-soupir"','const REFAITES="fus-asato-soupir fu-backdoor-do fu-neosoul-sib"')
s=rep(s,'["fus-asato-soupir","v2027 : la basse de Stern, plus forte"],   // v2027\n',''.join('["%s","v2028 : la basse de Stern, Solo et sax plus doux"],   // v2028\n'%x for x in PH))
s=rep(s,'>v2027 · 02/01</div>','>v2028 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
