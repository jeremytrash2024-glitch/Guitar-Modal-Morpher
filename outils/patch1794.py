# python3 outils/patch1794.py [base] — 2e série, 2e lot : « La basse qui monte » (v1794, sa basse gardée), « Échelle des modes · La dorien » (v1795)
import sys; sys.path.insert(0,'outils')
from recette import *
NIV={"nitti":"-8.5,12.6,0.5,1.5,-0.5","dor":"-2.3,12.6,7.5,2.2,0.5"}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
a=s.index('{id:"fus-nitti-basse-monte"'); BL=[json.loads(x) for x in re.findall(r'basseLigne:(\[\[.*?\]\])',s[a:fin_grille(s,a)])]; assert len(BL)==8
T1=['.5 E5 .5|1 D5 .5|1.5 E5 .5|2 G5 1.5 v|3.5 A5 .5','0 G5 .5|.5 D5 .5|1 C5 .5|1.5 D5 .5|2 E5 2 v','.5 C5 .5|1 F5 .5|1.5 G5 .5|2 D5 1.5 v|3.5 F5 .5','0 D#5 1|1 F#5 .5|1.5 D#5 .5|2 C5 2 v',
    '.5 G4 .5|1 C5 .5|1.5 D5 .5|2 A4 1.5 v|3.5 C5 .5','0 C#5 1|1 E5 .5|1.5 C#5 .5|2 G4 2 v','.5 A4 .5|1 C5 .5|1.5 D5 .5|2 E5 1.5 v|3.5 G5 .5','0 A5 1|1 G5 .5|1.5 F5 .5|2 D5 2 v']
T2=['0 G5 .5|.5 A5 .5|1 B5 1 v|2 A5 .5|2.5 G5 .5|3 E5 .5|3.5 D5 .5','0 C5 .5|.5 E5 .5|1 G5 1.5 v|2.5 E5 .5|3 D5 .5|3.5 C5 .5','.5 A4 .5|1 C5 .5|1.5 D5 .5|2 A5 1.5 v|3.5 G5 .5','0 F#5 1.5 v|1.5 D#5 .5|2 C5 .5|2.5 D#5 .5|3 A5 1',
    '.5 G5 .5|1 E5 .5|1.5 G5 .5|2 C6 1.5 v|3.5 A5 .5','0 G5 1|1 E5 .5|1.5 G5 .5|2 C#5 2 v','.5 D5 .5|1 E5 .5|1.5 A5 .5|2 G5 1.5 v|3.5 E5 .5','0 F5 .5|.5 E5 .5|1 D5 .5|1.5 C5 .5|2 D5 2 v']
N=[("Cmaj9","x-3-2-4-3-x","C:0"),("C/E","x-7-5-5-5-x","C:0"),("F","x-8-7-5-6-x","C:0"),("F#dim7","x-9-10-8-10-x","F#:symmetric:0"),("C/G","3-x-5-5-5-3","C:0"),("A7","5-7-5-6-5-5","A:harmonicMinor:4"),("Dm9","x-5-3-5-5-x","C:0"),("G7sus4","3-5-3-5-3-3","C:0")]
g=grille("fus-nitti-basse-monte",entete('lecons:{basses:3, cadences:1}, root:"C", scale:"C:0",',NIV["nitti"].split(',')),
 "La basse qui monte — dans la langue d'Adam Nitti",88,"funkFusion",
 "Le geste : des accords presque banals à la guitare ; c'est la basse qui les fait monter, Do, Mi, Fa, Fa#, Sol, La, un pas à chaque mesure, puis Ré et Sol pour boucler. Au premier tour, la mélodie fait l'inverse : elle descend pendant que la basse monte. Pour improviser : Do majeur, Fa# diminué sur le Fa# dim7, La phrygien dominant sur le La 7.",
 [(n,v,sc,4,'',(b,b)) for (n,v,sc),b in zip(N,BL)],[list(zip("ssggssgg",map(L,T1))),list(zip("ggssggss",map(L,T2)))])
s=poser(s,"fus-nitti-basse-monte",g,"réécrite, coups nets ; ligne de basse gardée note pour note","la basse qui monte — sa basse gardée, la mélodie descend en face ; nylon net (Fusion)",1794)
T1=['.5 A4 .5|1 C5 .5|1.5 E5 .5|2 F#5 2 v|4.5 E5 .5|5 C5 .5|5.5 D5 .5|6 E5 1.5','.5 B4 .5|1 D5 .5|1.5 E5 .5|2 F#5 2 v|4.5 A5 .5|5 F#5 .5|5.5 E5 .5|6 D5 1.5','.5 A4 .5|1 C5 .5|1.5 D5 .5|2 F#5 2 v|4.5 E5 .5|5 D5 .5|5.5 C5 .5|6 A4 1.5','.5 B4 .5|1 D5 .5|1.5 F#5 .5|2 E5 1.5 v|3.5 D5 .5|4 B4 .5|4.5 D5 .5|5 F#5 2.5 v']
T2=['0 E5 .25|.25 F#5 .25|.5 A5 .5|1 F#5 1.5 v|2.5 E5 .5|3 C5 .5|3.5 D5 .5|4 E5 .5|4.5 G5 .5|5 A5 2 v','.5 F#5 .5|1 A5 .5|1.5 F#5 .5|2 E5 .5|2.5 D5 1.5 v|4.5 B4 .5|5 D5 .5|5.5 E5 .5|6 F#5 1.5','.5 C6 .5|1 A5 .5|1.5 F#5 .5|2 E5 1 v|3 F#5 .5|3.5 A5 .5|4 C6 1|5 A5 .5|5.5 F#5 2 v','.5 B4 .5|1 E5 .5|1.5 F#5 .5|2 G5 1|3 F#5 .5|3.5 E5 .5|4 D5 .5|4.5 E5 .5|5 F#5 2.5 v']
g=grille("fk-echelle-dorien",entete('lecons:{modal:3, voicings:2, basses:1}, root:"A", scale:"A:1",',NIV["dor"].split(',')),
 "Échelle des modes 4/7 · La dorien — Fa#, la sixte majeure",100,"funkFusion",
 "Le geste : la main descend le manche avec la basse, La m7, Sol maj7, Fa# m7b5, puis Mi m7 au sillet. La note du mode, c'est le Fa#, la sixte majeure : la mélodie s'y pose sur chaque accord. Ses voisines : La mixolydien (Do devient Do#), La éolien (Fa# devient Fa). Pour improviser : La dorien, en appuyant sur le Fa#.",
 [("Am7","5-x-5-5-5-x","A:1",8,'',basse(8,-1)),("Gmaj7","3-x-4-4-3-x","A:1",8,'',basse(8,-2,h=9)),("F#m7b5","2-x-2-2-1-x","A:1",8,'',basse(8,-1,q=6)),("Em7","0-2-2-0-3-0","A:1",8,'',basse(8,4))],[list(zip("sgsg",map(L,T1))),list(zip("gsgs",map(L,T2)))])
s=poser(s,"fk-echelle-dorien",g,"réécrite, coups nets","échelle des modes, La dorien — nylon net ; la mélodie se pose sur le Fa# à chaque accord (Funk)",1795)
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
