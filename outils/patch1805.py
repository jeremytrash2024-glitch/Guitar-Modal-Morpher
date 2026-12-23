# python3 outils/patch1805.py [base v1804] — Échelle des modes : La lydien (v1805), La ionien (v1806), La mixolydien (v1807), sur le modèle de La dorien (v1795) : même son, même tempo, même ouverture ; la mélodie se pose sur la note du mode
import sys; sys.path.insert(0,'outils')
from recette import *
NIV={"lyd":"2.9,12.6,6.4,0.9,0.4","ion":"-4.6,12.6,16,1.0,0.9","mix":"-5.6,12.6,5.8,1.8,0.4"}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def faire(s,v,id,cle,mode,nom,desc,acc,T1,T2,nouv):
    g=grille(id,entete('nappe:"rhodes", basseSon:"fingerReel", lecons:{modal:3, voicings:2, basses:1}, root:"A", scale:"%s",'%mode,NIV[cle].split(',')),nom,100,"funkFusion",desc,
      [(n,d,mode,8,'',basse(8,app,q=q,h=h)) for n,d,app,q,h in acc],[list(zip("sgsg",map(L,T1))),list(zip("gsgs",map(L,T2)))])
    return poser(s,id,g,"réécrite, coups nets, modèle de La dorien v1795",nouv,v)
s=faire(s,1805,"cin-echelle-lydien","lyd","A:3","Échelle des modes 1/7 · La lydien — Ré#, la quarte augmentée",
 "Le geste : la main descend le manche avec la basse, La maj7, Sol# m7, Fa# m7, puis Mi maj7. La note du mode, c'est le Ré#, la quarte augmentée : sur le La maj7 elle pousse vers le Mi, sur les trois autres accords la mélodie s'y pose. Sa voisine : La ionien (Ré# redevient Ré). Pour improviser : La lydien, en appuyant sur le Ré#.",
 [("Amaj7","5-x-6-6-5-x",-2,7,9),("G#m7","4-x-4-4-4-x",-1,7,10),("F#m7","2-x-2-2-2-x",-1,7,10),("Emaj7","x-7-9-8-9-x",4,7,9)],
 ['.5 A4 .5|1 C#5 .5|1.5 E5 .5|2 D#5 .75|2.75 E5 1.5 v|4.5 F#5 .5|5 D#5 .5|5.5 C#5 .5|6 E5 1.5','.5 B4 .5|1 C#5 .5|1.5 F#5 .5|2 D#5 2 v|4.5 C#5 .5|5 B4 .5|5.5 C#5 .5|6 D#5 1.5',
  '.5 A4 .5|1 B4 .5|1.5 C#5 .5|2 D#5 2 v|4.5 E5 .5|5 F#5 .5|5.5 E5 .5|6 C#5 1.5','.5 B4 .5|1 D#5 .5|1.5 F#5 .5|2 G#5 1.5 v|3.5 F#5 .5|4 E5 .5|4.5 F#5 .5|5 D#5 2.5 v'],
 ['0 G#5 .5|.5 F#5 .5|1 D#5 .5|1.5 E5 1.5 v|3.5 C#5 .5|4 D#5 .5|4.5 E5 .5|5 G#5 2 v','.5 F#5 .5|1 G#5 .5|1.5 F#5 .5|2 D#5 1.5 v|4 C#5 .5|4.5 D#5 .5|5 B4 2 v',
  '.5 C#5 .5|1 E5 .5|1.5 F#5 .5|2 D#5 1|3 E5 .5|3.5 F#5 .5|4 A5 1|5 G#5 .5|5.5 D#5 2 v','.5 G#5 .5|1 F#5 .5|1.5 E5 .5|2 D#5 1|3 C#5 .5|3.5 D#5 .5|4 F#5 .5|4.5 G#5 .5|5 D#5 2.5 v'],
 "échelle des modes, La lydien — même son que La dorien ; la mélodie se pose sur le Ré#")
