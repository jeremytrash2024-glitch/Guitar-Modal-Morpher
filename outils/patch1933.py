# python3 outils/patch1933.py [base v1932] — v1933 : La altéré, deux grilles jazz qui se résolvent sur Ré mineur. Trois idées (planche et MP3) ; Jérémy : « A et B ».
# A « trois doigts, trois noms » remplace l'ancienne (jz-echmel-altere, swing ♩ 112) : Si♭ m6, Mi♭ 9 et La 7#5 = les mêmes trois notes aux mêmes cases (Sol Do# Fa), seule la basse change ; puis Ré m9.
# B « L'étau » : nouvelle (jz-etau, bossa ♩ 122) : sur La 7#5 le Ré s'ouvre en Do# et Mi♭, qui se referment sur le Ré.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIVA='rythmeDb:10.9, basseDb:11.5, basseHarmoniques:-12, soloDb:7.8, phraseDb:7'   # mesurés
NIVB='rythmeDb:10, basseDb:11.5, basseHarmoniques:-12, soloDb:8.8, phraseDb:5.2'
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(a[3:]).replace('v','vib').replace('G','glissé')] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
def N(*n): return [[i,x,.9] for i,x in enumerate(n)]
def W(l,i,x,y): return l[:i]+[[i,x,.5],[i+.5,y,.4]]+l[i+1:]
def R(*m): return json.dumps(list(m),separators=(',',':'))
def RR(a,b): return 'riff:%s, riff2:%s, '%(a,b)
ALT="A:melodicMinor:6"; DM="D:major:5"
D9=("Dm9","x-5-3-5-5-x",DM); Bb=("Bbm6","6-x-5-6-6-x",ALT); Eb=("Eb9","x-6-5-6-6-x",ALT); A7=("A7#5","5-x-5-6-6-x",ALT); E7=("Em7b5","x-7-8-7-8-x",DM); G7=("Gm7","3-x-3-3-3-x",DM)
A=[(D9,B("0,0,1.4 1.5,7,.5 2,10,.9 3,7,.9 4,0,1.4 5.5,3,.5 6,0,.9 7,-3,.9"),W(N(0,3,7,10,12,7,0,-3),5,10,7),
    R([[0,"h",.9],[1.5,"h",.4]],[[2.5,"h",1.2]]),R([[.5,"h",.4],[1.5,"p",1.6]],[[0,"h",.4],[2.5,"h",1.2]]),
    '0 D5 1.5 v|1.5 F5 .5|2 A5 .5|2.5 E5 2 v|5.5 F5 .5|6 E5 .5|6.5 C5 1.5 v','0 D5 1 v|1 F5 .5|1.5 A5 .5|2 C6 .5|2.5 A5 1.5 v|4.5 F5 .5|5 E5 .5|5.5 F5 .5|6 E5 1.5 v'),
   (Bb,B("0,0,1.4 1.5,7,.5 2,9,.9 3,7,.9 4,0,1.4 5.5,3,.5 6,7,.9 7,4,.9"),W(N(0,3,7,9,12,7,3,4),3,9,7),
    R([[.5,"h",.4],[1.5,"p",1.6]],[[1.5,"h",.4],[3.5,"h",.4]]),R([[0,"h",.4],[1.5,"p",1.8]],[[.5,"h",.4],[2.5,"h",.9]]),
    '.5 C5 .5|1 C#5 .5|1.5 F5 1|2.5 G5 .5|3 A#5 2 v|5.5 C6 .5|6 A#5 .5|6.5 G5 1.5 v','.5 F5 .5|1 G5 .5|1.5 F5 .5|2 D#5 .5|2.5 C#5 1.5 v|4.5 A#4 .5|5 C5 .5|5.5 C#5 .5|6 F5 1.5 v'),
   (Eb,B("0,0,1.4 1.5,7,.5 2,10,.9 3,7,.9 4,0,1.4 5.5,4,.5 6,0,.9 7,-5,.9"),W(N(0,4,7,10,7,4,0,-5),2,7,9),
    R([[0,"h",.4],[1.5,"p",2]],[[.5,"h",.4],[2.5,"h",1.2]]),R([[1.5,"p",1.6],[3.5,"h",.4]],[[1.5,"h",1.2]]),
    '0 F5 1.5 v|1.5 D#5 .5|2 C#5 .5|2.5 G5 2 v|5 F5 .5|5.5 D#5 .5|6 C#5 1.5 v','0 A#5 1 v|1 C6 .5|1.5 C#6 .5|2 D#6 1.5 v|4 C#6 .5|4.5 A#5 .5|5 G5 .5|5.5 F5 2 v'),
   (A7,B("0,0,1.4 1.5,4,.5 2,8,.9 3,10,.9 4,0,1.4 5.5,3,.5 6,4,.9 7,6,.9"),W(N(0,4,8,10,12,8,4,6),4,12,10),
    R([[1.5,"p",1.5],[3.5,"h",.4]],[[.5,"h",.4],[1.5,"p",2.2]]),R([[0,"h",.9],[1.5,"h",.4],[3,"h",.4]],[[1.5,"p",2.2]]),
    '.5 A5 .5|1 A#5 .5|1.5 C6 .5|2 C#6 2 v|4.5 A#5 .5|5 G5 .5|5.5 F5 .5|6 C#5 1|7 D#5 .5|7.5 C#5 .5','.5 F5 .5|1 G5 .5|1.5 A5 2 v|4 G5 .5|4.5 F5 .5|5 D#5 .5|5.5 C#5 1.5 v|7 D#5 .5|7.5 C#5 .5')]
