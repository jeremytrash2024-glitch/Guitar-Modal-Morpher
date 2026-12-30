# python3 outils/patch1950.py [base v1949] — v1950 : « la ronde des six » rallongée comme le serpent (Jérémy : « pour la ronde des six : oui »). Ronde et pont intacts.
# 1. Partie nouvelle, accords posés (rythme progPose), 6 × 8 temps, une maison (Fa# mineur) : Fa# m · Ré · Do#, une forme entière glisse d'une case ; puis la même chose avec un doigt plus bas à chaque accord : Fa# m(maj7) · Ré m · Do# maj7. 65 s par tour au lieu de 35.
# 2. Troisième mélodie (phrase3 + soloEcrit3) : la même phrase passe d'un instrument à l'autre à chaque accord de la ronde, puis ils se partagent les accords du pont. 3. melodieDes:10. Moteur : guitar.db d'un rythme (dB en plus pour la rythmique de ce rythme).
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:2.4, basseDb:-7.2, basseHarmoniques:-12, soloDb:-7.3, phraseDb:6, jeuVivant:true'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
MOTS={'v':'vib','t':'tiré½','T':'tiré','l':'lâché½','g':'glissé½','G':'glissé','f':'fantôme','F':'fort'}
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(MOTS[z] for z in a[3:])] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
def N(*n): return [[i,x,.9] for i,x in enumerate(n)]
def W(l,i,x,y): return l[:i]+[[i,x,.5],[i+.5,y,.4]]+l[i+1:]
def R(*m): return json.dumps(list(m),separators=(',',':'))
def RR(a,b): return 'riff:%s, riff2:%s, '%(a,b)
K="A:hungarianMinor:2"
def b1(x,y): return B(f"0,0,1.4 1.5,0,.4 2,{x},.9 3,{y},.9")
def b2(x,y): return B(f"0,0,.9 1,0,.4 1.5,0,.4 2,{x},.9 3,{y},.9")
def deux(f,x,y,z,w): return f(x,y)+[[t+4,n,d] for t,n,d in f(z,w)]
L=[("F/A","5-x-7-5-6-x",4,(-4,-1),'.5 A4 .5|1 C5 2 g v|3.5 A4 .25 f','0 F5 .5|.5 A5 .5 t|1 C6 1.75 g v|3.25 A5 .25 f|3.5 C6 .5'),
   ("Aaug","5-x-7-6-6-x",4,(-4,4),'0 C#5 1.75 t v|2.5 F5 .5|3 G#5 .25|3.25 A5 .75','0 C#6 1.5 t v|1.75 A5 .5|2.25 F5 .75|3.25 A5 .25|3.5 C#6 .5'),
   ("Dm/A","5-x-7-7-6-x",4,(5,3),'0 D6 1.5 t v|2 C#6 .5|2.5 A5 .5|3 F5 .75','0 D6 1.75 t v F|2 C#6 .25|2.25 A5 .25|2.5 F5 1 v'),
   ("D/A","5-x-7-7-7-x",4,(5,4),'.5 A4 .5|1 D5 .5|1.5 F#5 1.75 t v','.5 D6 .5|1 A5 .5|1.5 F#5 1.25 t v|3 A5 .5|3.5 D6 .5'),
   ("F#m/A","5-x-7-6-7-x",4,(-3,-1),'0 C#5 .25 f|.25 F#5 .75|1 G#5 .5|1.5 A5 .5 t|2.25 C#6 1.5 t v','0 C#6 2 l v|2.25 A5 .5|2.75 G#5 .25|3 F#5 .75'),
   ("F#dim/A","5-x-7-5-7-x",4,(3,-1),'.25 C6 1.25 l v|1.75 A5 .5|2.25 F#5 1 v|3.5 G#5 .25 f|3.75 A5 .25 f','.5 F#5 .5|1 A5 .5|1.5 C6 1.5 l v|3.25 A5 .25|3.5 G#5 .5'),
   ("F#m","x-x-4-6-7-5",8,(7,3,3,-1),'.5 F#5 .5|1 A5 .5|1.5 C#6 2.5 t v|4.5 A5 .5|5 G#5 .5|5.5 F#5 1.5 v','0 A5 .25|.25 C#6 .25|.5 D6 .5|1 F#6 2.5 t v F|4 D6 .5|4.5 C#6 1 l v|5.75 A5 .5|6.25 F#5 1.25 v'),
   ("F","x-8-7-5-6-x",8,(4,7,7,8),'.5 A4 .5|1 C5 .5|1.5 F5 .5|2 A5 2 t v|4.5 C6 1.25 v|5.75 A5 .5|6.25 F5 1.25 v','1 C6 .5|1.5 F6 1.5 v|3.25 D6 .5|3.75 C6 .25|4 A5 1.5 t v|6 C6 1.25 v'),
   ("Dm","x-5-7-7-6-x",8,(-5,-9,-5,0),'1 F5 .5|1.5 A5 .5|2 D6 2.5 t v|5 C#6 .25|5.25 D6 .25|5.5 C#6 .5|6 A5 1.25 v','.5 D6 .5|1 F6 1 v|2.25 D6 .5|2.75 C#6 .25|3 D6 1.5 t v|5 A5 .5 t|5.5 F5 .5|6 D5 1.5 v'),
   ("C#aug","x-4-7-6-6-x",8,(-4,-8,-4,-8),'.5 C#6 1.75 t v|2.5 A5 .5|3 G#5 .5|3.5 F5 1.5 v|5.5 G#5 .5|6 A5 .5|6.5 C#5 1 v','.5 F5 .5|1 A5 .5|1.5 C#6 2.5 t v|4.5 A5 .5 l|5 G#5 .5|5.5 F5 .5|6 C#5 1.25 v')]
