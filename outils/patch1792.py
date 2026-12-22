# python3 outils/patch1792.py [base] — 2e série (8 grilles choisies par Jérémy le 22/12), 1er lot : « La tierce absente, puis doublée » (v1792), « Trois mixolydiens » (v1793)
import sys; sys.path.insert(0,'outils')
from recette import *
NIV={"stern":"-2.5,12.6,5,0,1.2","mixo":"-5,12.6,9,1.8,-0.4"}   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
B=basse_mes
T1=['.5 A4 .5|1 B4 .5|1.5 D5 .5|2 E5 2 v|4.5 D5 .5|5 B4 .5|5.5 A4 .5','0 G#4 .5|.5 G4 .5|1 D5 1','.5 E5 .5|1 F#5 .5|1.5 A5 .5|2 B5 1.5 v|3.5 A5 .5|4 F#5 .5|4.5 E5 .5|5 D5 .5|5.5 E5 .5','0 G5 2 v|2.5 G#5 .5|3 G5 .5|3.5 E5 .5|4 D5 1.5|6 C5 .5|6.5 D5 .5|7 G5 2 v']
T2=['0 B4 .5|.5 D5 .5|1 E5 1|2 A5 .5|2.5 B5 .5|3 A5 .5|3.5 F#5 .5|4 E5 1.5 v','0 G#5 .5|.5 G5 .5|1 E5 .5|1.5 D5 .5','.5 D5 .5|1 E5 .5|1.5 F#5 .5|2 A5 1.5 v|3.5 F#5 .5|4 E5 .5|4.5 D5 .5|5 B4 1','0 G5 1.5 v|1.5 G#5 .5|2 G5 .5|2.5 D5 .5|3 C5 .5|3.5 A#4 .5|4 D5 2 v|6.5 E5 .5|7 G#5 .5|7.5 G5 2 v']
S=("E7sus4","x-7-7-7-5-x","E:4"); N9=("E7#9","x-7-6-7-8-x","E:melodicMinor:6")
g=grille("fus-stern-sans-tierce-mi",entete('lecons:{dominantes:2, couleurs:3, immobile:2}, root:"E", scale:"E:4",',NIV["stern"].split(',')),
 "La tierce absente, puis doublée — dans la langue de Mike Stern",96,"funkFusion",
 "Le geste : Mi 7sus4, puis Mi 7#9 ; deux cordes bougent en sens contraire, la quarte descend d'une case vers la tierce, le Mi du haut monte de trois cases vers le #9. La mélodie évite la tierce sur le sus, puis glisse de Sol# à Sol sur le 7#9. Pour improviser : Mi mixolydien sur le sus, Mi altéré sur le 7#9.",
 [(*S,6,'',B(6,-1)),(*N9,2,'',B(2,-1,q=10)),(*S,6,'',B(6,-1)),(*N9,10,'',B(10,-1,q=10,h=12))],[list(zip("ssgg",map(L,T1))),list(zip("ggss",map(L,T2)))])
s=poser(s,"fus-stern-sans-tierce-mi",g,"réécrite ; longueurs 6 + 2 + 6 + 10 temps gardées, l'arrivée anticipée du 7#9 retirée","la tierce absente, puis doublée — nylon net ; la mélodie glisse de Sol# à Sol (Fusion)",1792)
T1=['.5 A4 .5|1 C5 .5|1.5 D5 .5|2 E5 1.5 v|3.5 G5 .5','0 F5 1|1 D5 .5|1.5 C5 .5|2 A4 2 v','.5 G5 .5|1 E5 .5|1.5 D5 .5|2 E5 1.5 v|3.5 G5 .5','0 A5 1|1 F5 .5|1.5 D5 .5|2 B4 2 v',
    '.5 G4 .5|1 C5 .5|1.5 D5 .5|2 D#5 1.5 v|3.5 G5 .5','0 F5 1|1 D5 .5|1.5 C5 .5|2 D5 2 v','.5 A5 .5|1 F5 .5|1.5 D#5 .5|2 D5 1.5 v|3.5 C5 .5','0 D5 .5|.5 F5 .5|1 A5 .5|1.5 F5 .5|2 B4 2 v',
    '.5 G#4 .5|1 B4 .5|1.5 D5 .5|2 G#5 1.5 v|3.5 F5 .5','0 D5 1|1 C5 .5|1.5 D5 .5|2 G#4 2 v','.5 E5 .5|1 G#5 .5|1.5 B5 .5|2 G#5 1.5 v|3.5 F5 .5','0 D5 1|1 B4 .5|1.5 D5 .5|2 G5 2 v']
