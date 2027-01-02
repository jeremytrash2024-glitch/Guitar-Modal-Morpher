# python3 outils/patch2029.py [base v2028] — v2029 : Jérémy : « Dans les 3 phrase et solo sont trop forts (encore ). » Solo et sax encore −3,5 dB sur les trois lentes (−6,5 en tout). Repère : fus-neosoul-dm et fus-neosoul-chroma, validées, Solo et sax 5 dB sous la rythmique ; ici 6 à 7.
import sys; sys.path.insert(0,'outils')
from recette import *
PH={"fus-asato-soupir":2.5,"fu-backdoor-do":2.7,"fu-neosoul-sib":2.5}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for ID,v in PH.items():
    i=s.index('{id:"%s"'%ID); e=fin_grille(s,i); s=s[:i]+rep(s[i:e],'soloDb:8.5, phraseDb:%g,'%v,'soloDb:5, phraseDb:%g,'%round(v-3.5,1))+s[e:]
    s=rep(s,'["%s","v2028 : la basse de Stern, Solo et sax plus doux"]'%ID,'["%s","v2029 : Solo et sax encore plus doux, basse de Stern"]'%ID)
s=rep(s,'>v2028 · 02/01</div>','>v2029 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
