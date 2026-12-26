# python3 outils/patch1900.py [base v1899] — v1900 : les notes de Solo au-dessus du Do6 gardent la guitare enregistrée, 1er lot de quatre (oui de Jérémy, par petits lots) : Un seul doigt bouge, Grieg, Malmsteen (sensible), Haendel.
# soloAigu vaut maintenant pour les trois guitares (saturée, claire, folk) : chez Malmsteen et Haendel, le Solo joue en folk (la rythmique y est en folk et la grille n'a pas de soloGuitare), pas en saturée.
import sys; sys.path.insert(0,'outils')
from recette import *
LOT=['rock-un-doigt-re','metal-grieg-roi','metal-malmsteen-sensible','metal-haendel-ballade']
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'((id==="saturee" && m>best &&','((["saturee","claire","acier"].includes(id) && m>best &&')
for id in LOT:
    a=s.index('{id:"%s"'%id); z=fin_grille(s,a); s=s[:a]+rep(s[a:z],'soloSon:"saturee",','soloSon:"saturee", soloAigu:true,')+s[z:]
s=rep(s,'>v1899 · 26/12</div>','>v1900 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
