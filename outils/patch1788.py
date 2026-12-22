# python3 outils/patch1788.py <base v1784.html> [niveaux] — base = git show d6d741326:essai/complet.html
# Les trois lentes en folk égrenée (v1785-1787) retirées (Jérémy : « ni le son ni ce qui est joué en arpèges ») ; « Néo-soul chromatique en Fa » en nylon,
# accords posés puis relances courtes (ses choix) ; les deux autres reviennent comme avant v1785 en attendant son avis.
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="-1,12.6,3,2.5,0.8"   # mesurés
niv=sys.argv[2].split(',') if len(sys.argv)>2 else NIV.split(',')
B=basse_lente
src=open('outils/patch1786.py',encoding='utf-8').read(); ns={}
for l in src.split('\n'):
    if l.startswith(('T1=','T2=')): exec(l,ns)     # mêmes mélodies que la v1786
acc=[("Fmaj9","x-8-7-9-8-x","F:0",8,'',B(8,-1,h=9)),("Fm9","x-8-6-8-8-x","F:1",8,'',B(8,-2)),("Em9","x-7-5-7-7-x","E:1",8,'',B(8,-2)),("Ebmaj9","x-6-5-7-6-x","D#:3",8,'',B(8,1,h=9))]
COUPS='coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, '
g=grille("fus-neosoul-chroma",entete('lecons:{basses:2, diminue:3}, root:"F", scale:"F:0",',niv,COUPS),"Néo-soul chromatique en Fa",80,"lentPose",
 "Le geste : Fa maj9, Fa m9, Mi m9, Mib maj9, la même main entre les cases 5 et 9 ; la basse tient le Fa, puis descend par demi-tons. La mélodie se pose sur la note qui s'assombrit : Mi, puis Mib. Pour improviser : Fa ionien, Fa dorien, Mi dorien, Mib lydien.",
 acc,[list(zip("sgsg",map(L,ns['T1']))),list(zip("gsgs",map(L,ns['T2'])))])
s=moteur_pose(lire(sys.argv[1]))
s=poser(s,"fus-neosoul-chroma",g,"réécrite : nylon, accords posés et relances","néo-soul chromatique en Fa — nylon, accords posés et relances ; basse, sax et Solo écrits (Fusion)",1788)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