def b4(q,x): return (B(f"0,0,2.4 2.5,0,.4 3,{q},.9 4,0,1.4 5.5,0,.4 6,{q},.9 7,{x},.9"),
                     B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,{q},.4 3.5,0,.4 4,0,.9 5,0,.4 5.5,{q},.9 6.5,0,.4 7,{x},.9"))
S1=R([0,"p",2.3],[2.5,"h",.9],[3.5,"h",.4]); S2=R([0,"b",.9],[.5,"h",1.4],[2,"h",.4],[3,"h",.9]); S3=R([0,"b",1.4],[1.5,"h",.9],[2.5,"h",1.4]); S4=R([0,"p",1.4],[1.5,"h",.4],[2,"h",.4],[3,"h",.9])
O='groove:"progPose",'+RR('[%s,%s]'%(S1,S2),'[%s,%s]'%(S3,S4))
L4=[("F#m","x-x-4-6-7-5",(7,7),'0 C#6 2.5 t v|3 A5 .5|3.5 G#5 .5|4 F#5 3 v','0 F#5 .25 f|.25 A5 .25|.5 C#6 2.5 t v|3.5 D6 .5|4 C#6 .5|4.5 A5 .5|5 F#5 2.5 v'),
    ("D","x-5-7-7-7-x",(-5,0),'.5 D5 .5|1 F#5 .5|1.5 A5 2.5 t v|4.5 D6 .5|5 C#6 .5|5.5 A5 2 v','0 A5 1.5 v|2 F#5 .5|2.5 A5 .5|3 D6 2.5 v|6 C#6 .5|6.5 A5 1.25 v'),
    ("C#","x-4-6-6-6-x",(-5,-8),'0 G#5 2 v|2.5 F5 .5|3 C#5 .5|3.5 F5 .5|4 G#5 1.5 v|6 A5 .5|6.5 G#5 1.25 l v','.5 C#6 .5|1 F6 2 v|3.5 D6 .5|4 C#6 .5|4.5 G#5 2.5 v'),
    ("F#m(maj7)","x-x-4-6-6-5",(7,7),'0 A5 .5|.5 G#5 .5|1 F5 2 v|3.5 F#5 .5|4 G#5 .5|4.5 A5 .5|5 C#6 2.5 t v','0 C#6 1 v|1 C6 .5|1.5 C#6 .5|2 F6 2 v|4.5 C#6 .5|5 A5 .5|5.5 F#5 2 v'),
    ("Dm","x-5-7-7-6-x",(-5,0),'0 D6 3 v|3.5 C#6 .5|4 A5 .5|4.5 F5 2.5 v','0 A5 .5 t|.5 F5 .5|1 D5 .5|1.5 F5 .5|2 A5 2 t v|4.5 C#6 .5|5 D6 2.5 t v'),
    ("C#maj7","x-4-6-5-6-x",(-5,-5),'.5 F5 .5|1 G#5 .5|1.5 C6 2.5 v|4.5 C#6 .5|5 C6 .5|5.5 G#5 2 v','0 C6 2 v|2.5 C#6 .5|3 C6 .5|3.5 G#5 1.5 v|5.5 F5 .5|6 G#5 1.75 v')]
T3=[('','0 C5 1.5 v|2 A4 .5|2.5 C5 .5|3 F5 .75'),('0 C#5 1.5 v|2 A4 .5|2.5 C#5 .5|3 F5 .75',''),('','0 D5 1.5 v|2 A4 .5|2.5 D5 .5|3 F5 .75'),
    ('0 F#5 1.5 v|2 D5 .5|2.5 F#5 .5|3 A5 .75',''),('','0 C#6 1.5 t v|2 A5 .5|2.5 F#5 .5|3 G#5 .75'),('0 C6 1.5 v|2 A5 .5|2.5 F#5 .5|3 G#5 .75',''),
    ('0 A5 .5|.5 G#5 .5|1 A5 .5|1.5 C#6 2 v','4 A5 .5|4.5 G#5 .5|5 F#5 .5|5.5 C#5 2 v'),('0 A5 .5|.5 G#5 .5|1 A5 .5|1.5 C6 2 v','4 A5 .5|4.5 G#5 .5|5 F5 .5|5.5 C5 2 v'),
    ('0 F5 .5|.5 A5 .5|1 C#6 .5|1.5 D6 2 v','4 A5 .5|4.5 F5 .5|5 C#5 .5|5.5 D5 2 t v'),('0 C#6 .5|.5 C6 .5|1 C#6 .5|1.5 F6 2 v','4 C#6 .5|4.5 A5 .5|5 G#5 .5|5.5 F5 2 v'),
    ('0 F#5 3 v|3.5 G#5 .5|4 A5 1.5 v|6 G#5 .5|6.5 F#5 1.25 v',''),('','0 F#5 .5|.5 A5 .5|1 D6 2.5 t v|4 C#6 .5|4.5 A5 .5|5 F#5 2.5 v'),
    ('0 F5 3 v|3.5 F#5 .5|4 G#5 1.5 v|6 F#5 .5|6.5 F5 1.25 v',''),('','0 F5 .5|.5 A5 .5|1 C#6 2.5 t v|4 A5 .5|4.5 G#5 .5|5 F5 2.5 v'),
    ('0 A5 2 v|2.5 G#5 .5|3 A5 .5|3.5 D6 2 v|6 C#6 .5|6.5 A5 1.25 v',''),('','0 G#5 .5|.5 C6 .5|1 C#6 2.5 t v|4 C6 .5|4.5 G#5 .5|5 F5 1 v|6.5 C5 1 v')]
DU=[4]*6+[8]*10
bs=lambda f,q: f(*q) if len(q)==2 else deux(f,*q)
OG=grille("prog-echhong-ionien-5-2",'lecons:{immobile:3, voicings:3, modal:2}, root:"A", scale:"A:hungarianMinor:2", fondamentale:"nom", feel:"droit", melodieDes:10, batterieDes:6, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1946-1947 ; v1950 : partie en Fa# mineur, troisième mélodie */',
 "La ionien #5 #2 — la ronde des six (Échelle hongroise 2/7)",96,"progArp4",
 "Le geste : dans la ronde, un seul doigt bouge à chaque accord, le La reste en bas. Dans le pont, c'est la basse qui descend. Puis on arrive chez soi, en Fa# mineur : Ré et Do#, la même forme glisse d'une case, et au retour chaque accord a un doigt plus bas. Pour improviser : La ionien #5 #2 partout (La Do Do# Ré Fa Fa# Sol#). Tiens la note qui vient de bouger.",
 [(n,v,K,b,"",(bs(b1,q),bs(b2,q))) for (n,v,b,q,m1,m2) in L]+[(n,v,K,8,O,b4(*q)) for (n,v,q,m1,m2) in L4],
 [list(zip('sssgggsgsg'+'sgsgsg',[P(x[4]) for x in L]+[P(x[3]) for x in L4])),list(zip('gggsssgsgs'+'gsgsgs',[P(x[5]) for x in L]+[P(x[4]) for x in L4]))])
ph3=[]; t0=0
for (c,g),d in zip(T3,DU):
    ph3+=[[n[1],t0+n[0],n[2]]+n[3:] for n in (P(c) if c else [])]; t0+=d
OG=rep(OG,'\nchords:[','\nphrase3:'+j(ph3)+',\nchords:['); m=OG.split(',soloEcrit2:'); assert len(m)==17
for k,(c,g) in enumerate(T3): m[k+1]=re.sub(r'\}(,\n|\]\}$)',lambda z:',soloEcrit3:'+j(P(g) if g else [])+'}'+z[1],m[k+1],count=1)
OG=',soloEcrit2:'.join(m); assert OG.count('soloEcrit3:')==16
i=s.index('{id:"prog-echhong-ionien-5-2"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'"v1947 : La ionien #5 #2 réécrite — la ronde des six et son pont, synthé lead et guitare saturée (Progressif)"','"v1950 : La ionien #5 #2 réécrite — la ronde des six, son pont et sa maison en Fa# mineur, synthé lead et guitare saturée (Progressif)"')
s=rep(s,'\nescalier5:{label:','''
progPose:{label:"🌀 Prog 4/4, accords posés", kit:"rock",   // v1950
drum:{kick:[[0,1],[2.5,.75]],snare:[[2,.9]],hihat:[[0,.45],[.5,.3],[1,.45],[1.5,.3],[2,.45],[2.5,.3],[3,.45],[3.5,.3]]},
drumB:{kick:[[0,1],[1.5,.6],[2.75,.6]],snare:[[2,.9],[3.75,.3]],hihat:[[0,.45],[.5,.3],[1,.45],[1.5,.3],[2,.45],[2.5,.3],[3,.45]],hihatO:[[3.5,.32]]},
guitar:{mode:"strum",db:6.4,hits:[[0,2.4],[2.5,.9],[3.5,.4,"u"]]}},
escalier5:{label:''')
s=rep(s,'cinePose prog7 progArp7 progArp4 prog5','cinePose prog7 progArp7 progArp4 progPose prog5'); s=rep(s,'progArp7:"guitar", progArp4:"guitar", none:','progArp7:"guitar", progArp4:"guitar", progPose:"guitar", none:')
s=rep(s,'["Prog",[["prog3","Prog 3/4","arpèges"],','["Prog",[["progPose","Prog posé","accords et relances"],["prog3","Prog 3/4","arpèges"],')
s=rep(s,"return ((arp && !saturee) ? Math.pow(10,ARP_GAIN_DB/20) : 1)*Math.pow(10,(_rythmeDbGrille+","return ((arp && !saturee) ? Math.pow(10,ARP_GAIN_DB/20) : 1)*Math.pow(10,(((g && g.db)||0)+_rythmeDbGrille+")
s=rep(s,'>v1949 · 30/12</div>','>v1950 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
