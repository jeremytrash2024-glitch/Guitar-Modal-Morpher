# python3 outils/patch1801.py [base v1800] — v1801 : la rafale reste affichée en pause (Stop et changement de grille l'effacent) ; v1802 « Groove néo-soul en La mineur », v1803 « Vamp néo-soul en Ré » : fin de la 2e série
import sys; sys.path.insert(0,'outils')
from recette import *
B=basse_lente_rythmee
NIV={"am":"1.2,12.6,5.8,2.2,0.4","dm":"1.2,12.6,5.8,2.2,0.4"}
SON='basseSon:"fingerReel", basseHauteurReelle:true, '
COUPS='coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, '
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'try{ if(window._rafG) window._rafG.effacer(); }catch(e){}   // v1702','try{ if(window._rafG){ if(pause) window._rafG.figer(); else window._rafG.effacer(); } }catch(e){}   // v1702 ; v1801 : en pause, la rafale reste affichée')
s=rep(s,'dessinerGrand, effacer, etat:()=>cur','dessinerGrand, effacer, figer:()=>{ document.querySelectorAll(".rfg-pt.rf-joue").forEach(x=>x.classList.remove("rf-joue")); }, etat:()=>cur')
i=s.index('function _loadGridOntoBoard(gr){'); k=i+len('function _loadGridOntoBoard(gr){')
s=s[:k]+'\ntry{ if(window._rafG && typeof _activeGrid!=="undefined" && _activeGrid!==gr) window._rafG.effacer(); }catch(e){}   // v1801'+s[k:]
T1=['.5 A4 .5|1 C5 .5|1.5 E5 .5|2 G5 2 v|4.5 E5 .5|5 D5 .5|5.5 C5 .5|6 A4 1.5','.5 A4 .5|1 D5 .5|1.5 E5 .5|2 F#5 2 v|4.5 A5 .5|5 F#5 .5|5.5 E5 .5|6 D5 1.5',
 '0 B4 .5|.5 D5 .5|1 E5 .5|1.5 D5 .5|2 F#5 1.5 v|4 A5 .5|4.5 B5 .5|5 F#5 2.5 v','1 B4 .5|1.5 D5 .5|2 E5 1|3 D5 .5|3.5 E5 .5|4 F#5 2 v|6.5 E5 .5|7 D5 .75',
 '.5 E5 .5|1 D5 .5|1.5 C5 .5|2 D5 1.5|4 E5 .5|4.5 F5 .5|5 G5 2.5 v','0 F#5 2 v|2.5 E5 .5|3 D5 .5|3.5 B4 .5|4 C5 .5|4.5 D5 .5|5 E5 2.5 v']
T2=['0 G5 1|1 E5 .5|1.5 D5 .5|2 E5 2 v|4.5 G5 .5|5 A5 .5|5.5 G5 .5|6 E5 1.5','0 B5 .5|.5 A5 .5|1 F#5 .5|1.5 E5 .5|2 A4 2 v|4.5 D5 .5|5 E5 .5|5.5 A5 .5|6 F#5 1.5',
 '.5 A5 .5|1 F#5 .5|1.5 E5 .5|2 D5 1.5 v|4 E5 .5|4.5 F#5 .5|5 B5 2.5 v','0 A5 .5|.5 F#5 .5|1 E5 .5|1.5 D5 .5|2 B4 2 v|4.5 D5 .5|5 E5 .5|5.5 A5 .5|6 F#5 1.5',
 '.5 G5 .5|1 F5 .5|1.5 E5 .5|2 C5 1.5 v|4 D5 .5|4.5 C5 .5|5 A#4 2.5 v','.5 A4 .5|1 B4 .5|1.5 E5 .5|2 F#5 3 v|5.5 E5 .5|6 A5 1.5 v']
