# python3 outils/patch1941.py [base v1940] — v1941 : « La lydien dominant — le Ré# ne bouge pas » (fus-echmel-lydien-dom, Fusion ♩ 92, nylon). Trois idées (planche et MP3) ; Jérémy : « B » (il se sert de ce mode par moments).
# Mi majeur partout ; La 7#11 ne fait que passer : une seule note change, Sol# → Sol, et la mélodie la tient. Le Ré# (corde de Si, case 4) reste sous le doigt du début à la fin : 7, #11, 5, 9, 7, #11, 3.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:11.5, basseDb:4.5, basseHarmoniques:-12, soloDb:10.5, phraseDb:7'   # mesurés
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
M="E:major:0"; Y="A:melodicMinor:3"
c1=[[0,"p",1.2],[1.5,"h",.2],[2.5,"h",.9]]; c2=[[0,"p",.3],[.75,"h",.2],[1.5,"h",1.6],[3.5,"h",.25]]; c3=[[.5,"h",.8],[1.75,"h",.2],[2.5,"h",1.1]]; c4=[[0,"p",.22],[1,"h",.18],[1.75,"h",1.1],[3.25,"h",.18]]; c5=[[0,"p",.9],[1.5,"h",.18],[2.25,"h",.18],[3,"h",.8]]
def b4(x,y,z): return B(f"0,0,.7 .75,0,.25 1.75,0,.25 2.5,{x},.4 3,{y},.4 3.5,{z},.4")
L=[("Emaj7","x-7-6-4-4-x",M,4,"0,0,1.2 1.75,0,.25 2.5,7,.4 3.5,4,.4",b4(7,9,4),R(c1),R(c4),'0 G#5 1 v|1 F#5 .5|1.5 D#5 2 v','.5 B5 .5|1 G#5 .5|1.5 D#6 2 v'),
   ("A7#11","5-x-5-6-4-x",Y,4,"0,0,1.2 1.75,0,.25 2.5,7,.4 3.5,-2,.4",b4(7,4,-2),R(c2),R(c5),'.5 E5 .5|1 G5 1 v|2 F#5 .5|2.5 D#5 1 v','0 C#6 .5|.5 A5 .5|1 G5 2 v|3.5 F#5 .5'),
   ("G#m7","4-x-4-4-4-x",M,4,"0,0,1.2 1.75,0,.25 2.5,7,.4 3.5,3,.4",b4(7,10,3),R(c1),R(c3),'0 B5 1|1 G#5 .5|1.5 D#5 2 v','0 F#5 .5|.5 D#5 .5|1 G#5 2.5 v'),
   ("C#m9","x-4-2-4-4-x",M,4,"0,0,1.2 1.75,0,.25 2.5,-5,.4 3.5,-7,.4",b4(-5,-2,-7),R(c3),R(c4),'.5 E5 .5|1 G#5 .5|1.5 B5 2 v','0 E5 1 v|1 D#5 .5|1.5 C#5 .5|2 G#5 1.5 v'),
   ("Emaj7","x-7-6-4-4-x",M,4,"0,0,1.2 1.75,0,.25 2.5,7,.4 3.5,4,.4",b4(7,11,4),R(c1),R(c5),'0 B4 .5|.5 D#5 .5|1 G#5 2.5 v','0 G#5 .5|.5 B5 .5|1 D#6 .5|1.5 E6 1.5 v|3.5 D#6 .5'),
   ("A7#11","5-x-5-6-4-x",Y,4,"0,0,1.2 1.75,0,.25 2.5,7,.4 3.5,4,.4",b4(7,6,4),R(c2),R(c4),'0 G5 1.5 v|1.5 A5 .5|2 B5 .5|2.5 C#6 1 v','.5 G5 1 v|1.5 F#5 .5|2 E5 .5|2.5 D#5 1 v'),
   ("B7","x-2-4-2-4-x",M,8,"0,0,1.2 1.75,0,.25 2.5,7,.9 4,0,1.2 5.75,0,.25 6.5,4,.4 7.5,-5,.4",B("0,0,.7 .75,0,.25 1.75,0,.25 2.5,7,.9 4,0,.7 4.75,0,.25 5.75,-5,.25 6.5,4,.4 7.5,-5,.4"),R(c1,c3),R(c5,c2),
     '0 F#5 .5|.5 A5 .5|1 D#5 2.5 v|4 F#5 .5|4.5 G#5 .5|5 A5 .5|5.5 F#5 2 v','0 F#6 1.5 v|1.5 D#6 .5|2 C#6 .5|2.5 B5 1.5 v|4.5 A5 .5|5 F#5 .5|5.5 D#5 2 v')]
OG=grille("fus-echmel-lydien-dom",'lecons:{melodique:3, cadences:2, voicings:2, modal:1}, root:"E", scale:"E:major:0", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1941 */',
 "La lydien dominant — le Ré# ne bouge pas (Échelle mélodique 2/7)",92,"funkFusion",
 "Le geste : pose un doigt sur le Ré#, corde de Si case 4, et laisse-le là du début à la fin. Les autres bougent autour. Pour improviser : Mi majeur partout (Mi Fa# Sol# La Si Do# Ré#). Quand La 7#11 passe, une seule note change, Sol# devient Sol : c'est La lydien dominant. Tiens ce Sol, puis reviens au Sol#.",
 [(n,v,K,b,RR(r1,r2),(B(b1),bb)) for (n,v,K,b,b1,bb,r1,r2,m1,m2) in L],[list(zip('ssggsgs',[P(x[8]) for x in L])),list(zip('ggssgsg',[P(x[9]) for x in L]))])
i=s.index('{id:"fus-echmel-lydien-dom"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-echmel-lydien-dom","v1941 : La lydien dominant réécrite — le Ré# ne bouge pas (Fusion)"],   // v1941\n')
s,n=re.subn(r'\n\["fus-echmel-lydien-dom","v(?!1941)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"fus-echmel-lydien-dom":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="fus-echmel-lydien-dom ','const REFAITES="')
s=rep(s,'>v1940 · 28/12</div>','>v1941 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