T2=['.5 G5 .5|1 A5 .5|1.5 G5 .5|2 E5 1.5 v|3.5 D5 .5','0 C5 .5|.5 D5 .5|1 F5 .5|1.5 G5 .5|2 A5 1.5 v','.5 B4 .5|1 D5 .5|1.5 G5 .5|2 E5 1.5 v|3.5 D5 .5','0 F5 .5|.5 E5 .5|1 D5 .5|1.5 B4 .5|2 D5 2 v',
    '.5 G5 .5|1 C6 .5|1.5 G5 .5|2 D#5 1.5 v|3.5 F5 .5','0 G5 .5|.5 F5 .5|1 D5 .5|1.5 F5 .5|2 G5 1.5 v','.5 C5 .5|1 D5 .5|1.5 D#5 .5|2 F5 1.5 v|3.5 D5 .5','0 D#5 .5|.5 D5 .5|1 B4 .5|1.5 A4 .5|2 D5 2 v',
    '.5 D5 .5|1 F5 .5|1.5 G#5 .5|2 B5 1.5 v|3.5 G#5 .5','0 F5 1|1 G#5 .5|1.5 F5 .5|2 D5 2 v','.5 B4 .5|1 D5 .5|1.5 E5 .5|2 G#5 1.5 v|3.5 E5 .5','0 D5 .5|.5 F5 .5|1 D5 .5|1.5 B4 .5|2 G4 1.5 v']
m1,m2,m3="G:4","G:melodicMinor:4","G:harmonicMajor:4"
acc=[("Dm9","x-5-3-5-5-x",m1,-1,7,10),("Dm7","x-5-7-5-6-x",m1,-1,7,10),("Cmaj7","x-3-5-4-5-x",m1,1,7,9),("Dm6","x-5-3-4-3-x",m1,-1,7,9),
     ("Cm(add11)","x-6-5-5-6-x",m2,2,7,9),("D#maj9","x-6-5-7-6-x",m2,-2,7,9),("Dm7","x-5-7-5-6-x",m2,-1,7,10),("Dm6","x-5-3-4-3-x",m2,-1,7,9),
     ("Ddim7","x-5-6-4-6-x",m3,-1,6,9),("Dm7b5","x-5-6-5-6-x",m3,1,6,10),("E7","x-7-6-7-5-x",m3,2,7,10),("Gadd11","x-3-5-4-3-x",m3,6,7,9)]
g=grille("fk-trois-mixolydiens",entete('lecons:{harmonique:2, modal:3}, root:"G", scale:"G:4",',NIV["mixo"].split(',')),
 "Trois mixolydiens — accords étouffables",100,"funkFusion",
 "Le geste : douze accords sans corde à vide, entre les cases 3 et 7 ; la main reste en place. Trois mixolydiens de Sol, quatre mesures chacun : d'abord Mi et La, puis le Mi descend en Mib, puis le La descend en Lab. La mélodie se pose sur la note qui vient de changer. Pour improviser : Sol mixolydien, Sol mixolydien b6, puis Sol mixolydien b2.",
 [(n,v,sc,4,'',basse(4,app,q=q,h=h)) for n,v,sc,app,q,h in acc],[list(zip("ssggssggssgg",map(L,T1))),list(zip("ggssggssggss",map(L,T2)))])
s=poser(s,"fk-trois-mixolydiens",g,"réécrite, coups nets","trois mixolydiens — nylon net ; la mélodie se pose sur la note qui change, Mib puis Lab (Funk)",1793)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
