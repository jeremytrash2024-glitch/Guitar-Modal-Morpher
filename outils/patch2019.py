# python3 outils/patch2019.py [base v2018] — v2019 : la dernière Funk et trois guitaristes réécrites, même recette que la v2018 (Jérémy, sur ses quatre Funk : « Elles sont toute bien » ; elles sortent de « À écouter »).
# L Funk-rock en Mi : une seule forme de neuvième glisse, cases 7 10 12 7 5 3 2 7. A Vamp sale, passée de Mi en Do (trop proche de L et du Groove funk en Mi) : corde de Si, Mib ou Ré, rien d'autre.
# B Ré dorien qui respire : Sol 13 puis Sol m7, le Si devient Sib, puis la basse monte la corde de Mi grave, cases 3 6 8 10. C Une triade, cinq basses : la triade de Ré ne quitte pas la case 7, seul le doigt de la basse bouge ; plus de corde à vide.
import sys,re,json,os; sys.path.insert(0,'outils')
import patch2018 as R_
from recette import *
R_.BS=json.load(open('outils/basses2019.json')) if os.path.exists('outils/basses2019.json') else {}
G={}
G["fk-rock-e"]=dict(nom="Funk-rock en Mi — une seule forme qui glisse",t=96,root="E",K="E:4",lec="dominantes:3, voicings:2",o1="sggsgssg",o2="gssgsggs",
 desc="Le geste : une seule forme, le Mi 9, et la main qui glisse. Elle monte aux cases 10 puis 12, revient en 7, puis descend en 5, 3 et 2 : Mi, Sol, La, Mi, Ré, Do, Si, Mi. Les doigts ne changent jamais. Pour improviser : le mode mixolydien de chaque accord. Le plus simple : trouve une phrase sur Mi 9, et fais-la glisser avec la main.",
 A=[("E9","x-7-6-7-7-x",8,"E:4",28,0,7,10,2,"0 B4 .5|.5 D5 .25|.75 E5 .5|1.5 G#5 2 v|4 F#5 .5|4.5 E5 .5|5 D5 .5|5.5 B4 2 v","0 E5 .25|.25 F#5 .25|.5 G#5 .5|1 B5 .5|1.5 D6 2 v|4 C#6 .5|4.5 B5 .5|5 G#5 .5|5.5 F#5 2 v"),
  ("G9","x-10-9-10-10-x",4,"G:4",31,0,4,7,4,".5 D5 .5|1 F5 .5|1.5 B5 2 v","0 A5 .5|.5 G5 .5|1 F5 .5|1.5 D5 2 v"),
  ("A9","x-12-11-12-12-x",4,"A:4",33,0,4,-5,-3,".5 E5 .5|1 G5 .5|1.5 C#6 2 v","0 B4 .5|.5 C#5 .5|1 E5 .5|1.5 G5 2 v"),
  ("E9","x-7-6-7-7-x",8,"E:4",28,0,7,10,9,"0 D5 .5|.75 E5 .25|1 F#5 .5|1.5 B4 2 v|4 D5 .5|4.5 E5 .5|5 G#5 .5|5.5 F#5 2 v","0 B5 .5|.5 C#6 .5|1 D6 .5|1.5 B5 2 v|4 G#5 .25|4.25 A5 .25|4.5 B5 .5|5 D6 .5|5.5 E6 2 v"),
  ("D9","x-5-4-5-5-x",4,"D:4",38,0,-5,4,-3,"0 D6 .5|.5 C6 .5|1 A5 .5|1.5 F#5 2 v",".5 A4 .5|1 C5 .5|1.5 F#5 2 v"),
  ("C9","x-3-2-3-3-x",4,"C:4",36,0,-5,-2,-2,"0 G5 .5|.5 E5 .5|1 D5 .5|1.5 A#4 2 v","0 G5 .5|.5 A#5 .5|1 C6 .5|1.5 E6 2 v"),
  ("B9","x-2-1-2-2-x",8,"B:4",35,0,-2,4,-5,".5 B4 .5|1 C#5 .5|1.5 D#5 2 v|4 F#5 .5|4.5 D#5 .5|5 F#5 .5|5.5 A5 2 v","0 D#6 .5|.5 C#6 .5|1 A5 .5|1.5 F#5 2 v|4 A5 .5|4.5 B5 .5|5 C#6 .5|5.5 D#6 2 v"),
  ("E9","x-7-6-7-7-x",8,"E:4",28,0,7,10,7,"0 E6 .5|.5 D6 .5|1 B5 .5|1.5 G#5 .5|2 F#5 1.5 v|4 D5 .5|4.5 B4 .5|5 E5 2.4 v","0 G#5 .5|.5 F#5 .5|1 E5 .5|1.5 D5 .5|2 B4 1.5 v|4 D5 .5|4.5 F#5 .5|5 E5 2.4 v")])
