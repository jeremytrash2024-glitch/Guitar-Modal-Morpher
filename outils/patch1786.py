# python3 outils/patch1786.py [niveaux] — « Néo-soul chromatique en Fa » réécrite, folk égrenée
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="-3,12.6,3,3,0.8"   # mesurés
niv=sys.argv[1].split(',') if len(sys.argv)>1 else NIV.split(',')
B=basse_lente
T1=['1 C5 .5|1.5 D5 .5|2 E5 1.5 v|3.5 G5 .5|4 A5 .5|4.5 G5 .5|5 E5 2.5 v', '1 C5 .5|1.5 D5 .5|2 D#5 1.5 v|3.5 G5 .5|4 G#5 .5|4.5 G5 .5|5 D#5 2.5 v', '1 B4 .5|1.5 D5 .5|2 E5 .5|2.5 F#5 1.5 v|4 E5 .5|4.5 D5 .5|5 B4 2.5 v', '1 A#4 .5|1.5 D5 .5|2 F5 1.5 v|3.5 A5 .5|4 G5 .5|4.5 F5 .5|5 D5 2.5 v']
T2=['.5 A5 .5|1 C6 1.5 v|2.5 A5 .5|3 G5 .5|3.5 E5 .5|4 D5 .5|4.5 E5 .5|5 G5 2.5 v', '.5 F5 .5|1 G5 .5|1.5 A#5 1.5 v|3 G5 .5|3.5 F5 .5|4 D#5 .5|4.5 F5 .5|5 C5 2.5 v', '.5 B5 .5|1 D6 1.5 v|2.5 B5 .5|3 A5 .5|3.5 F#5 .5|4 E5 .5|4.5 F#5 .5|5 B5 2.5 v', '.5 A5 .5|1 G5 .5|1.5 F5 1.5 v|3 D5 .5|3.5 F5 .5|4 G5 .5|4.5 A5 .5|5 D5 2.5 v']
acc=[("Fmaj9","x-8-7-9-8-x","F:0",8,'',B(8,-1,h=9)),("Fm9","x-8-6-8-8-x","F:1",8,'',B(8,-2)),("Em9","x-7-5-7-7-x","E:1",8,'',B(8,-2)),("Ebmaj9","x-6-5-7-6-x","D#:3",8,'',B(8,1,h=9))]
g=grille("fus-neosoul-chroma",entete('lecons:{basses:2, diminue:3}, root:"F", scale:"F:0", egreneNet:true, accordsSecs:true,',niv,'','guitar'),
 "Néo-soul chromatique en Fa",80,"lentEgrene",
 "Le geste : Fa maj9, Fa m9, Mi m9, Mib maj9, la même main entre les cases 5 et 9 ; la basse tient le Fa, puis descend par demi-tons. La mélodie se pose sur la note qui s'assombrit : Mi, puis Mib. Pour improviser : Fa ionien, Fa dorien, Mi dorien, Mib lydien.",
 acc,[list(zip("sgsg",map(L,T1))),list(zip("gsgs",map(L,T2)))])
s=lire()
s=poser(s,"fus-neosoul-chroma",g,"réécrite, folk égrenée","néo-soul chromatique en Fa réécrite — folk égrenée, basse, sax et Solo écrits (Fusion)",1786)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
