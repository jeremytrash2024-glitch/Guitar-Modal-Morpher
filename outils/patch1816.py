# python3 outils/patch1816.py [base v1815] — 3e série, 2e lot : « Tour fusion en Do mineur » (v1816), « Ballade Gospel en Sol » (v1817)
import sys; sys.path.insert(0,'outils')
from recette import *
NIV={"tour":"0.8,12.6,13,1.5,0.8","gos":"1.2,12.6,8.9,1.2,0.6"}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
SEC='coupsNets:{sec:0.09, rel:0.035, tient:2.25, temps:0.42}, '
T1=['.5 C5 .5|1 D5 .5|1.5 D#5 .5|2 F5 2 v|4.5 G5 .5|5 F5 .5|5.5 D#5 .5|6 C5 1.5','.5 G5 .5|1 A5 .5|1.5 G5 .5|2 F5 1.5 v','0 D5 .5|.5 D#5 .5|1 F5 1|2 G#5 .5|2.5 F5 1.25 v','.5 G5 .5|1 G#5 .5|1.5 G5 .5|2 F5 1.5 v',
 '0 D#5 .5|.5 D5 .5|1 C5 .5|1.5 D5 .5|2 D#5 .5|2.5 F5 1.25 v','.5 C#5 .5|1 D#5 .5|1.5 C#5 .5|2 F5 1.5 v','0 G5 .5|.5 F5 .5|1 C#5 1|2 D#5 .5|2.5 F5 1.25 v','.5 G5 .5|1 G#5 .5|1.5 G5 .5|2 F5 2 v|4.5 D#5 .5|5 C5 .5|5.5 D#5 .5|6 F5 1.5']
T2=['0 G5 1|1 F5 .5|1.5 D#5 .5|2 D5 2 v|4.5 D#5 .5|5 F5 .5|5.5 G5 .5|6 A#5 1.5','0 A5 .5|.5 G5 .5|1 D5 .5|1.5 F5 .5|2 G5 1.5 v','.5 G#5 .5|1 F5 .5|1.5 D#5 .5|2 D5 1.5 v','0 G#5 .5|.5 G5 .5|1 F5 .5|1.5 D#5 .5|2 B4 1.5 v',
 '.5 C5 .5|1 D5 .5|1.5 D#5 .5|2 G5 1.5 v','0 F5 .5|.5 D#5 .5|1 C#5 .5|1.5 C5 .5|2 C#5 1.5 v','.5 A#4 .5|1 C#5 .5|1.5 D#5 .5|2 G5 1.5 v','0 F5 .5|.5 G5 .5|1 G#5 .5|1.5 C6 .5|2 G5 2 v|4.5 F5 .5|5 D#5 .5|5.5 F5 .5|6 C5 1.5']
A=[("Cm(add9)","x-3-1-0-3-x","C:5",8,2,7,10),("Ebmaj9#11","x-6-7-7-6-x","D#:3",4,0,7,9),("Dm7b5","x-5-6-5-6-x","D:harmonicMinor:1",4,-6,3,10),("G7alt","3-x-3-4-4-4","G:harmonicMinor:4",4,4,7,10),("Cm9","x-3-1-3-3-x","C:5",4,-1,7,10),("Bbm7","x-1-3-1-2-x","A#:1",4,4,7,10),("Eb7","x-6-5-6-4-x","D#:4",4,-1,7,10),("Dbmaj7#11","x-4-5-5-6-x","C#:3",8,0,7,9)]
g=grille("fus-gardiner-cm-tour",entete('nappe:"rhodes", basseSon:"fingerReel", lecons:{cadences:3, harmonique:3}, root:"C", scale:"C:5",',NIV["tour"].split(','),SEC),"Tour fusion en Do mineur — pour improviser dessus",96,"funkFusion",
 "Le geste : huit accords en formes serrées, une mesure chacun, deux pour le premier et le dernier. Une note va avec les huit : le Fa. Au premier tour, la mélodie s'y pose à chaque accord ; au deuxième, elle s'en échappe. Pour improviser : tourne autour du Fa, puis Do éolien, Mib lydien, Ré locrien #6, Sol phrygien dominant, Sib dorien, Mib mixolydien, Réb lydien.",
 [(n,v,sc,b,'',basse(b,app,q=q,h=h)) for n,v,sc,b,app,q,h in A],[list(zip("sggssggs",map(L,T1))),list(zip("gssggssg",map(L,T2)))])
s=poser(s,"fus-gardiner-cm-tour",g,"réécrite, coups nets (réglage sec v1814)","tour fusion en Do mineur — nylon sec ; une seule note, le Fa, va avec les huit accords (Fusion)",1816)
T1=['.5 D5 .5|1 E5 .5|1.5 D5 .5|2 B4 2 v|4.5 D5 .5|5 E5 .5|5.5 F#5 .5|6 D5 1.5','.5 A4 .5|1 D5 .5|1.5 F#5 .5|2 E5 1|3 D5 .5|3.5 B4 2 v|6 D5 .5|6.5 A4 1.25','.5 E5 .5|1 G5 .5|1.5 A5 .5|2 G5 1|3 E5 .5|3.5 D5 .5|4 E5 .5|4.5 D5 .5|5 B4 2.5 v','.5 C5 .5|1 D5 .5|1.5 E5 .5|2 G5 1|3 E5 .5|3.5 D5 .5|4 C5 .5|4.5 D5 .5|5 A#4 2.5 v']
T2=['0 B5 1|1 A5 .5|1.5 F#5 .5|2 D5 1.5 v|4 E5 .5|4.5 F#5 .5|5 B5 2.5 v','0 A5 1|1 F#5 .5|1.5 E5 .5|2 D5 2 v|4.5 E5 .5|5 F#5 .5|5.5 A5 .5|6 F#5 1.5','0 G5 1|1 E5 .5|1.5 D5 .5|2 B4 2 v|4.5 D5 .5|5 E5 .5|5.5 G5 .5|6 B5 1.5','0 A#5 1.5 v|1.5 G5 .5|2 E5 .5|2.5 D5 .5|3 C5 1|4.5 D5 .5|5 E5 .5|5.5 D5 .5|6 A#4 1.5 v']
B=basse_lente_rythmee
COUPS='coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, '
g=grille("fus-gospel-g",entete('basseSon:"fingerReel", basseHauteurReelle:true, lecons:{basses:1, cadences:1}, root:"G", scale:"G:0",',NIV["gos"].split(','),COUPS),"Ballade Gospel / R&B en Sol",76,"lentPose",
 "Le geste : la basse descend, Sol, Fa#, Mi, puis tombe sur Do. Au premier tour, la mélodie se pose sur le Si trois fois de suite ; sur le Do 9, il cède d'un demi-ton, Sib, la couleur de l'église. Pour improviser : Sol ionien, Mi éolien, puis Do mixolydien sur le Do 9.",
 [("Gmaj7","3-x-4-4-3-x","G:0",8,'',B(8,0,h=9)),("D/F#","2-x-0-2-3-2","G:0",8,'',B(8,-1,q=3,h=8)),("Em7","x-x-2-4-3-3","E:5",8,'',B(8,7)),("C9","x-3-2-3-3-x","C:4",8,'',B(8,-4))],
 [list(zip("sgsg",map(L,T1))),list(zip("gsgs",map(L,T2)))])
s=poser(s,"fus-gospel-g",g,"réécrite, modèle v1789, basse aux doigts","ballade gospel en Sol — nylon, accords posés ; le Si tient trois accords, puis cède en Sib (Fusion)",1817)
s=s.replace('>v1817 · 22/12</div>','>v1817 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
