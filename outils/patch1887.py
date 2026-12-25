# python3 outils/patch1887.py [base v1886] — v1887 : « La majeure harmonique », retours de Jérémy : nylon (accords posés et relances courtes) à la place de la folk égrenée ; basse plus forte et qui guide
# (harmoniques mêlées pour le haut-parleur, ligne qui mène à l'accord suivant dès le 1er tour). Batterie atmosphérique gardée : nouveau groove atmosPose.
import sys,json,re; sys.path.insert(0,'outils')
from recette import *
NIV=dict(rythmeDb=2.4,basseSortieDb=5.5,basseHarmoniques=-12)   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
B=[([[0,0,1.5],[1.5,7,.5],[2.5,0,1],[3.5,4,.5],[4,12,1.5],[5.5,11,.5],[6,7,1],[7,4,.5],[7.5,0,.5]],
    [[0,0,1],[1,12,.5],[1.5,7,.5],[2.5,0,.5],[3,4,.5],[3.5,7,.5],[4,12,1],[5,11,.5],[5.5,7,.5],[6,4,.5],[6.5,2,.5],[7,0,1]]),
   ([[0,0,1.5],[1.5,3,.5],[2.5,8,1],[3.5,3,.5],[4,0,1.5],[5.5,3,.5],[6,8,.5],[6.5,3,.5],[7,0,1]],
    [[0,0,1],[1,3,.5],[1.5,8,.5],[2.5,12,1],[3.5,8,.5],[4,0,1],[5,3,.5],[5.5,6,.5],[6,8,.5],[6.5,3,.5],[7,0,.5],[7.5,-4,.5]]),
   ([[0,0,1.5],[1.5,4,.5],[2.5,8,1],[3.5,4,.5],[4,12,1],[5,8,.5],[5.5,4,.5],[6,8,1],[7,0,1]],
    [[0,0,1],[1,8,.5],[1.5,4,.5],[2.5,0,.5],[3,4,.5],[3.5,8,.5],[4,12,1],[5.5,8,.5],[6,4,1],[7,0,1]]),
   ([[0,0,1.5],[1.5,7,.5],[2.5,10,1],[3.5,7,.5],[4,12,1],[5,10,.5],[5.5,7,.5],[6,0,1],[7,4,1]],
    [[0,0,1],[1.5,7,.5],[2,10,.5],[2.5,12,1],[3.5,10,.5],[4,7,1],[5,4,.5],[5.5,0,.5],[6,0,.5],[6.5,1,.5],[7,4,1]])]
a=s.index('{id:"cin-la-majeur-harmonique"'); z=fin_grille(s,a); g=s[a:z]
L1=re.findall(r'basseLigne:\[\[.*?\]\]',g); L2=re.findall(r'basseLigne2:\[\[.*?\]\]',g); assert len(L1)==len(L2)==4
for i,(b1,b2) in enumerate(B): g=rep(g,L1[i]+','+L2[i],'basseLigne:'+j(b1)+',basseLigne2:'+j(b2))
g=rep(g,'groove:"atmos"','groove:"atmosPose"'); g=rep(g,'voix:"guitar"','voix:"nylon"')
g=rep(g,'{id:"cin-la-majeur-harmonique", ','{id:"cin-la-majeur-harmonique", coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, basseHarmoniques:%s, '%NIV['basseHarmoniques'])
g=rep(g,'rythmeDb:5.5','rythmeDb:%s'%NIV['rythmeDb']); g=rep(g,'basseSortieDb:7.8','basseSortieDb:%s'%NIV['basseSortieDb'])
g=rep(g,'/* v1886 :','/* v1887 : nylon, accords posés ; basse qui guide, avec harmoniques. v1886 :')
s=s[:a]+g+s[z:]
s=rep(s,'atmos: {label:"Atmosphérique", kit:"jazz",','''atmosPose:{label:"Atmosphérique, accords posés", kit:"jazz",   // v1887 : la batterie d'atmos, la guitare du groove lentPose
drum:{kick:[[0,.55],[2.5,.45]],hihat:[[0,.24],[1,.35],[1.5,.2],[3,.35]]},
guitar:{mode:"strum",hits:[[0,2.35],[2.75,.2],[3.5,.2,"u"]]}},
atmos: {label:"Atmosphérique", kit:"jazz",''')
s=rep(s,'cinemaOst atmos atmos3 prog7','cinemaOst atmos atmosPose atmos3 prog7'); s=rep(s,'\natmos:"synthpad",','\natmos:"synthpad", atmosPose:"guitar",')
s=rep(s,'["atmos","Atmosphérique",""],','["atmos","Atmosphérique",""],["atmosPose","Atmosphérique posé","accords et relances"],')
s=re.sub(r'\["cin-la-majeur-harmonique","v1886 :','["cin-la-majeur-harmonique","v1887 :',s,count=1)
s=rep(s,'>v1886 · 25/12</div>','>v1887 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
