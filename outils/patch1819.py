# python3 outils/patch1819.py [base v1818] — nouvelle grille « La lumière qui baisse » (v1819) : les sept modes sur un La à vide immobile (doigtés validés par Jérémy, La à vide demandé par lui), 4 mesures par mode, ♩ 76
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="13.6,12.6,5.2,2.8,1.5".split(',')
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
a=s.index('{id:"fus-bright-lydian"'); z=fin_grille(s,a); assert s[z]==','
s=s[:z+1]+'\n{id:"fus-lumiere-baisse", chords:[]},'+s[z+1:]
B=basse_lente_rythmee
def mode(sc,t,tv,c,cv,sept,q=7): return [(t,tv,sc,8,'',B(8,0,q=q,h=sept)),(c,cv,sc,8,'',B(8,0,q=12,h=12))]
A=(mode("A:3","Amaj7","x-0-6-6-5-x","B/A","x-0-4-4-4-x",11)+mode("A:0","Amaj7","x-0-6-6-5-x","Bm/A","x-0-4-4-3-x",11)+mode("A:4","A7","x-0-5-6-5-x","G/A","x-0-5-4-3-x",10)
 +mode("A:1","Am7","x-0-5-5-5-x","D7/A","x-0-4-5-3-x",10)+mode("A:5","Am7","x-0-5-5-5-x","Dm7/A","x-0-3-5-3-x",10)+mode("A:2","Am7","x-0-5-5-5-x","Bb/A","x-0-3-3-3-x",10)+mode("A:6","Am7b5","x-0-5-5-4-x","Ebsus2/A","x-0-3-3-4-x",10,12))
T1=['1 E5 1|2 F#5 .5|2.5 G#5 2 v|5 F#5 .5|5.5 E5 .5|6 C#5 1.5','.5 B4 .5|1 C#5 .5|1.5 F#5 .5|2 D#5 3 v|5.5 C#5 .5|6 B4 1.5',
 '1 E5 1|2 F#5 .5|2.5 E5 2 v|5 D5 .5|5.5 C#5 .5|6 B4 1.5','.5 B4 .5|1 C#5 .5|1.5 F#5 .5|2 D5 3 v|5.5 E5 .5|6 F#5 1.5',
 '1 C#5 1|2 E5 .5|2.5 G5 2 v|5 F#5 .5|5.5 E5 .5|6 C#5 1.5','.5 D5 .5|1 E5 .5|1.5 F#5 .5|2 G5 3 v|5.5 E5 .5|6 D5 1.5',
 '1 C5 1|2 D5 .5|2.5 E5 2 v|5 G5 .5|5.5 E5 .5|6 D5 1.5','.5 D5 .5|1 E5 .5|1.5 A5 .5|2 F#5 3 v|5.5 E5 .5|6 D5 1.5',
 '1 E5 1|2 D5 .5|2.5 C5 2 v|5 D5 .5|5.5 E5 .5|6 G5 1.5','.5 D5 .5|1 E5 .5|1.5 G5 .5|2 F5 3 v|5.5 D5 .5|6 C5 1.5',
 '0 G5 1|1 E5 .5|1.5 D5 .5|2 C5 2.5 v|5 D5 .5|5.5 C5 .5|6 A4 1.5','.5 F5 .5|1 D5 .5|1.5 C5 .5|2 A#4 3 v|5.5 C5 .5|6 D5 1.5',
 '1 C5 1|2 D5 .5|2.5 D#5 2 v|5 F5 .5|5.5 D#5 .5|6 C5 1.5','.5 F5 .5|1 G5 .5|1.5 F5 .5|2 D#5 5.5 v']
T2=['0 D#5 .75|.75 E5 2.25 v|3.5 F#5 .5|4 G#5 1|5 F#5 .5|5.5 C#5 2 v','0 F#5 1|1 G#5 .5|1.5 F#5 .5|2 D#5 2.5 v|5 C#5 .5|5.5 D#5 2 v',
 '.5 C#5 .5|1 E5 .5|1.5 F#5 .5|2 G#5 2 v|4.5 F#5 .5|5 E5 2.5 v','0 F#5 1|1 E5 .5|1.5 C#5 .5|2 D5 2.5 v|5 B4 .5|5.5 D5 2 v',
 '.5 E5 .5|1 F#5 .5|1.5 E5 .5|2 C#5 2 v|4.5 B4 .5|5 A4 2.5 v','0 B4 1|1 D5 .5|1.5 F#5 .5|2 G5 2.5 v|5 A5 .5|5.5 G5 2 v',
 '.5 A5 .5|1 G5 .5|1.5 E5 .5|2 D5 2 v|4.5 C5 .5|5 E5 2.5 v','0 A5 1|1 E5 .5|1.5 D5 .5|2 F#5 2.5 v|5 E5 .5|5.5 F#5 2 v',
 '.5 C5 .5|1 D5 .5|1.5 E5 .5|2 G5 2 v|4.5 F5 .5|5 E5 2.5 v','0 A5 1|1 G5 .5|1.5 E5 .5|2 F5 2.5 v|5 E5 .5|5.5 F5 2 v',
 '.5 A4 .5|1 C5 .5|1.5 D5 .5|2 E5 2 v|4.5 D5 .5|5 C5 2.5 v','0 D5 1|1 F5 .5|1.5 C5 .5|2 A#4 2.5 v|5 C5 .5|5.5 A#4 2 v',
 '.5 G5 .5|1 F5 .5|1.5 D#5 .5|2 C5 2 v|4.5 D5 .5|5 D#5 2.5 v','0 G5 1|1 F5 .5|1.5 C5 .5|2 D#5 5.5 v']
COUPS='coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, '
g=grille("fus-lumiere-baisse",entete('basseSon:"fingerReel", basseHauteurReelle:true, lecons:{modal:3, immobile:3}, root:"A", scale:"A:0",',NIV,COUPS),"La lumière qui baisse — les sept modes sur un La",76,"lentPose",
 "Le geste : la corde de La sonne à vide du début à la fin, la main reste entre les cases 3 et 6. Quatre mesures par mode, une note descend à chaque étape : lydien, ionien, mixolydien, dorien, éolien, phrygien, locrien. Tout au bout, le Mib du locrien ne bouge pas : il devient le Ré# du lydien, et la lumière revient. Pour improviser : La, et le mode affiché ; pose-toi sur la note qui vient de changer.",
 A,[list(zip("sg"*7,map(L,T1))),list(zip("gs"*7,map(L,T2)))])
s=poser(s,"fus-lumiere-baisse",g,"nouvelle grille, doigtés validés par Jérémy","nouvelle : la lumière qui baisse — les sept modes sur un La à vide, du lydien au locrien, puis la lumière revient (Fusion)",1819)
s=s.replace('>v1819 · 22/12</div>','>v1819 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
