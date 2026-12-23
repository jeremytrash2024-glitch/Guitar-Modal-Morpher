# python3 outils/patch1808.py [base v1807] — Échelle des modes, moitié sombre : La éolien (v1808, réécrite), La phrygien (v1809) et La locrien (v1810) NOUVELLES grilles à côté des versions Metal (choix de Jérémy)
import sys; sys.path.insert(0,'outils')
from recette import *
NIV={"eol":"-3,12.6,4.1,1.5,0.5","phr":"12.9,12.6,4.6,2.5,0.3","loc":"13.6,12.6,2.4,2.8,0.1"}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def faire(s,v,id,cle,mode,nom,desc,acc,T1,T2,nouv,com):
    g=grille(id,entete('nappe:"rhodes", basseSon:"fingerReel", lecons:{modal:3, voicings:2, basses:1}, root:"A", scale:"%s",'%mode,NIV[cle].split(',')),nom,100,"funkFusion",desc,
      [(n,d,mode,8,'',basse(8,app,q=q,h=h)) for n,d,app,q,h in acc],[list(zip("sgsg",map(L,T1))),list(zip("gsgs",map(L,T2)))])
    return poser(s,id,g,com,nouv,v)
# deux places neuves dans la famille Funk, juste après La dorien
a=s.index('{id:"fk-echelle-dorien"'); z=fin_grille(s,a); assert s[z]==','
s=s[:z+1]+'\n{id:"fk-echelle-phrygien", chords:[]},\n{id:"fk-echelle-locrien", chords:[]},'+s[z+1:]
s=faire(s,1808,"rock-echelle-eolien","eol","A:5","Échelle des modes 5/7 · La éolien (mineur naturel) — Fa, la sixte mineure",
 "Le geste : la main descend le manche avec la basse, La m7, Sol 7, Fa maj7, puis Mi m7. La note du mode, c'est le Fa, la sixte mineure : sur le Sol 7 la mélodie s'y pose, sur les autres accords il retombe. Ses voisines : La dorien (Fa devient Fa#), La phrygien (Si devient Sib). Pour improviser : La éolien, en laissant le Fa retomber sur le Mi.",
 [("Am7","5-x-5-5-5-x",-1,7,10),("G7","3-x-3-4-3-x",-1,7,10),("Fmaj7","1-x-2-2-1-x",0,7,9),("Em7","x-7-9-7-8-0",4,7,10)],
 ['.5 A4 .5|1 C5 .5|1.5 E5 .5|2 F5 .75|2.75 E5 1.5 v|4.5 D5 .5|5 F5 .5|5.5 E5 .5|6 C5 1.5','.5 B4 .5|1 D5 .5|1.5 G5 .5|2 F5 2 v|4.5 E5 .5|5 D5 .5|5.5 E5 .5|6 F5 1.5',
  '.5 A4 .5|1 C5 .5|1.5 G5 .5|2 F5 .75|2.75 C5 1 v|4 E5 .5|4.5 C5 .5|5 A4 2.5 v','.5 B4 .5|1 E5 .5|1.5 G5 .5|2 F5 .75|2.75 E5 1.5 v|4.5 D5 .5|5 B4 2.5 v'],
 ['0 A5 .5|.5 G5 .5|1 F5 .5|1.5 E5 1.5 v|3.5 C5 .5|4 D5 .5|4.5 E5 .5|5 G5 2 v','.5 G5 .5|1 A5 .5|1.5 G5 .5|2 F5 1.5 v|4 D5 .5|4.5 E5 .5|5 F5 2 v',
  '.5 C5 .5|1 E5 .5|1.5 G5 .5|2 A5 1|3 G5 .5|3.5 F5 .75|4.25 E5 1.25 v|5.5 D5 .5|6 C5 1.5','.5 D5 .5|1 E5 .5|1.5 D5 .5|2 B4 1|3 D5 .5|3.5 E5 .5|4 G5 .5|4.5 F5 .5|5 E5 2.5 v'],
 "échelle des modes, La éolien — même son que La dorien ; le Fa retombe sur le Mi","réécrite, coups nets, modèle de La dorien v1795")
