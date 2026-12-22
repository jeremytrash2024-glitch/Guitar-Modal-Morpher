# python3 outils/patch1781.py [niveaux] — « La dominante à tiroirs » réécrite : le doigt qui bouge (Mi, Ré#, Fa, puis Mi) est la note où la mélodie se pose
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="0,12.6,1.8,0.8,0.4"   # mesurés
niv=sys.argv[1].split(',') if len(sys.argv)>1 else NIV.split(',')
T1=[('s',L('.5 A4 .5|1 C#5 .5|1.5 G5 .5|2 E5 2 v|4.5 D5 .5|5 C#5 .5|5.5 E5 .5|6 G5 1.5')),('s',L('.5 C#5 .5|1 G5 .5|1.5 D#5 2 v|3.5 G5 .5')),('s',L('.5 C#5 .5|1 G5 .5|1.5 F5 2 v|3.5 D#5 .5')),
    ('g',L('0 E5 2.5 v|3 D5 .5|3.5 C5 .5|4 A4 .5|4.5 C5 .5|5 E5 .5|5.5 D5 2 v')),('g',L('.5 A5 .5|1 G5 .5|1.5 E5 .5|2 D5 1.5|3.5 C5 .5|4 D5 .5|4.5 E5 .5|5 A4 2.5 v'))]
T2=[('g',L('0 E5 .5|.5 G5 .5|1 A5 1|2 G5 .25|2.25 F#5 .25|2.5 E5 1.5 v|4.5 C#5 .5|5 E5 .5|5.5 G5 .5|6 A5 1.5')),('g',L('0 G5 .5|.5 F#5 .5|1 D#5 1.5 v|2.5 C#5 .5|3 D#5 .5|3.5 G5 .5')),('g',L('0 F5 1.5 v|1.5 G5 .5|2 A#5 .5|2.5 G5 .5|3 F5 .5|3.5 D#5 .5')),
    ('s',L('0 E5 1.5 v|1.5 F5 .5|2 E5 .5|2.5 D5 .5|3 A4 2 v|5.5 C5 .5|6 D5 .5|6.5 E5 1')),('s',L('.5 G5 .5|1 A5 1.5 v|2.5 G5 .5|3 E5 .5|3.5 D5 .5|4 C5 .5|4.5 D5 .5|5 E5 2.5 v'))]
# basse : pas de quinte sous le 7#11 et l'altéré (le Mi frotterait contre le Ré# ou le Fa du doigt qui bouge) : la b7
acc=[("A7","5-x-5-6-5-x","A:4",8,'',basse(8,-1)),("A7#11","5-x-5-6-4-x","A:melodicMinor:3",4,'',basse(4,-1,q=10,h=12)),("A7alt","5-x-5-6-6-x","A:melodicMinor:6",4,'',basse(4,4,q=10,h=12)),
     ("Dm9","x-8-7-5-5-x","D:1",8,'',basse(8,-1)),("Dm9","x-8-7-5-5-x","D:1",8,'',basse(8,-4))]
g=grille("fus-govan-dominante-tiroirs",entete('lecons:{dominantes:4, melodique:3}, root:"A", scale:"A:4",',niv),
 "La dominante à tiroirs — dans la langue de Guthrie Govan",92,"funkFusion",
 "Le geste : La 7, La 7#11, La 7 altéré : un seul doigt bouge sur la corde de Si, case 5, puis 4, puis 6 ; puis Ré m9. La mélodie se pose sur la note de ce doigt : Mi, Ré#, Fa, et le Mi revient sur le Ré m9. Pour improviser : La mixolydien, La lydien dominant, La altéré, puis Ré dorien.",
 acc,[T1,T2])
s=poser(lire(),"fus-govan-dominante-tiroirs",g,"réécrite ; mêmes doigtés, 2 + 1 + 1 + 4 mesures ; l'arrivée anticipée du Ré m9 retirée","la dominante à tiroirs réécrite — la mélodie suit le doigt qui bouge ; nylon net, basse, sax et Solo écrits (Fusion)",1781)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
