# python3 outils/patch1785.py [niveaux] — « Un demi-ton à la fois — et ça revient » réécrite, folk égrenée : la même phrase, une note change avec le doigt
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="-1,12.6,0.8,3,0.5"   # mesurés
niv=sys.argv[1].split(',') if len(sys.argv)>1 else NIV.split(',')
B=basse_lente
T1=['1 G4 .5|1.5 C5 .5|2 D5 .5|2.5 E5 1|3.5 D5 .5|4 B4 3 v', '1 G4 .5|1.5 C5 .5|2 D5 .5|2.5 E5 1|3.5 D5 .5|4 A#4 3 v', '1 G4 .5|1.5 C5 .5|2 D5 .5|2.5 D#5 1|3.5 D5 .5|4 A#4 .5|4.5 C5 .5|5 D#5 2.5 v', '1 F#4 .5|1.5 C5 .5|2 C#5 .5|2.5 D#5 1|3.5 C5 .5|4 A#4 .5|4.5 C5 .5|5 F#5 2.5 v', '1 F#4 .5|1.5 B4 .5|2 C#5 .5|2.5 D#5 1|3.5 C#5 .5|4 A#4 3 v', '1 F#4 .5|1.5 B4 .5|2 C#5 .5|2.5 D#5 1|3.5 C#5 .5|4 A4 3 v', '1 F#4 .5|1.5 B4 .5|2 C#5 .5|2.5 D5 1|3.5 C#5 .5|4 A4 .5|4.5 B4 .5|5 D5 2.5 v', '1 F4 .5|1.5 B4 .5|2 C5 .5|2.5 D5 1|3.5 B4 .5|4 A4 .5|4.5 B4 .5|5 F5 2.5 v']
T2=['.5 E5 .5|1 G5 .5|1.5 A5 .5|2 B5 2 v|4.5 A5 .5|5 G5 .5|5.5 E5 .5|6 D5 1.5', '.5 E5 .5|1 G5 .5|1.5 A5 .5|2 A#5 2 v|4.5 A5 .5|5 G5 .5|5.5 E5 .5|6 D5 1.5', '.5 D#5 .5|1 G5 .5|1.5 A5 .5|2 A#5 1|3 G5 .5|3.5 F5 .5|4 D#5 3 v', '.5 D#5 .5|1 F#5 .5|1.5 G#5 .5|2 A#5 1|3 G#5 .5|3.5 F#5 .5|4 D#5 1|5 F#5 2.5 v', '.5 D#5 .5|1 F#5 .5|1.5 G#5 .5|2 A#5 2 v|4.5 G#5 .5|5 F#5 .5|5.5 D#5 .5|6 C#5 1.5', '.5 D#5 .5|1 F#5 .5|1.5 G#5 .5|2 A5 2 v|4.5 G#5 .5|5 F#5 .5|5.5 D#5 .5|6 C#5 1.5', '.5 D5 .5|1 F#5 .5|1.5 G#5 .5|2 A5 1|3 F#5 .5|3.5 E5 .5|4 D5 3 v', '.5 D5 .5|1 F5 .5|1.5 G5 .5|2 A5 1|3 G5 .5|3.5 F5 .5|4 D5 1|5 F5 2.5 v']
acc=[("Cmaj7","x-3-5-4-5-x","C:0",8,'',B(8,-1,h=9)),("C7","x-3-5-3-5-x","C:4",8,'',B(8,-1)),("Cm7","x-3-5-3-4-x","C:1",8,'',B(8,-1)),("Cm7b5","x-3-4-3-4-x","C:6",8,'',B(8,-2,q=6)),
     ("Bmaj7","x-2-4-3-4-x","B:0",8,'',B(8,-1,h=9)),("B7","x-2-4-2-4-x","B:4",8,'',B(8,-1)),("Bm7","x-2-4-2-3-x","B:1",8,'',B(8,-1)),("Bm7b5","x-2-3-2-3-x","B:6",8,'',B(8,2,q=6))]
g=grille("fus-demiton-boucle",entete('lecons:{immobile:4, voicings:2, couleurs:3}, root:"C", scale:"C:0", egreneNet:true, accordsSecs:true,',niv,'','guitar'),
 "Un demi-ton à la fois — et ça revient",80,"lentEgrene",
 "Le geste : une seule forme sur les cordes La, Ré, Sol, Si ; à chaque accord, un seul doigt recule d'une case. Do maj7, Do 7, Do m7, Do m7b5, puis la basse descend et tout recommence en Si. La mélodie se pose sur la note que le doigt vient de changer. Pour improviser : ionien, mixolydien, dorien, locrien, sur Do puis sur Si.",
 acc,[list(zip("sgsgsgsg",map(L,T1))),list(zip("gsgsgsgs",map(L,T2)))])
s=moteur_egrene(lire())
s=poser(s,"fus-demiton-boucle",g,"réécrite, folk égrenée","un demi-ton à la fois réécrite — folk égrenée, la mélodie suit le doigt qui recule (Fusion)",1785)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
