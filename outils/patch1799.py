# python3 outils/patch1799.py [base v1798] — 2e série, 3e lot (lentes) : « Un demi-ton à la fois, et ça ne revient pas » (v1799), « Cycle de quartes en Ré dorien » (v1800)
import sys; sys.path.insert(0,'outils')
from recette import *
B=basse_lente_rythmee
NIV={"fuite":"1.2,12.6,5.8,2.2,0.4","quartes":"-6.6,12.6,13,2.2,0.4"}
SON='basseSon:"fingerReel", basseHauteurReelle:true, '
FR='frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, '
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
# accords d'une seule mesure : le jeu de la guitare alterne d'un accord à l'autre (coupsNets.alterne)
s=rep(s,'_cn.frappes[_barDansAccord%_cn.frappes.length]','_cn.frappes[(_cn.alterne?(barIdx|0):_barDansAccord)%_cn.frappes.length]')
T1=['.5 G4 .5|1 B4 .5|1.5 D5 .5|2 E5 1.5|4 D5 .5|4.5 E5 .5|5 B4 2.5 v','.5 G4 .5|1 C5 .5|1.5 E5 .5|2 D5 1.5|4 E5 .5|4.5 C5 .5|5 A#4 2.5 v',
 '.5 G4 .5|1 A#4 .5|1.5 C5 .5|2 D#5 2 v|4.5 F5 .5|5 D#5 .5|5.5 C5 .5|6 A#4 1.5','.5 C5 .5|1 D#5 .5|1.5 F5 .5|2 F#5 2 v|4.5 D#5 .5|5 C5 .5|5.5 A#4 .5|6 F#4 1.5',
 '0 F#5 1|1 D#5 .5|1.5 C#5 .5|2 A#4 2 v|4.5 C#5 .5|5 D#5 .5|5.5 F#5 .5|6 D#5 1.5','0 F#5 .5|.5 E5 .5|1 D#5 .5|1.5 B4 .5|2 A4 2 v|4.5 B4 .5|5 C#5 .5|5.5 D#5 .5|6 C#5 1.5',
 '.5 F#5 .5|1 E5 .5|1.5 C#5 .5|2 D5 2 v|4.5 E5 .5|5 F#5 .5|5.5 A5 .5|6 F#5 1.5','.5 D5 .5|1 E5 .5|1.5 D5 .5|2 F5 2 v|4.5 A5 .5|5 F5 .5|5.5 D5 .5|6 B4 1.5',
 '1 D5 .5|1.5 F5 .5|2 A5 2.5 v|5 G5 .5|5.5 F5 .5|6 D5 1.5','1 D5 .5|1.5 F5 .5|2 G#5 2.5 v|5 F5 .5|5.5 D5 .5|6 C5 1.5',
 '.5 F5 .5|1 D#5 .5|1.5 C5 .5|2 C#5 2 v|4.5 D#5 .5|5 F5 .5|5.5 G#5 .5|6 F5 1.5','.5 C#5 .5|1 D#5 .5|1.5 C#5 .5|2 E5 2 v|4.5 C#5 .5|5 A#4 .5|5.5 G#4 .5|6 C#5 1.5',
 '0 C#5 1|1 B4 .5|1.5 C#5 .5|2 E5 1.5 v|4 G#5 3 v']
T2=['0 E5 1|1 G5 .5|1.5 E5 .5|2 B4 2 v|4.5 D5 .5|5 E5 .5|5.5 G5 .5|6 B5 1.5 v','0 A5 .5|.5 G5 .5|1 E5 .5|1.5 C5 .5|2 A#4 2 v|4.5 C5 .5|5 E5 .5|5.5 G5 .5|6 A#5 1.5',
 '.5 G5 .5|1 F5 .5|1.5 D5 .5|2 D#5 2 v|4.5 G5 .5|5 A#5 .5|5.5 G5 .5|6 D#5 1.5','.5 D#5 .5|1 F5 .5|1.5 D#5 .5|2 F#5 2 v|4.5 A#5 .5|5 F#5 .5|5.5 D#5 .5|6 C5 1.5',
 '.5 C#5 .5|1 D#5 .5|1.5 F#5 .5|2 A#5 2 v|4.5 G#5 .5|5 F#5 .5|5.5 D#5 .5|6 C#5 1.5','.5 C#5 .5|1 D#5 .5|1.5 F#5 .5|2 A5 2 v|4.5 F#5 .5|5 D#5 .5|5.5 B4 .5|6 F#5 1.5',
 '0 A5 .5|.5 F#5 .5|1 E5 .5|1.5 C#5 .5|2 D5 1.5 v|4 E5 .5|4.5 F#5 .5|5 D5 2.5 v','0 A5 .5|.5 F5 .5|1 E5 .5|1.5 D5 .5|2 F5 1.5 v|4 G5 .5|4.5 A5 .5|5 F5 2.5 v',
 '.5 F5 .5|1 D5 .5|1.5 C5 .5|2 A4 2 v|4.5 C5 .5|5 D5 .5|5.5 F5 .5|6 A5 1.5','.5 F5 .5|1 D5 .5|1.5 C5 .5|2 G#4 2 v|4.5 A#4 .5|5 D5 .5|5.5 F5 .5|6 G#5 1.5',
 '1 F5 .5|1.5 G#5 .5|2 A#5 1|3 G#5 .5|3.5 F5 .5|4 D#5 .5|4.5 C5 .5|5 C#5 2.5 v','1 C#5 .5|1.5 D#5 .5|2 E5 1.5 v|4 F#5 .5|4.5 G#5 .5|5 E5 2.5 v',
 '0 G#5 1|1 E5 .5|1.5 B4 .5|2 C#5 1.5 v|4 E5 3 v']
