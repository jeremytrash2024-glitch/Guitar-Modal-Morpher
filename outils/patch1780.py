# python3 outils/patch1780.py [niveaux r,b,sortie,solo,sax] — « Sortir vers le bas » réécrite (Jérémy : 7 grilles choisies, une par une)
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="0,12.6,2.2,2,1.2"   # mesurés
niv=sys.argv[1].split(',') if len(sys.argv)>1 else NIV.split(',')
A=("A7","5-x-5-6-5-x"); D=("Dm9","x-5-3-5-5-x")
P=L('.5 A4 .5|1 C#5 .5|1.5 E5 .5|2 G5 1.5|3.5 F#5 .5|4 E5 2 v'); Pr=L('0 E5 1|1 F#5 .5|1.5 G5 .5|2 A5 1.5 v|3.5 E5 .5|4 C#5 2.5 v')
Q=L('.5 F5 .5|1 E5 .5|1.5 D5 .5|2 A5 1.5|3.5 G5 .5|4 E5 2 v'); Qr=L('0 E5 1.5 v|1.5 D5 .5|2 C5 .5|2.5 A4 .5|3 C5 .5|3.5 D5 .5|4 A4 2.5 v')
X=L('.5 C5 .5|1 D#5 .5|1.5 F#5 1|2.5 F5 .5|3 D#5 1|4 C5 .5|4.5 A#4 .5|5 G#4 1'); Z=L('0 A4 1|1 C5 .5|1.5 E5 1.5 v|3 D5 .5|3.5 E5 .5|4 G5 1|5 E5 2 v')
P2=L('0 A4 .5|.5 B4 .5|1 C#5 .5|1.5 E5 .5|2 D5 .25|2.25 E5 .25|2.5 G5 1.5 v|4 E5 .5|4.5 C#5 .5|5 B4 1.5'); P2r=L('0 B4 .5|.5 C#5 .5|1 E5 .5|1.5 G5 .5|2 A5 2 v|4 G5 .5|4.5 F#5 .5|5 E5 2 v')
Q2=L('.5 A4 .5|1 D5 .5|1.5 F5 .5|2 E5 1.5 v|3.5 D5 .5|4 C5 2 v'); Q2r=L('0 C5 .5|.5 D5 .5|1 E5 1.5 v|2.5 G5 .5|3 A5 1|4 G5 .5|4.5 E5 .5|5 D5 2 v')
X2=L('.5 F#5 .5|1 F5 .5|1.5 D#5 1|2.5 F5 .5|3 F#5 .5|3.5 G#5 .5|4 F#5 1|5 D#5 1'); Z2=L('0 E5 1.5 v|1.5 D5 .5|2 C5 .5|2.5 D5 .5|3 G5 1|4 E5 2.5 v')
T1=[P,bouge(P,-1,1.5),Pr,Q,bouge(Q,-1,1.5),Qr,X,Z]; T2=[P2,bouge(P2,-1,1),P2r,Q2,bouge(Q2,-1,1.5),Q2r,X2,Z2]
q1="sssgggsg"; q2="gggsssgs"
CH=[(A,"A:4",0,-1),(A,"G#:4",1,-1),(A,"A:4",0,4),(D,"D:1",0,-1),(D,"C#:1",1,-1),(D,"D:1",0,-4),(A,"G#:4",1,4),(D,"D:1",0,-4)]
acc=[(n,v,sc,8,'slip:-1,' if sl else '',basse(8,app)) for (n,v),sc,sl,app in CH]
g=grille("fus-side-slip-la-bas",entete('root:"A", scale:"A:4", lecons:{immobile:2, dominantes:4, frottements:4},',niv),
 "Sortir vers le bas — side-slipping descendant en La",96,"funkFusion",
 "Le geste : La 7, puis Ré m9 ; la main et la basse ne sortent jamais. C'est la mélodie qui sort : une phrase, la même une case plus bas, puis elle remonte se poser. Pour improviser : fais pareil avec ta phrase, La mixolydien puis Lab mixolydien, Ré dorien puis Réb dorien, et reviens d'une case sur une note de l'accord.",
 acc,[list(zip(q1,T1)),list(zip(q2,T2))])
s=poser(lire(),"fus-side-slip-la-bas",g,"réécrite, jumelle de fus-side-slip-la (v1776), la phrase sort une case plus bas","sortir vers le bas réécrite — nylon qui coupe net, basse, sax et Solo écrits (Fusion)",1780)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