com='lecons:{melodique:3, cadences:3, voicings:3, modal:1}, root:"D", scale:"D:major:5", fondamentale:"nom", '
com2='intro:1, %s echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"uprightReel", basseHauteurReelle:true, %s,   /* v1933 */'
def acc(L): return [(c[0],c[1],c[2],n,RR(r1,r2),(b1,b2)) for (c,n,b1,b2,r1,r2) in L]
OA=grille("jz-echmel-altere",com+'feel:"shuffle", '+com2%('batterieDes:2, voix:"guitar", guitare:"electric", phraseSon:"sax",',NIVA),
 "La altéré — trois doigts, trois noms (Échelle mélodique 7/7)",112,"jazz",
 "Le geste : garde trois doigts en place (corde de Ré case 5, Sol et Si case 6). Seule la basse change, et l'accord change de nom : Si♭ m6, Mi♭ 9, La 7#5. Puis tout se détend sur Ré m9. Pour improviser : La altéré sur les trois premiers noms (La Si♭ Do Do# Mi♭ Fa Sol), Ré mineur sur Ré m9. Tombe sur le Ré depuis Do# ou Mi♭.".replace("les trois premiers noms","ces trois accords"),
 acc([(x[0],8,x[1],x[2],x[3],x[4]) for x in A]),[list(zip('sgsg',[P(x[5]) for x in A])),list(zip('gsgs',[P(x[6]) for x in A]))])