s=faire(s,1809,"fk-echelle-phrygien","phr","A:2","Échelle des modes 6/7 · La phrygien, version nylon — Sib, la seconde mineure",
 "Le geste : la main descend le manche avec la basse, La m7, Sol m7, Fa maj7, puis Mi m7b5. La note du mode, c'est le Sib, la seconde mineure : sur le La m7 il retombe d'une case sur le La, sur le Sol m7 et le Mi m7b5 la mélodie s'y pose. Ses voisines : La éolien (Sib devient Si), La locrien (Mi devient Mib). Pour improviser : La phrygien, en laissant le Sib retomber sur le La.",
 [("Am7","5-x-5-5-5-x",-1,7,10),("Gm7","3-x-3-3-3-x",-1,7,10),("Fmaj7","1-x-2-2-1-x",0,7,9),("Em7b5","x-7-8-7-8-x",6,3,10)],
 ['.5 A4 .5|1 C5 .5|1.5 E5 .5|2 A#4 .75|2.75 A4 1.5 v|4.5 C5 .5|5 D5 .5|5.5 C5 .5|6 E5 1.5','.5 G4 .5|1 D5 .5|1.5 F5 .5|2 A#4 2 v|4.5 C5 .5|5 D5 .5|5.5 F5 .5|6 D5 1.5',
  '.5 A4 .5|1 C5 .5|1.5 F5 .5|2 E5 1.5 v|4 D5 .5|4.5 C5 .5|5 A#4 .5|5.5 A4 2 v','.5 D5 .5|1 E5 .5|1.5 G5 .5|2 A#5 1.5 v|4 G5 .5|4.5 E5 .5|5 A#4 2.5 v'],
 ['0 E5 .5|.5 C5 .5|1 A#4 .5|1.5 A4 1.5 v|3.5 C5 .5|4 E5 .5|4.5 F5 .5|5 E5 2 v','.5 A#5 .5|1 G5 .5|1.5 F5 .5|2 D5 1.5 v|4 F5 .5|4.5 G5 .5|5 A#5 2 v',
  '.5 C5 .5|1 E5 .5|1.5 G5 .5|2 A5 1|3 A#5 .5|3.5 A5 1.5 v|5.5 G5 .5|6 E5 1.5','.5 G5 .5|1 E5 .5|1.5 D5 .5|2 A#4 1.5 v|4 D5 .5|4.5 E5 .5|5 A#5 2.5 v'],
 "nouvelle : échelle des modes, La phrygien en nylon, à côté de la version Metal ; le Sib retombe sur le La (Funk)","nouvelle, modèle de La dorien v1795 ; la version Metal reste")
s=faire(s,1810,"fk-echelle-locrien","loc","A:6","Échelle des modes 7/7 · La locrien, version nylon — Mib, la quinte diminuée",
 "Le geste : la main descend le manche avec la basse, La m7b5, Sol m7, Fa 7, puis Mib maj7. La note du mode, c'est le Mib, la quinte diminuée : la mélodie s'y pose sur le La m7b5 et sur le Fa 7, puis la basse le prend sous le Mib maj7. Sa voisine : La phrygien (Mib redevient Mi). Pour improviser : La locrien, en appuyant sur le Mib.",
 [("Am7b5","5-x-5-5-4-x",-1,3,10),("Gm7","3-x-3-3-3-x",-1,7,10),("F7","1-x-1-2-1-x",9,7,10),("Ebmaj7","x-6-8-7-8-x",-5,7,9)],
 ['.5 A4 .5|1 C5 .5|1.5 D5 .5|2 D#5 2 v|4.5 F5 .5|5 D#5 .5|5.5 C5 .5|6 D#5 1.5','.5 D5 .5|1 D#5 .5|1.5 F5 .5|2 D5 1.5 v|4 C5 .5|4.5 D5 .5|5 A#4 2.5 v',
  '.5 A4 .5|1 C5 .5|1.5 F5 .5|2 D#5 2 v|4.5 D5 .5|5 C5 .5|5.5 D5 .5|6 D#5 1.5','.5 D5 .5|1 F5 .5|1.5 G5 .5|2 A#5 1.5 v|4 G5 .5|4.5 F5 .5|5 G5 2.5 v'],
 ['0 G5 .5|.5 F5 .5|1 C5 .5|1.5 D#5 1.5 v|3.5 F5 .5|4 G5 .5|4.5 F5 .5|5 D#5 2 v','.5 G5 .5|1 F5 .5|1.5 D5 .5|2 A#4 1.5 v|4 D5 .5|4.5 F5 .5|5 G5 2 v',
  '.5 C5 .5|1 D#5 .5|1.5 F5 .5|2 A5 1|3 G5 .5|3.5 D#5 1.5 v|5.5 F5 .5|6 C5 1.5','.5 A#5 .5|1 G5 .5|1.5 F5 .5|2 D5 1|3 F5 .5|3.5 G5 .5|4 F5 .5|4.5 C5 .5|5 D5 2.5 v'],
 "nouvelle : échelle des modes, La locrien en nylon, à côté de la version Metal ; la mélodie se pose sur le Mib (Funk)","nouvelle, modèle de La dorien v1795 ; la version Metal reste")
s=s.replace('>v1810 · 22/12</div>','>v1810 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
