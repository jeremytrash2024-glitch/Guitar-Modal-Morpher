# python3 outils/patch1812.py [base v1811] — 3e série, 1er lot : « Éclaircie lydienne » (v1812), « Funk serré en La mineur » (v1813)
import sys; sys.path.insert(0,'outils')
from recette import *
NIV={"lyd":"-0.9,12.6,9.6,1.2,0.8","pas":"-4.6,12.6,9.2,2.1,0.7"}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
SON='nappe:"rhodes", basseSon:"fingerReel", '
T1=['.5 B4 .5|1 D5 .5|1.5 E5 .5|2 C#5 2 v|4.5 E5 .5|5 F#5 .5|5.5 E5 .5|6 C#5 1.5','.5 B4 .5|1 D5 .5|1.5 E5 .5|2 F#5 2 v|4.5 A5 .5|5 F#5 .5|5.5 E5 .5|6 D5 1.5',
 '.5 C#5 .5|1 D#5 .5|1.5 G5 .5|2 F5 2 v|4.5 D#5 .5|5 C#5 .5|5.5 D#5 .5|6 F5 1.5','0 E5 2 v|2.5 F#5 .5|3 A5 .5|3.5 F#5 .5|4 E5 .5|4.5 D5 .5|5 A4 2.5 v']
T2=['0 F#5 .5|.5 E5 .5|1 D5 .5|1.5 C#5 1.5 v|3.5 B4 .5|4 C#5 .5|4.5 E5 .5|5 F#5 2 v','.5 A5 .5|1 F#5 .5|1.5 E5 .5|2 B4 1.5 v|4 D5 .5|4.5 E5 .5|5 F#5 2.5 v',
 '.5 G5 .5|1 F5 .5|1.5 D#5 .5|2 C#5 1|3 D#5 .5|3.5 F5 1.5 v|5.5 G5 .5|6 F5 1.5','.5 F#5 .5|1 E5 .5|1.5 D5 .5|2 B4 1|3 D5 .5|3.5 E5 .5|4 F#5 .5|4.5 A5 .5|5 E5 2.5 v']
g=grille("fus-bright-lydian",entete(SON+'lecons:{lydien:2}, root:"G", scale:"G:3",',NIV["lyd"].split(','),'coupsNets:{sec:0.12, tient:2.25, temps:0.6}, '),"Éclaircie lydienne & turnaround",104,"funkFusion",
 "Le geste : sur la corde de Si, la main descend d'une case à chaque accord, Mi m9 case 7, La 7alt case 6, Ré 6/9 case 5 : Fa#, Fa, Mi. La mélodie suit ce doigt ; avant lui, le Do# du Sol maj7#11 allume la lumière. Pour improviser : Sol lydien, Mi dorien, La altéré, puis la penta majeure de Ré.",
 [("Gmaj7#11","3-x-4-4-2-x","G:3",8,'',basse(8,-2,h=9)),("Em9","0-7-5-7-7-x","E:1",8,'',basse(8,4)),("A7alt","5-x-5-6-6-x","A:melodicMinor:6",8,'',basse(8,4,q=10,h=8)),("D6/9","x-5-4-4-5-5","D:pentatonic:0",8,'',basse(8,-6,h=9))],
 [list(zip("sgsg",map(L,T1))),list(zip("gsgs",map(L,T2)))])
s=poser(s,"fus-bright-lydian",g,"réécrite, coups nets, modèle v1795","éclaircie lydienne — nylon net ; la mélodie suit le doigt qui descend, Fa#, Fa, Mi (Fusion)",1812)
T1=['.5 A4 .5|1 C5 .5|1.5 D5 .5|2 E5 1|3.5 G5 .5|4 E5 .5|4.5 D5 .5|5 A4 2 v','.5 F#5 .5|1 A5 .5|1.5 F#5 .5|2 E5 1.5 v|4.5 D5 .5|5 C5 .5|5.5 A4 .5|6 D5 1.5',
 '0 E5 1|1.5 G5 .5|2 A5 .5|2.5 G5 .5|3 E5 .5|3.5 D5 .5|4 C5 .5|4.5 D5 .5|5 E5 2.5 v','.5 F5 .5|1 G5 .5|1.5 F5 .5|2 D#5 1.5 v','.5 F#5 .5|1 G#5 .5|1.5 F#5 .5|2 E5 1.5 v',
 '0 E5 .5|.5 G5 .5|1 A5 1|2.5 G5 .5|3 E5 .5|3.5 D5 .5|4 C5 .5|4.5 D5 .5|5 E5 2.5 v']
T2=['0 A5 .5|.5 G5 .5|1 E5 .5|1.5 D5 .5|2 E5 2 v|4.5 G5 .5|5 F#5 .5|5.5 E5 .5|6 D5 1.5','.5 A4 .5|1 D5 .5|1.5 E5 .5|2 F#5 1.5 v|4 A5 .5|4.5 F#5 .5|5 E5 2.5 v',
 '.5 G5 .5|1 E5 .5|1.5 D5 .5|2 A4 1|3 C5 .5|3.5 D5 .5|4 E5 .5|4.5 G5 .5|5 E5 2.5 v','0 D#5 .5|.5 F5 .5|1 G5 1|2 D#5 1.5 v','0 E5 .5|.5 F#5 .5|1 G#5 1|2 E5 1.5 v',
 '.5 D5 .5|1 C5 .5|1.5 A4 .5|2 E5 1.5 v|4 D5 .5|4.5 C5 .5|5 A4 2.5 v']
g=grille("fk-paspalj-funk-lam",entete(SON+'lecons:{modal:1, "cordes-vides":2}, root:"A", scale:"A:1",',NIV["pas"].split(',')),"Funk serré en La mineur — dans la langue d'Igor Paspalj",96,"funkFusion",
 "Le geste : La m9 et Ré 13 gardent trois doigts en place sur les cordes aiguës ; puis Fa 9 et Mi 9, la même forme une case plus bas. La mélodie revient toujours sur le Mi ; il ne cède qu'une fois, d'une case, sur le Fa 9 (Mib), et remonte. Pour improviser : La dorien, puis Fa mixolydien et Mi mixolydien.",
 [("Am9","x-0-5-5-5-7","A:1",8,'',basse(8,4)),("D13","x-5-4-5-5-7","D:4",8,'',basse(8,-4)),("Am9","x-0-5-5-5-7","A:1",8,'',basse(8,-3)),("F9","x-8-7-8-8-x","F:4",4,'',basse(4,0)),("E9","x-7-6-7-7-x","E:4",4,'',basse(4,4)),("Am9","x-0-5-5-5-7","A:1",8,'',basse(8,-1))],
 [list(zip("sgsgsg",map(L,T1))),list(zip("gsgsgs",map(L,T2)))])
s=poser(s,"fk-paspalj-funk-lam",g,"réécrite, coups nets, modèle v1795","funk serré en La mineur — nylon net ; la mélodie revient sur le Mi, qui ne cède qu'une fois (Funk)",1813)
s=s.replace('>v1813 · 22/12</div>','>v1813 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