G["fus-govan-vamp"]=dict(nom="Vamp sale en Do — la tierce des deux côtés",t=104,root="C",K="C:1",lec="dominantes:2, couleurs:2",o1="sgsgsgsgs",o2="gsgsgsgsg",
 desc="Le geste : regarde la corde de Si. C'est Mib case 4 ou Ré case 3, jamais autre chose. Do 7#9 a les deux tierces à la fois, Mi et Mib ; Do m7 ne garde que le Mib ; Do 9 le fait descendre sur Ré. Pour improviser : la penta mineure de Do partout, et le Mi en plus sur Do 7#9 et Do 9. Frotte Mib contre Mi, c'est tout le plaisir.",
 A=[("C7#9","x-3-2-3-4-x",8,"C:1",36,0,-5,-2,-2,"0 C5 .5|.5 D#5 .5|1 E5 .5|1.5 G5 2 v|4 A#4 .5|4.5 C5 .5|5 E5 .5|5.5 D#5 2 v","0 G5 .25|.25 A#5 .25|.5 C6 .5|1 D#6 .5|1.5 E6 2 v|4 D#6 .5|4.5 C6 .5|5 A#5 .5|5.5 G5 2 v"),
  ("Cm7","x-3-5-3-4-x",4,"C:1",36,0,-5,3,-5,".5 G5 .5|1 A#5 .5|1.5 D#6 2 v","0 G5 .5|.5 F5 .5|1 D#5 .5|1.5 C5 2 v"),
  ("F13","1-x-1-2-3-x",4,"F:4",29,0,7,10,9,"0 F5 .5|.5 D#5 .5|1 C5 .5|1.5 D5 2 v","0 C6 .5|.5 A5 .5|1 C6 .5|1.5 D6 2 v"),
  ("C7#9","x-3-2-3-4-x",8,"C:1",36,0,-2,3,-2,"0 C6 .5|.75 A#5 .25|1 G5 .5|1.5 D#5 .5|2 E5 1.5 v|4 G5 .5|4.5 A#5 .5|5 C6 .5|5.5 D#6 2 v","0 A#4 .5|.5 C5 .5|1 D#5 .5|1.5 E5 2 v|4 G5 .5|4.5 E5 .5|5 D#5 .5|5.5 C5 2 v"),
  ("C9","x-3-2-3-3-x",4,"C:4",36,0,4,-5,-5,"0 E5 .5|.5 G5 .5|1 E5 .5|1.5 D5 2 v",".5 C6 .5|1 A#5 .5|1.5 D6 2 v"),
  ("F13","1-x-1-2-3-x",4,"F:4",29,0,7,5,4,"0 D6 .5|.5 C6 .5|1 A5 .5|1.5 F5 2 v",".5 C5 .5|1 D#5 .5|1.5 A5 2 v"),
  ("Gm7","3-x-3-3-3-x",4,"G:1",31,0,3,7,3,"0 A#4 .5|.5 C5 .5|1 D5 .5|1.5 F5 2 v","0 A#5 .5|.5 A5 .5|1 G5 .5|1.5 D5 2 v"),
  ("G7#5","3-x-3-4-4-x",4,"G:harmonicMinor:4",31,0,4,10,4,"0 G5 .5|.5 B5 .5|1 D6 .5|1.5 D#6 2 v","0 F5 .5|.5 D5 .5|1 B4 .5|1.5 D#5 2 v"),
  ("C7#9","x-3-2-3-4-x",8,"C:1",36,0,-5,-2,-2,"0 D#5 .5|.5 C5 .5|1 A#4 .5|1.5 C5 .5|2 E5 1.5 v|4 D#5 .5|4.5 D5 .5|5 C5 2.4 v","0 D#6 .5|.5 D6 .5|1 C6 .5|1.5 A#5 .5|2 G5 1.5 v|4 F5 .5|4.5 D#5 .5|5 C5 2.4 v")])
