# python3 outils/patch1787.py [niveaux] — « Le soupir vers le mineur » réécrite, folk égrenée : le Sol# descend sur Sol, et le Sol reste sur le Mi m7
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="-1.5,12.6,1.5,4.8,0.8"   # mesurés
niv=sys.argv[1].split(',') if len(sys.argv)>1 else NIV.split(',')
B=basse_lente
T1=['1 B4 .5|1.5 D5 .5|2 E5 1.5 v|3.5 G5 .5|4 F#5 .5|4.5 E5 .5|5 D5 2.5 v', '1 B4 .5|1.5 D5 .5|2 E5 .5|2.5 G5 1.5 v|4 F#5 .5|4.5 E5 .5|5 B4 2.5 v', '1 C5 .5|1.5 E5 .5|2 G5 1.5 v|3.5 F#5 .5|4 E5 .5|4.5 D5 .5|5 E5 2.5 v', '.5 F#5 .5|1 G#5 3 v', '0 G5 3.5 v']
T2=['0 G5 1.5 v|1.5 F#5 .5|2 E5 .5|2.5 D5 .5|3 B4 1|4 D5 .5|4.5 E5 .5|5 G5 2.5 v', '.5 E5 .5|1 G5 .5|1.5 F#5 .5|2 E5 1.5 v|3.5 D5 .5|4 B4 .5|4.5 D5 .5|5 G5 2.5 v', '.5 A5 .5|1 C6 1.5 v|2.5 B5 .5|3 A5 .5|3.5 G5 .5|4 E5 .5|4.5 G5 .5|5 D5 2.5 v', '.5 D#5 .5|1 F#5 .5|1.5 G#5 2.5 v', '0 G5 2 v|2.5 F#5 .5|3 D#5 .5']
acc=[("Em7","x-7-9-7-8-x","E:5",8,'',B(8,7)),("Cmaj9","x-3-2-4-3-x","C:3",8,'',B(8,-2,h=9)),("Am11","5-x-5-5-3-5","A:1",8,'',B(8,1)),("B13","7-x-7-8-9-x","B:4",4,'',B(4,-1)),("B7b13","7-x-7-8-8-x","B:harmonicMinor:4",4,'',B(4,4,q=10))]
g=grille("fus-asato-soupir-mineur",entete('lecons:{dominantes:2, harmonique:2, immobile:1}, root:"E", scale:"E:5", egreneNet:true, accordsSecs:true,',niv,'','guitar'),
 "Le soupir vers le mineur — dans la langue de Mateus Asato",76,"lentEgrene",
 "Le geste : Mi m7, Do maj9, La m11, Si 13 ; puis un doigt recule d'une case sur la corde de Si : Si 7b13. La mélodie soupire avec lui, Sol# puis Sol, et ce Sol devient la tierce du Mi m7. Pour improviser : Mi éolien ; Si mixolydien sur le Si 13, Si phrygien dominant sur le Si 7b13. Tiens le Sol à travers le changement.",
 acc,[list(zip("sgsgg",map(L,T1))),list(zip("gsgss",map(L,T2)))])
s=lire()
s=poser(s,"fus-asato-soupir-mineur",g,"réécrite, folk égrenée","le soupir vers le mineur réécrite — folk égrenée, le Sol# qui descend sur Sol et y reste (Fusion)",1787)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