def bb(q,z): return B(f"0,0,1.4 1.5,{q},.4 2,{q},1.4 3.5,0,.4 4,0,1.4 5.5,{q},.4 6,{q},1.4 7.5,{z},.4")
def bh(q,z): return B(f"0,0,1.4 1.5,{q},.4 2,{q},1.4 3.5,{z},.4")
def b2(q,h,z): return B(f"0,0,1.4 1.5,{q},.4 2,{q},.9 3,12,.4 3.5,0,.4 4,0,1.4 5.5,{q},.4 6,{q},.9 7,{h},.4 7.5,{z},.4")
def bh2(q,z): return B(f"0,0,1.4 1.5,{q},.4 2,{q},.9 3,12,.4 3.5,{z},.4")
X=[[0,"b",1.4],[0,"h",.45],[1.5,"h",.9],[2,"b",1.4],[3,"h",.45]]; Y=[[0,"b",1.4],[.5,"h",.45],[2,"b",1.4],[2,"h",.9],[3.5,"h",.45]]; Z=[[0,"b",1.4],[1,"h",.45],[1.5,"h",.45],[2,"b",1.4],[2.5,"h",1.3]]; V=[[0,"b",1.4],[.5,"h",1.3],[2,"b",1.4],[2.5,"h",.45]]
C=[(D9,8,bb(7,-10),b2(7,3,-10),R(X,Y),R(Z,X),'.5 F5 .5|1 A5 1.5 v|2.5 F5 .5|3.5 E5 3 v','0 D5 1|1 E5 .5|1.5 F5 .5|2 A5 .5|2.5 C6 1.5 v|4.5 A5 2.5 v'),
   (E7,8,bb(6,5),b2(6,3,5),R(Z,Y),R(X,V),'.5 G5 .5|1 A#5 1.5 v|2.5 G5 .5|3.5 D5 3 v','.5 D5 .5|1 G5 .5|1.5 A#5 1|2.5 D6 1|3.5 A#5 2.5 v|6.5 G5 .5|7 E5 .5'),
   (A7,8,bb(8,5),b2(8,4,5),R(X,V),R(V,Y),'.5 C#5 .5|1 F5 .5|1.5 G5 1|2.5 A5 1|3.5 C#6 2 v|6 C6 .5|6.5 A#5 .5|7 D#5 .5|7.5 C#5 .5','.5 F5 .5|1 G5 .5|1.5 A5 1|2.5 C#6 1|3.5 F6 2 v|6 D#6 .5|6.5 C#6 .5|7 D#6 1'),
   (D9,8,bb(7,-7),b2(7,3,-7),R(Z,X),R(X,Y),'0 D5 2.5 v|3 E5 .5|3.5 F5 1|4.5 A5 2.5 v','0 D6 2.5 v|3 C6 .5|3.5 A5 1|4.5 F5 2.5 v'),
   (G7,8,bb(7,7),b2(7,3,7),R(V,Y),R(Z,Y),'.5 A#5 .5|1 D6 1.5 v|2.5 C6 .5|3.5 A#5 3 v','.5 D5 .5|1 F5 .5|1.5 G5 1|2.5 A#5 1|3.5 D6 2.5 v'),
   (D9,8,bb(7,1),b2(7,3,1),R(X,Y),R(V,X),'0 A5 1.5 v|1.5 G5 .5|2 F5 1|3.5 E5 3 v','0 C6 1.5 v|1.5 A5 .5|2 G5 .5|2.5 F5 1|4 E5 2.5 v'),
   (Eb,4,bh(7,-6),bh2(7,-6),R(Z),R(X),'0 D#5 .5|.5 F5 .5|1 G5 2.5 v','0 G5 .5|.5 A#5 .5|1 C#6 2.5 v'),
   (A7,4,bh(8,5),bh2(8,5),R(V),R(Z),'0 C#5 .5|.5 F5 .5|1 A5 1.5 v|3 D#5 .5|3.5 C#5 .5','0 C#6 .5|.5 A5 .5|1 F5 1.5 v|3 C#5 .5|3.5 D#5 .5')]
OC=grille("jz-etau",com+'feel:"droit", '+com2%('batterieDes:4, voix:"nylon", phraseSon:"clarinette",',NIVB),
 "L'étau — La altéré se referme sur Ré mineur",122,"bossa",
 "Le geste : sur La 7#5, le Ré s'ouvre en deux, Do# en dessous et Mi♭ au-dessus. À l'accord suivant, ils se referment sur le Ré. Pour improviser : Ré mineur partout (Ré Mi Fa Sol La Si♭ Do), et La altéré sur Mi♭ 9 et La 7#5 (La Si♭ Do Do# Mi♭ Fa Sol). Joue Mi♭, Do#, puis Ré.",
 acc([x[:6] for x in C]),[list(zip('ssggssgg',[P(x[6]) for x in C])),list(zip('ggssggss',[P(x[7]) for x in C]))])
i=s.index('{id:"jz-echmel-altere"'); s=s[:i]+OA+',\n'+OC+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["jz-echmel-altere","v1933 : La altéré réécrite — trois doigts, trois noms (Jazz)"],   // v1933\n["jz-etau","v1933 : L\'étau — La altéré se referme sur Ré mineur, bossa (Jazz)"],   // v1933\n')
s,n=re.subn(r'\n\["jz-echmel-altere","v\d+"\],','',s); assert n==1
s,n=re.subn(r'\n"jz-echmel-altere":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="jz-echmel-altere ','const REFAITES="')
s=rep(s,'>v1932 · 28/12</div>','>v1933 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