g=grille("fus-neosoul-am",entete(SON+'lecons:{cadences:2, lydien:3, immobile:2}, root:"A", scale:"A:1",',NIV["am"].split(','),COUPS),"Groove Néo-Soul en La mineur",84,"lentPose",
 "Le geste : le doigt sur le Fa#, corde de Ré case 4, ne bouge pas pendant Ré 13, Sol maj9 et Do maj7#11 ; il monte sur le Mi 7#9, puis revient sur La m6/9. Au premier tour, la mélodie tient ce Fa# avec lui. Pour improviser : La dorien, Ré mixolydien, Sol ionien, Do lydien ; Mi altéré sur le Mi 7#9 ; La mineur mélodique à l'arrivée.",
 [("Am11","5-x-5-5-3-x","A:1",8,'',B(8,4)),("D13","x-5-4-5-5-7","D:4",8,'',B(8,-6)),("Gmaj9","3-x-4-4-3-5","G:0",8,'',B(8,4,h=9)),("Cmaj7#11","x-3-4-4-5-x","C:3",8,'',B(8,-7,h=9)),("E7#9","x-7-6-7-8-x","E:melodicMinor:6",8,'',B(8,4)),("Am6/9","5-x-4-5-5-7","A:melodicMinor:0",8,'',B(8,-1,h=9))],
 [list(zip("sgsgsg",map(L,T1))),list(zip("gsgsgs",map(L,T2)))])
s=poser(s,"fus-neosoul-am",g,"réécrite, modèle v1789, basse aux doigts ; La m11 en La dorien (affichait Sol dorien)","groove néo-soul en La mineur — nylon, accords posés ; le doigt sur le Fa# ne bouge pas, la mélodie le tient (Fusion)",1802)
T1=['.5 A4 .5|1 D5 .5|1.5 E5 .5|2 C5 2 v|4.5 D5 .5|5 F5 .5|5.5 E5 .5|6 C5 1.5','0 A5 .5|.5 F#5 .5|1 E5 1|2 C#5 2 v|4.5 B4 .5|5 C#5 .5|5.5 E5 .5|6 F#5 1.5',
 '1 B4 .5|1.5 C#5 .5|2 D5 2.5 v|5 E5 .5|5.5 F#5 .5|6 A5 1.5','0 F#5 1|1 E5 .5|1.5 D5 .5|2 C#5 1.5 v|4 E5 .5|4.5 D5 .5|5 C#5 2.5 v']
T2=['0 E5 .5|.5 F5 .5|1 G5 .5|1.5 A5 .5|2 B5 2 v|4.5 A5 .5|5 G5 .5|5.5 E5 .5|6 D5 1.5','.5 F#5 .5|1 E5 .5|1.5 C#5 .5|2 B4 2 v|4.5 C#5 .5|5 E5 .5|5.5 F#5 .5|6 B5 1.5',
 '0 A5 .5|.5 F#5 .5|1 E5 .5|1.5 D5 .5|2 B4 1.5 v|4 D5 .5|4.5 E5 .5|5 B4 2.5 v','.5 C#5 .5|1 E5 .5|1.5 F#5 .5|2 B5 2 v|4.5 A5 .5|5 F#5 .5|5.5 E5 .5|6 C#5 1.5']
g=grille("fus-neosoul-dm",entete(SON+'lecons:{cadences:1, lydien:2}, root:"D", scale:"D:1",',NIV["dm"].split(','),COUPS),"Vamp Néo-Soul en Ré (respirant)",82,"lentPose",
 "Le geste : Ré m9, Sol maj7#11, Mi m9, La 13 ; dans les accords, une voix monte et revient : Do, Do#, Ré, Do#. Au premier tour, la mélodie la suit ; au deuxième, elle se pose sur le Si, commun aux quatre gammes. Pour improviser : Ré dorien, Sol lydien, Mi dorien, La mixolydien.",
 [("Dm9","x-5-3-5-5-x","D:1",8,'',B(8,-6)),("Gmaj7#11","3-x-4-4-2-x","G:3",8,'',B(8,-2,h=9)),("Em9","0-7-5-7-7-x","E:1",8,'',B(8,4)),("A13","x-0-2-0-2-2","A:4",8,'',B(8,4))],
 [list(zip("sgsg",map(L,T1))),list(zip("gsgs",map(L,T2)))])
s=poser(s,"fus-neosoul-dm",g,"réécrite, modèle v1789, basse aux doigts","vamp néo-soul en Ré — nylon, accords posés ; la mélodie suit la voix Do, Do#, Ré, Do# (Fusion)",1803)
s=s.replace('>v1803 · 22/12</div>','>v1803 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