s=faire(s,1806,"bea-echelle-ionien","ion","A:0","Échelle des modes 2/7 · La ionien (majeur) — Sol# et Ré, la septième majeure et la quarte juste",
 "Le geste : la main descend le manche avec la basse, La maj7, Sol# m7b5, Fa# m7, puis Mi 7. Les notes du mode, ce sont le Sol#, la septième majeure, et le Ré, la quarte juste : la mélodie se pose sur l'une, puis sur l'autre. Ses voisines : La lydien (Ré devient Ré#), La mixolydien (Sol# devient Sol). Pour improviser : La majeur ; sur le Mi 7, le Sol# remonte au La.",
 [("Amaj7","5-x-6-6-5-x",-2,7,9),("G#m7b5","4-x-4-4-3-x",-1,3,10),("F#m7","2-x-2-2-2-x",-1,7,10),("E7","x-7-9-7-9-x",4,7,10)],
 ['.5 A4 .5|1 C#5 .5|1.5 E5 .5|2 G#5 2 v|4.5 F#5 .5|5 E5 .5|5.5 C#5 .5|6 E5 1.5','.5 B4 .5|1 C#5 .5|1.5 F#5 .5|2 D5 2 v|4.5 E5 .5|5 F#5 .5|5.5 E5 .5|6 D5 1.5',
  '.5 C#5 .5|1 E5 .5|1.5 F#5 .5|2 G#5 1.5 v|4 A5 .5|4.5 F#5 .5|5 E5 .5|5.5 C#5 2 v','.5 B4 .5|1 E5 .5|1.5 F#5 .5|2 D5 1.5 v|4 E5 .5|4.5 F#5 .5|5 G#5 2.5 v'],
 ['0 E5 .5|.5 F#5 .5|1 A5 .5|1.5 G#5 1.5 v|3.5 E5 .5|4 D5 .5|4.5 C#5 .5|5 E5 2 v','.5 F#5 .5|1 E5 .5|1.5 C#5 .5|2 D5 1.5 v|4 B4 .5|4.5 C#5 .5|5 D5 2 v',
  '.5 A4 .5|1 C#5 .5|1.5 E5 .5|2 F#5 1|3 A5 .5|3.5 G#5 1.5 v|5.5 E5 .5|6 C#5 1.5','.5 G#5 .5|1 F#5 .5|1.5 E5 .5|2 D5 1|3 C#5 .5|3.5 D5 .5|4 E5 .5|4.5 F#5 .5|5 G#5 2.5 v'],
 "échelle des modes, La ionien — même son que La dorien ; la mélodie se pose sur le Sol#, puis sur le Ré")
s=faire(s,1807,"rock-echelle-mixolydien","mix","A:4","Échelle des modes 3/7 · La mixolydien — Sol, la septième mineure",
 "Le geste : la main descend le manche avec la basse, La 7, Sol maj7, Fa# m7, puis Mi m7. La note du mode, c'est le Sol, la septième mineure : la mélodie s'y pose sur le La 7 et sur le Mi m7 ; entre les deux, la basse le joue sous le Sol maj7. Ses voisines : La ionien (Sol devient Sol#), La dorien (Do# devient Do). Pour improviser : La mixolydien, en appuyant sur le Sol.",
 [("A7","5-x-5-6-5-x",-1,7,10),("Gmaj7","3-x-4-4-3-x",-2,7,9),("F#m7","2-x-2-2-2-x",-1,7,10),("Em7","x-7-9-7-8-x",4,7,10)],
 ['.5 A4 .5|1 C#5 .5|1.5 E5 .5|2 G5 2 v|4.5 F#5 .5|5 E5 .5|5.5 C#5 .5|6 E5 1.5','.5 D5 .5|1 E5 .5|1.5 F#5 .5|2 B5 1.5 v|4 A5 .5|4.5 F#5 .5|5 E5 .5|5.5 D5 2 v',
  '.5 A4 .5|1 B4 .5|1.5 E5 .5|2 C#5 2 v|4.5 E5 .5|5 F#5 .5|5.5 E5 .5|6 C#5 1.5','.5 B4 .5|1 D5 .5|1.5 E5 .5|2 G5 1.5 v|4 A5 .5|4.5 E5 .5|5 G5 2.5 v'],
 ['0 A5 .5|.5 G5 1.5 v|2 E5 .5|2.5 F#5 .5|3 G5 .5|3.5 E5 .5|4 C#5 1|5 B4 .5|5.5 A4 2 v','.5 B4 .5|1 D5 .5|1.5 E5 .5|2 F#5 1.5 v|4 D5 .5|4.5 E5 .5|5 B4 2 v',
  '0 C#5 .5|.5 E5 .5|1 F#5 .5|1.5 A5 .5|2 E5 1.5 v|4 C#5 .5|4.5 B4 .5|5 A4 .5|5.5 C#5 2 v','.5 E5 .5|1 D5 .5|1.5 B4 .5|2 D5 1|3 E5 .5|3.5 G5 1.5 v|5.5 A5 .5|6 G5 1.5 v'],
 "échelle des modes, La mixolydien — même son que La dorien ; la mélodie se pose sur le Sol")
s=s.replace('>v1807 · 22/12</div>','>v1807 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