G["fus-govan-dorien-re"]=dict(nom="Ré dorien qui respire — le Si, puis le Sib",t=100,root="D",K="D:1",lec="modal:3, basses:1",o1="gssgsgssg",o2="sggsgsggs",
 desc="Le geste : Ré m9 et Sol 13, tout est clair. Puis un seul changement de couleur : sur la corde de Sol, le Si case 4 recule en Sib case 3, et Sol 13 devient Sol m7. De là, la basse grimpe la corde grave, cases 3, 6, 8, 10, jusqu'au Ré m7 du haut. Pour improviser : Ré dorien, puis Ré éolien dès le Sol m7. Une seule note change, le Si devient Sib.",
 A=[("Dm9","x-5-3-5-5-x",8,"D:1",38,0,-5,3,-5,"0 A5 .5|.5 C6 .5|1 B5 .5|1.5 A5 2 v|4 F5 .5|4.5 G5 .5|5 A5 .5|5.5 E5 2 v","0 D5 .5|.5 E5 .5|1 F5 .5|1.5 A5 2 v|4 G5 .5|4.5 F5 .5|5 D5 .5|5.5 C5 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,-2,4,4,".5 D5 .5|1 C5 .5|1.5 B4 2 v","0 D6 .5|.5 C6 .5|1 D6 .5|1.5 B5 2 v"),
  ("Am7","5-x-5-5-5-x",4,"A:5",33,0,3,-2,3,"0 C5 .5|.5 D5 .5|1 E5 .5|1.5 G5 2 v","0 A5 .5|.5 B5 .5|1 C6 .5|1.5 E6 2 v"),
  ("Dm9","x-5-3-5-5-x",8,"D:1",38,0,-2,-5,-5,".5 D6 .5|1 C6 .5|1.5 A5 2 v|4 B5 .5|4.5 A5 .5|5 G5 .5|5.5 F5 2 v","0 A4 .5|.5 C5 .5|1 D5 .5|1.5 F5 2 v|4 E5 .5|4.5 F5 .5|5 G5 .5|5.5 A5 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,4,-2,-2,"0 G5 .5|.5 F5 .5|1 D5 .5|1.5 B4 2 v",".5 G5 .5|1 A5 .5|1.5 B5 2 v"),
  ("Gm7","3-x-3-3-3-x",4,"G:1",31,0,3,-2,2,"0 G5 .5|.5 F5 .5|1 D5 .5|1.5 A#4 2 v",".5 G4 .5|1 A4 .5|1.5 A#4 2 v"),
  ("Bbmaj7","6-x-7-7-6-x",4,"A#:3",34,0,-5,4,4,"0 D5 .5|.5 E5 .5|1 F5 .5|1.5 A5 2 v","0 F5 .5|.5 A5 .5|1 C6 .5|1.5 D6 2 v"),
  ("C6","8-x-7-9-8-x",4,"C:4",36,0,-5,4,4,"0 G5 .5|.5 F5 .5|1 E5 .5|1.5 G5 2 v","0 E6 .5|.5 D6 .5|1 C6 .5|1.5 G5 2 v"),
  ("Dm7","10-x-10-10-10-x",8,"D:5",38,0,-5,-2,-2,"0 A5 .5|.5 A#5 .5|1 A5 .5|1.5 F5 .5|2 D5 1.5 v|4 E5 .5|4.5 F5 .5|5 A5 2.4 v","0 F5 .5|.5 E5 .5|1 D5 .5|1.5 C5 .5|2 A4 1.5 v|4 C5 .5|4.5 E5 .5|5 D5 2.4 v")])
G["fus-miller-triade"]=dict(nom="Une triade, cinq basses — dans la langue de Martin Miller",t=96,root="D",K="D:0",lec="immobile:2, modal:2, basses:2",o1="sgsgsgs",o2="gsgsgsg",
 desc="Le geste : la triade de Ré est couchée case 7, cordes de Ré, Sol et Si. Elle ne bouge jamais. Un seul autre doigt voyage pour la basse : Ré, Do, Sol, Si, Mi. Les mêmes trois notes changent de sens à chaque fois. Pour improviser : Ré majeur partout ; sur Ré/Do, le Do# devient Do. Pose-toi sur La, Ré ou Fa# : ils marchent sur tous les accords.",
 A=[("D","x-5-7-7-7-x",8,"D:0",38,0,-5,4,-3,"0 A4 .5|.5 B4 .5|1 D5 .5|1.5 F#5 2 v|4 E5 .5|4.5 D5 .5|5 B4 .5|5.5 A4 2 v","0 F#5 .5|.5 A5 .5|1 B5 .5|1.5 D6 2 v|4 C#6 .5|4.5 B5 .5|5 C#6 .5|5.5 A5 2 v"),
  ("D/C","8-x-7-7-7-x",8,"C:3",36,0,-5,4,-3,"0 D5 .5|.5 E5 .5|1 F#5 .5|1.5 A5 2 v|4 C6 .5|4.5 B5 .5|5 G5 .5|5.5 F#5 2 v",".5 G5 .5|1 E5 .5|1.5 F#5 2 v|4 A5 .5|4.5 G5 .5|5 E5 .5|5.5 D5 2 v"),
  ("D/G","x-10-7-7-7-x",8,"G:3",43,-12,-5,-8,-10,"0 B4 .5|.5 C#5 .5|1 E5 .5|1.5 D5 2 v|4 F#5 .5|4.5 E5 .5|5 G5 .5|5.5 A5 2 v","0 B5 .5|.5 A5 .5|1 G5 .5|1.5 F#5 2 v|4 G5 .5|4.5 A5 .5|5 C#6 .5|5.5 D6 2 v"),
  ("Bm7","7-x-7-7-7-x",8,"B:5",35,0,3,-2,-5,"0 D6 .5|.75 C#6 .25|1 B5 .5|1.5 A5 2 v|4 F#5 .5|4.5 A5 .5|5 B5 .5|5.5 D6 2 v","0 F#5 .5|.5 E5 .5|1 C#5 .5|1.5 B4 2 v|4 D5 .5|4.5 E5 .5|5 F#5 .5|5.5 A5 2 v"),
  ("D/E","x-7-7-7-7-x",8,"E:1",40,-12,-5,-2,-10,"0 E5 .5|.5 F#5 .5|1 G5 .5|1.5 F#5 2 v|4 B4 .5|4.5 D5 .5|5 E5 .5|5.5 A5 2 v","0 A5 .5|.5 B5 .5|1 D6 .5|1.5 E6 2 v|4 D6 .5|4.5 B5 .5|5 G5 .5|5.5 A5 2 v"),
  ("D/G","x-10-7-7-7-x",4,"G:3",43,-12,-5,-8,-8,".5 B5 .5|1 A5 .5|1.5 F#5 2 v","0 G5 .5|.5 F#5 .5|1 E5 .5|1.5 D5 2 v"),
  ("D/C","8-x-7-7-7-x",4,"C:3",36,0,-5,4,4,"0 G5 .5|.5 E5 .5|1 C5 .5|1.5 D5 2 v","0 C6 .5|.5 B5 .5|1 G5 .5|1.5 A5 2 v")])
R_.G=G
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
    for ID in G:
        i=s.index('{id:"%s"'%ID); t=R_.texte(ID).replace('v2018 : réécrite','v2019 : réécrite')
        if ID=="fus-miller-triade": t=t.replace('fondamentale:"nom", ','',1)   # la basse est celle du doigté, pas le Ré du nom
        s=s[:i]+t+s[fin_grille(s,i):]; s,n=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); s,m=re.subn(r'\["%s","(?:v\d|remix)[^"]*"\],? ?'%ID,'',s); print(ID,sum(c[2] for c in G[ID]['A']),'temps,',len(G[ID]['desc']),'signes, volumes auto',n,'nouveautés',m)
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n'+''.join('["%s","v2019 : %s (réécrite)"],   // v2019\n'%(x,G[x]['nom']) for x in G))
    a=s.index('const REFAITES="')+16; b=s.index('"',a); V="fk-hendrix fk-fusion-alt fk-col-dim7 fk-col-mmaj7".split(); L=[x for x in s[a:b].split() if x not in V and x not in G]; s=s[:a]+' '.join(list(G)+L)+s[b:]; print('À écouter :',len(L)+len(G))
    s=rep(s,'>v2018 · 02/01</div>','>v2019 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
