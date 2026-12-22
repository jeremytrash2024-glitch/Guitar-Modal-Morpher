# python3 outils/patch1782.py [niveaux] — « Le Si qui ne bouge pas » réécrit : chaque phrase se pose sur le Si, qui change de rôle
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="-9.5,12.6,6,1.4,0.4"   # mesurés
niv=sys.argv[1].split(',') if len(sys.argv)>1 else NIV.split(',')
T1=['.5 E5 .5|1 F#5 .5|1.5 D5 .5|2 B4 1.5 v|3.5 D5 .5','0 E5 1|1 D5 .5|1.5 B4 2 v','.5 A5 .5|1 F#5 .5|1.5 E5 .5|2 B5 1.5 v|3.5 A5 .5','0 F#5 1|1 E5 .5|1.5 D5 .5|2 B4 2 v',
    '.5 B4 .5|1 D5 .5|1.5 F#5 1.5 v|3 A5 .5|3.5 F#5 .5','0 E5 .5|.5 G5 .5|1 E5 .5|1.5 D5 .5|2 B4 1.5 v','.5 D5 .5|1 E5 .5|1.5 F#5 .5|2 A5 .5|2.5 B5 1.5 v','.5 A5 .5|1 F#5 .5|1.5 D5 .5|2 E5 .5|2.5 D5 .5|3 B4 1']
T2=['0 B4 .5|.5 D5 .5|1 E5 .5|1.5 F#5 .5|2 B5 1.5 v|3.5 A5 .5','0 G5 .5|.5 E5 .5|1 D5 .5|1.5 E5 .5|2 B4 1.5 v','.5 A4 .5|1 B4 .5|1.5 D5 .5|2 F#5 1.5 v|3.5 E5 .5','0 D5 1|1 B4 .5|1.5 D5 .5|2 E5 2 v',
    '.5 F#5 .5|1 A5 .5|1.5 B5 1 v|2.5 D6 .5|3 B5 .5|3.5 A5 .5','0 B5 1|1 G5 .5|1.5 E5 .5|2 D5 .5|2.5 B4 1.5 v','.5 E5 .5|1 F#5 .5|1.5 A5 1.5 v|3 F#5 .5|3.5 E5 .5','0 D5 .5|.5 E5 .5|1 B4 2.5 v']
acc=[("Cmaj7#11","x-7-4-4-x-x","G:0",4,'',basse(4,-2,h=9)),("Am9","x-3-5-4-x-x","G:0",4,'',basse(4,4)),("D13","x-3-4-4-x-x","G:0",4,'',basse(4,4)),("Gmaj13","x-7-4-4-x-x","G:0",4,'',basse(4,4,h=9))]*2
g=grille("fus-carlton-si-immobile",entete('lecons:{immobile:2, voicings:2}, root:"G", scale:"G:0",',niv),
 "Le Si qui ne bouge pas — dans la langue de Larry Carlton",100,"funkFusion",
 "Le geste : le Si reste sous le même doigt, case 4 de la corde de Sol ; les deux autres notes bougent autour. Do maj7#11 et Sol maj13 ont le même doigté, seule la basse change. La mélodie aussi revient toujours au Si. Pour improviser : Sol majeur du début à la fin, en partant du Si.",
 acc,[list(zip("ssggssgg",map(L,T1))),list(zip("ggssggss",map(L,T2)))])
s=poser(lire(),"fus-carlton-si-immobile",g,"réécrite ; les quatre mesures écrites deux fois","le Si qui ne bouge pas réécrit — la mélodie revient toujours au Si ; nylon net, basse, sax et Solo écrits (Fusion)",1782)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