acc=[]
for i,(r,k,vs) in enumerate((("C","C",("3-5-4-5","3-5-3-5","3-5-3-4","3-4-3-4")),("B","B",("2-4-3-4","2-4-2-4","2-4-2-3","2-3-2-3")),("Bb","A#",("1-3-2-3","1-3-1-3","1-3-1-2","1-2-1-2")))):
    for (q,m,h,qn,app),v in zip((("maj7",0,9,7,-1),("7",4,10,7,-1),("m7",1,10,7,-1),("m7b5",6,10,3,-2)),vs):
        acc.append((r+q,"x-%s-x"%v,"%s:%d"%(k,m),8,'',B(8,app,q=qn,h=h)))
acc.append(("Amaj7","x-0-2-1-2-x","A:0",8,'',B(8,2,h=9)))
g=grille("fus-demiton-fuite",entete(SON+'lecons:{pentatoniques:2, immobile:4, voicings:3, couleurs:3, cadences:2}, root:"C", scale:"C:0",',NIV["fuite"].split(','),'coupsNets:{sec:0.15, balai:0.016, '+FR),
 "Un demi-ton à la fois — et ça ne revient pas",80,"lentPose",
 "Le geste : une seule forme, un seul doigt recule d'une case à chaque accord, en Do, puis en Si, puis en Sib ; au bout, La maj7, une arrivée ailleurs. La mélodie se pose sur la note que le doigt vient de changer. Pour improviser : ionien, mixolydien, dorien, locrien sur Do, Si, puis Sib ; La ionien à l'arrivée.",
 acc,[list(zip("sgsgsgsgsgsgs",map(L,T1))),list(zip("gsgsgsgsgsgsg",map(L,T2)))])
s=poser(s,"fus-demiton-fuite",g,"réécrite, nylon, accords posés et relances, modèle v1789 ; basse aux doigts","un demi-ton à la fois, et ça ne revient pas — nylon, accords posés ; la mélodie suit le doigt jusqu'à La maj7 (Fusion)",1799)
T1=['.5 D5 .5|1 F5 .5|1.5 G5 .5|2 A5 1.5 v','0 G5 .5|.5 E5 .5|1 D5 .5|1.5 B4 .5|2 A4 1.75 v','0 B4 .5|.5 D5 .5|1 E5 1|2 A5 1.5 v','0 G5 .5|.5 E5 .5|1 C5 .5|1.5 B4 .5|2 A4 1.75 v',
 '.5 B4 .5|1 D5 .5|1.5 F5 .5|2 A5 1.5 v','.5 B4 .5|1 E5 .5|1.5 G4 .5|2 A4 1.75 v','0 C5 .5|.5 E5 .5|1 G5 1|2 A5 1.5 v','0 G5 .5|.5 F#5 .5|1 E5 .5|1.5 C#5 .5|2 A4 1.75 v']
T2=['0 A5 .5|.5 G5 .5|1 F5 .5|1.5 D5 .5|2 C5 1.5 v','.5 D5 .5|1 E5 .5|1.5 G5 .5|2 B4 1.75 v','0 D5 .5|.5 E5 .5|1 G5 .5|1.5 D5 .5|2 B4 1.5 v','.5 C5 .5|1 E5 .5|1.5 G5 .5|2 A4 1.75 v',
 '0 D5 .5|.5 F5 .5|1 A5 1|2 F5 1.5 v','.5 G5 .5|1 D5 .5|1.5 B4 .5|2 E5 1.75 v','0 E5 .5|.5 D5 .5|1 C5 1|2 G5 1.5 v','.5 G5 .5|1 E5 .5|1.5 G5 .5|2 C#5 1.75 v']
D=[("Dm11","10-x-10-10-8-x","D:1",-6,7,10),("G13","3-x-3-4-5-x","G:4",4,7,10),("Cmaj9","x-3-2-4-3-x","C:0",-6,7,9),("Fmaj13","1-x-2-2-3-x","F:3",5,7,9),("Bm7b5","7-x-7-7-6-x","B:6",-6,3,10),("Em7","x-7-5-7-8-x","E:2",4,7,10),("Am11","5-x-5-5-3-x","A:5",-1,7,10),("A7","5-x-5-6-5-x","A:symmetric:1",4,7,10)]
g=grille("fus-quartes-re-dorien",entete(SON+'lecons:{voicings:2, immobile:3}, root:"D", scale:"D:1",',NIV["quartes"].split(','),'coupsNets:{sec:0.15, balai:0.016, alterne:true, '+FR),
 "Cycle de quartes en Ré dorien — et son triton",68,"lentPose",
 "Le geste : la basse avance de quarte en quarte, Ré, Sol, Do, Fa, puis un triton jusqu'au Si, Mi, La. Au premier tour, la mélodie revient toujours sur le La : la même note change de sens à chaque accord. Pour improviser : Ré dorien (les notes de Do majeur) ; la gamme diminuée affichée sur le La 7.",
 [(n,v,sc,4,'',B(4,app,q=q,h=h)) for n,v,sc,app,q,h in D],[list(zip("ssggssgg",map(L,T1))),list(zip("ggssggss",map(L,T2)))])
s=poser(s,"fus-quartes-re-dorien",g,"réécrite, nylon, accords posés et relances, modèle v1789 ; basse aux doigts ; le La immobile","cycle de quartes en Ré dorien — la mélodie revient sur le La, qui change de sens à chaque accord (Fusion)",1800)
s=s.replace('>v1800 · 22/12</div>','>v1800 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
