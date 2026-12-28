# python3 outils/patch1939.py [base v1938] — v1939 : « La lydien b3 — un doigt descend l'escalier » (fus-echhmaj-lydien-b3, Fusion ♩ 100, nylon sèche). Trois idées (planche et MP3) ; Jérémy : « A ».
# Une note descend à chaque accord : Sol# (La m(maj7)), Fa# (La m6), Ré# (La dim7, son doigté x-0-4-5-4-x), Si (Sol# m7). La première note tenue de chaque mélodie est celle qui vient d'arriver, aux deux tours.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:12, basseDb:4, basseHarmoniques:-12, soloDb:8.8, phraseDb:7'   # mesurés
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
K="A:harmonicMajor:3"
n1=[[0,"p",.22],[.75,"h",.18],[1.5,"h",1.1],[3,"h",.18],[3.5,"h",.18]]; n2=[[.5,"h",.18],[1,"h",.18],[1.75,"h",.18],[2.5,"h",.9]]; n3=[[0,"p",.22],[1,"h",.18],[1.75,"h",1.1],[3.25,"h",.18]]
n4=[[0,"p",.9],[1.5,"h",.18],[2.25,"h",.18],[3,"h",.18],[3.75,"h",.18]]; n5=[[.75,"h",.18],[1.5,"h",.18],[2,"h",1.1],[3.5,"h",.18]]
def b2(q,x,y,z): return B(f"0,0,.7 .75,0,.25 1.75,0,.25 2.5,{q},.9 4,0,.7 4.75,0,.25 5.75,{x},.25 6.5,{y},.4 7.5,{z},.4")
L=[("Am(maj7)","5-x-6-5-5-x",8,"0,0,1.2 1.75,0,.25 2.5,7,.9 4,0,1.2 5.75,0,.25 6.5,3,.4 7.5,-1,.4",b2(7,3,7,-1),R(n1,n2),R(n3,n5),
     '0 E5 .5|.5 A5 .5|1 G#5 2.5 v|4.5 E5 .5|5 C5 .5|5.5 E5 2 v','.5 C5 .5|1 E5 .5|1.5 G#5 2 v|4 A5 .5|4.5 B5 .5|5 G#5 .5|5.5 E5 2 v'),
   ("Am6","5-x-4-5-5-x",8,"0,0,1.2 1.75,0,.25 2.5,9,.9 4,0,1.2 5.75,0,.25 6.5,7,.4 7.5,-1,.4",b2(9,7,3,-1),R(n3,n2),R(n4,n2),
     '.5 C5 .5|1 E5 .5|1.5 F#5 2.5 v|4.5 A5 .5|5 B5 .5|5.5 C6 2 v','0 A5 .5|.5 E5 .5|1 F#5 2.5 v|4 E5 .5|4.5 C5 .5|5 E5 .5|5.5 A5 2 v'),
   ("Adim7","x-0-4-5-4-x",8,"0,0,1.2 1.75,0,.25 2.5,9,.9 4,0,1.2 5.75,0,.25 6.5,3,.4 7.5,0,.4",b2(9,3,6,0),R(n1,n2),R(n3,n5),
     '0 A5 .5|.5 F#5 .5|1 D#5 2.5 v|4.5 C5 .5|5 D#5 .5|5.5 F#5 2 v','0 F#5 .5|.5 A5 .5|1 C6 .5|1.5 D#6 2.5 v|4.5 F#6 .5|5 D#6 .5|5.5 C6 2 v'),
   ("G#m7","4-x-4-4-4-x",8,"0,0,1.2 1.75,0,.25 2.5,7,.9 4,0,1.2 5.75,0,.25 6.5,-2,.4 7.5,0,.4",b2(7,3,-2,0),R(n3,n1),R(n4,n5),
     '0 G#5 .5|.5 D#6 .5|1 B5 2.5 v|4.5 G#5 .5|5 F#5 .5|5.5 D#5 2 v','.5 D#5 .5|1 F#5 .5|1.5 B4 2.5 v|4.5 D#5 .5|5 F#5 .5|5.5 G#5 2 v')]
OG=grille("fus-echhmaj-lydien-b3",'lecons:{harmonique:3, voicings:3, modal:1}, root:"A", scale:"A:harmonicMajor:3", fondamentale:"nom", feel:"droit", intro:1, batterieDes:2, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1939 */',
 "La lydien b3 — un doigt descend l'escalier (Échelle majeure harm. 2/7)",100,"funkFusion",
 "Le geste : à chaque accord, une note descend d'une marche. Sol#, Fa#, Ré#, puis Si. La main reste entre les cases 4 et 6, et la basse ne bouge qu'à la fin. Pour improviser : La lydien b3 partout (La Si Do Ré# Mi Fa# Sol#). Tombe sur la note qui vient d'arriver, tiens-la, puis tourne autour.",
 [(n,v,K,b,RR(r1,r2),(B(b1),bb)) for (n,v,b,b1,bb,r1,r2,m1,m2) in L],[list(zip('sgsg',[P(x[7]) for x in L])),list(zip('gsgs',[P(x[8]) for x in L]))])
i=s.index('{id:"fus-echhmaj-lydien-b3"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-echhmaj-lydien-b3","v1939 : La lydien b3 réécrite — un doigt descend l\'escalier, nylon sèche (Fusion)"],   // v1939\n')
s,n=re.subn(r'\n\["fus-echhmaj-lydien-b3","v(?!1939)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"fus-echhmaj-lydien-b3":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="fus-echhmaj-lydien-b3 ','const REFAITES="')
s=rep(s,'>v1938 · 28/12</div>','>v1939 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
