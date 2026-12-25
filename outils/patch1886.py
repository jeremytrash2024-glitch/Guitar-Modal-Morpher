# python3 outils/patch1886.py [base v1885] — v1886 : « La majeure harmonique » (Cinéma), Phrase, Solo et basse écrits (Jérémy). Accords, doigtés, tempo, groove et rythmique inchangés.
# 1er tour : la mélodie se pose sur le doigt qui bouge, corde de Sol (Do#, Si, Do#, Ré). 2e tour : sur le Mi qui ne bouge pas. Partout le Fa qui soupire sur Mi, et la seconde augmentée Sol# → Fa.
import sys; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:5.5, basseSortieDb:7.8, soloDb:3.5, phraseDb:0.8'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
T1=['1 E5 1.5|2.5 F5 .5|3 E5 1|4 C#5 3 v','1 G#5 1|2 F5 .5|2.5 E5 1|3.5 D5 .5|4 B4 3 v','.5 A4 .5|1 B4 1|2 E5 1|3 D5 .5|3.5 C#5 3.5 v','1 E5 1|2 F5 .5|2.5 E5 .5|3 G#5 1.5|4.5 E5 .5|5 D5 2.5 v']
T2=['0 C#5 1.5|1.5 E5 .5|2 G#5 1.5|3.5 F5 .5|4 E5 3 v','.5 B4 1|1.5 D5 .5|2 F5 .5|2.5 G#5 1|3.5 E5 3.5 v','1 A5 .5|1.5 C#6 2 v|3.5 A5 .5|4 F5 .5|4.5 E5 2.5 v','1 G#4 .5|1.5 B4 .5|2 D5 1|3 F5 .5|3.5 E5 3 v']
ph=[list(zip('sgsg',map(L,T1))),list(zip('gsgs',map(L,T2)))]
A=[("Amaj7","5-x-6-6-5-x",[[0,0,2.5],[2.5,7,1.25],[4,0,1.5],[5.5,12,.5],[6,7,1],[7,0,.9]],
    [[0,0,1.25],[1.5,7,.5],[2,12,1],[3.5,11,.5],[4,0,1],[5,4,.5],[5.5,7,.5],[6,12,1],[7.5,0,.5]]),
   ("E7b9/G#","4-x-3-4-5-x",[[0,0,2.5],[2.5,3,1.25],[4,0,2],[6,3,1],[7,0,.9]],
    [[0,0,1.25],[1.5,3,.5],[2,8,1],[3,6,.5],[3.5,3,.5],[4,0,1.25],[5.5,3,.5],[6,0,1],[7.5,-4,.5]]),
   ("Fmaj7#5","x-x-3-6-5-5",[[0,0,2.5],[2.5,8,1.25],[4,0,2],[6,4,1],[7,0,.9]],
    [[0,0,1],[1,8,.5],[2,12,1],[3.5,11,.5],[4,8,1],[5.5,4,.5],[6,0,1],[7.5,0,.5]]),
   ("E7","x-7-6-7-5-x",[[0,0,2.5],[2.5,7,1.25],[4,0,1.5],[5.5,10,.5],[6,7,1],[7,4,.9]],
    [[0,0,1.5],[2,7,1],[3,10,.5],[3.5,12,.5],[4,0,1],[5.5,10,.5],[6,7,1],[7.5,4,.5]])]
ent='lecons:{harmonique:3, immobile:2, basses:2, cadences:1}, basseSon:"fingerReel", basseHauteurReelle:true, feel:"droit", fondamentale:"nom", root:"A", scale:"A:harmonicMajor:0", voix:"guitar", nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", '+NIV+','
g=grille("cin-la-majeur-harmonique",ent,"La majeure harmonique — la jumelle, un seul Do devient Do#",72,"atmos",
 "Le geste : la main reste entre les cases 3 et 7, et le Mi, case 5 sur la corde de Si, ne bouge jamais. La basse descend La, Sol#, saute à Fa, puis Mi. Au premier tour, la mélodie suit le doigt de la corde de Sol : Do#, Si, Do#, Ré ; au deuxième, elle revient toujours au Mi. Pour improviser : La majeure harmonique partout. Fais frotter le Fa, puis laisse-le tomber sur le Mi.",
 [(n,v,"A:harmonicMajor:0",8,'',(b1,b2)) for n,v,b1,b2 in A],ph)
s=poser(s,"cin-la-majeur-harmonique",g,"Phrase, Solo et basse écrits (Jérémy)","la majeure harmonique — sax et guitare claire se répondent ; la mélodie suit le doigt, puis le Mi qui ne bouge pas (Cinéma)",1886)
s=s.replace('>v1886 · 22/12</div>','>v1886 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
