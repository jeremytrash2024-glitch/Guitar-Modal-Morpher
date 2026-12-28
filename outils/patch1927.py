# python3 outils/patch1927.py [base v1926] — v1927 : La mixolydien b6 réécrite, « deux formes qui glissent » (prog-echmel-mixo-b6, Progressif 7/8 ♩ 126). Jérémy : « c'est vilain : réécrire » ; trois idées (planche et MP3) ; son choix : B.
# Le La à vide tient tout du long ; au-dessus, une forme mineure monte de deux cases (Ré m → Mi m), une forme majeure en descend de deux (La → Sol). À la fin, le Fa (La aug) tombe sur le Mi. Arpèges liés (progArp7).
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:1.5, basseDb:-11.5, basseHarmoniques:-12, soloDb:-6, phraseDb:12.3'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(a[3:]).replace('v','vib').replace('G','glissé')] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
# basse : pédale de La ; 1er tour elle tient, 2e tour elle court en croches ; a et h = les couleurs de l'accord au-dessus du La
def B1(a,h,fin=0): return [[0,0,1.5],[1.5,12,.5],[2,0,1],[3,a,.5],[3.5,0,1.5],[5,12,.5],[5.5,h,1],[6.5,fin,.5]]
def B2(a,h): return [[0,0,.5],[.5,12,.5],[1,0,.5],[1.5,a,.5],[2,0,1],[3,h,.5],[3.5,0,.5],[4,12,.5],[4.5,0,.5],[5,a,.5],[5.5,h,.5],[6,12,.5],[6.5,-2,.5]]
S="A:melodicMinor:4"
L=[("A","x-0-7-6-5-x",B1(7,7),B2(7,4),
    '0 C#5 3 v|3.5 D5 .5|4 E5 .5|4.5 A5 2.5 v','0 A4 .5|.5 C#5 .5|1 E5 1 v|2 F5 .5|2.5 E5 .5|3 C#5 .5|'+run(3.5,'A4 C#5 E5 A5')+'|4.5 C#6 2.5 G v'),
   ("Dm/A","x-0-7-7-6-x",B1(8,8),B2(5,8),
    '0 A5 .5|.5 G5 .5|1 F5 2.5 v|3.5 E5 .5|4 D5 .5|4.5 F5 2.5 v','0 D6 1.5 v|1.5 C#6 .25|1.75 B5 .25|2 A5 .5|2.5 F5 .5|3 D5 .5|3.5 F5 .5|4 A5 .5|4.5 D6 2.5 v'),
   ("Em/A","x-0-9-9-8-x",B1(7,10),B2(7,10),
    '0 G5 .5|.5 B5 .5|1 E6 2 G v|3 D6 .5|3.5 B5 .5|4 G5 .5|4.5 B5 2.5 v',run(0,'E5 G5 B5 D6')+'|1 E6 2 v|3 D6 .5|3.5 B5 .5|4 D6 .5|4.5 G5 2.5 v'),
   ("Dm/A","x-0-7-7-6-x",B1(8,8),B2(5,8),
    '0 A5 .5|.5 F5 .5|1 D5 .5|1.5 F5 .5|2 A5 1.5 v|3.5 D6 .5|4 F6 .5|4.5 D6 2.5 v','0 F5 .5|.5 A5 .5|1 D6 1 v|'+run(2,'F6 E6 D6 C#6')+'|3 D6 .5|3.5 A5 1|4.5 F5 2.5 v'),
   ("G/A","x-0-5-4-3-x",B1(10,10),B2(10,5),
    '0 B5 3 v|3.5 A5 .5|4 G5 .5|4.5 D5 2.5 v','0 G5 .5|.5 B5 .5|1 D6 2 v|3 B5 .5|3.5 A5 .25|3.75 G5 .25|4 D5 .5|4.5 G5 2.5 v'),
   ("A","x-0-7-6-5-x",B1(7,7),B2(7,4),
    '0 E5 .5|.5 A5 .5|1 C#6 2.5 v|3.5 B5 .5|4 A5 .5|4.5 E5 2.5 v','0 A5 .5|.5 C#6 .5|1 E6 2 G v|3 D6 .5|3.5 C#6 .5|4 B5 .5|4.5 A5 2.5 v'),
   ("Aaug","x-0-7-6-6-x",B1(8,8),B2(8,4),
    '0 F5 3 v|3.5 A5 .5|4 C#6 .5|4.5 F6 2.5 v','0 F5 .5|.5 A5 .5|1 C#6 .5|1.5 F6 1.5 v|'+run(3,'E6 D6 C#6 B5')+'|4 A5 .5|4.5 C#6 2.5 v'),
   ("A","x-0-7-6-5-x",B1(7,7,4),B2(7,4),
    '0 E6 3 v|3.5 C#6 .5|4 A5 .5|4.5 E5 2.5 v','0 E6 .5|.5 F6 .5|1 G6 .5|1.5 E6 1.5 v|'+run(3,'D6 C#6 B5 A5')+'|4 B5 .5|4.5 C#6 2.5 v')]
O=grille("prog-echmel-mixo-b6",'lecons:{melodique:3, immobile:3, metrique:2, modal:2, voicings:1}, root:"A", sig:3.5, scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseSon:"rudess", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1927 : réécrite */'%(S,NIV),
 "La mixolydien b6 — deux formes qui glissent (Échelle mélodique 4/7)",126,"progArp7",
 "Le geste : le La à vide tient tout du long. Au-dessus, la forme de Ré m monte de deux cases et devient Mi m ; la forme de La en descend de deux et devient Sol. Trois doigts, toujours en arpèges, sept croches par mesure. Pour improviser : La mixolydien b6 partout (La Si Do# Ré Mi Fa Sol). Pose-toi sur le Fa, surtout sur La aug, puis laisse-le tomber sur le Mi.",
 [(n,v,S,7,'',(b1,b2)) for n,v,b1,b2,_,_ in L],[list(zip('ssggssgg',[P(x[4]) for x in L])),list(zip('ggssggss',[P(x[5]) for x in L]))])
i=s.index('{id:"prog-echmel-mixo-b6"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["prog-echmel-mixo-b6","v1927 : La mixolydien b6 réécrite — deux formes qui glissent (Progressif)"],   // v1927\n')
s,n=re.subn(r'\n\["prog-echmel-mixo-b6","v\d+"\],','',s); assert n==1
s,n=re.subn(r'\n"prog-echmel-mixo-b6":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="prog-echmel-mixo-b6 ','const REFAITES="')
s=rep(s,'>v1926 · 27/12</div>','>v1927 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
