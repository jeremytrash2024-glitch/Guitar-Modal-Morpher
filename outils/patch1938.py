# python3 outils/patch1938.py [base v1937] — v1938 : « La majeur harmonique — le dernier slow » (bea-echhmaj-majeur-harm, Beatles ♩ 76, balancé). Trois idées (planche et MP3) ; Jérémy : « C ».
# Corde de Si : Mi case 5 → Fa case 6, sur La (La aug) puis sur Mi 7 (Mi 7♭9), et retour au Mi sur La. La mélodie passe par la même note que le doigt ; au 2e tour, le Fa tout en haut (Fa6) sur Mi 7♭9.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:9, basseDb:4, basseHarmoniques:-12, soloDb:3.2, phraseDb:6.8'   # mesurés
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
K="A:harmonicMajor:0"
z1=[[0,"p",1.4],[1.5,"h",.4],[2,"h",.9],[3,"h",.4]]; z2=[[0,"b",1.9],[1,"h",.4],[1.5,"h",1.2],[3,"h",.4],[3.5,"h",.4]]; z3=[[.5,"h",.4],[1,"p",1.9],[3,"h",.4]]; z4=[[0,"p",2.4],[2.5,"h",.4],[3,"h",.9]]; z5=[[0,"b",1.9],[.5,"h",1.2],[2,"h",.4],[2.5,"h",1.2]]
L=[("A","5-x-7-6-5-x",4,"0,0,1.4 1.5,0,.4 2,-5,.9 3,-1,.9",W(N(0,4,-5,-1),2,-5,-4),R(z1),R(z4),'0 C#5 .5|.5 E5 .5|1 A5 2 v|3.5 E5 .5','.5 E5 .5|1 A5 .5|1.5 C#6 2 v'),
   ("Aaug","5-x-7-6-6-x",4,"0,0,1.4 1.5,0,.4 2,-4,.9 3,4,.9",W(N(0,0,-4,4),1,0,-1),R(z2),R(z5),'0 F5 2.5 v|3 C#5 .5|3.5 D5 .5','0 C#6 .5|.5 A5 .5|1 F5 2.5 v'),
   ("Dm","x-5-7-7-6-x",4,"0,0,1.4 1.5,0,.4 2,-5,.9 3,-1,.9",W(N(0,3,-5,-1),1,3,2),R(z1),R(z3),'0 F5 .5|.5 A5 .5|1 D6 2.5 v','0 D5 1|1 F5 .5|1.5 A5 2 v'),
   ("Bm7b5","7-x-7-7-6-x",4,"0,0,1.4 1.5,0,.4 2,3,.9 3,-6,.9",W(N(0,3,6,-6),2,6,3),R(z3),R(z4),'0 B5 1|1 A5 .5|1.5 F5 2 v','0 A5 .5|.5 F5 .5|1 D5 .5|1.5 B4 2 v'),
   ("E7","x-7-6-7-5-x",4,"0,0,1.4 1.5,0,.4 2,4,.9 3,7,.9",W(N(0,4,7,4),2,7,10),R(z1),R(z5),'.5 B4 .5|1 D5 .5|1.5 E5 2 v','0 E5 .5|.5 G#5 .5|1 B5 .5|1.5 D6 2 v'),
   ("E7b9","x-7-6-7-6-x",4,"0,0,1.4 1.5,0,.4 2,7,.9 3,4,.9",W(N(0,7,10,4),2,10,7),R(z2),R(z4),'0 F5 2 v|2.5 D5 .5|3 B4 .5','0 F6 2 v|2.5 D6 .5|3 B5 .5|3.5 G#5 .5'),
   ("A","5-x-7-6-5-x",8,"0,0,1.4 1.5,0,.4 2,4,.9 3,-1,.9 4,0,1.9 6,-5,.9 7,-1,.9",W(N(0,4,-5,-1,0,-4,-5,-1),5,-4,-5),R(z1,z3),R(z5,z4),'0 E5 2 v|2.5 C#5 .5|3 E5 .5|3.5 A5 .5|4 C#6 3 v','0 E5 1.5 v|1.5 C#5 .5|2 E5 .5|2.5 A5 2 v|5 G#5 .5|5.5 A5 2 v')]
OG=grille("bea-echhmaj-majeur-harm",'lecons:{harmonique:3, cadences:3, voicings:2, modal:1}, root:"A", scale:"A:harmonicMajor:0", fondamentale:"nom", feel:"shuffle", intro:1, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"legere", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1938 */',
 "La majeur harmonique — le dernier slow (Échelle majeure harm. 3/7)",76,"ringo",
 "Le geste : corde de Si. Case 5, c'est Mi ; case 6, c'est Fa. Le doigt avance sur La, puis refait la même chose sur Mi 7, et la fin le console en case 5. Pour improviser : La majeur harmonique partout (La Si Do# Ré Mi Fa Sol#). Tiens le Fa quand le doigt est en case 6, puis laisse-le tomber sur le Mi. Prends ton temps.",
 [(n,v,K,b,RR(r1,r2),(B(b1),b2)) for (n,v,b,b1,b2,r1,r2,m1,m2) in L],[list(zip('ssggssg',[P(x[7]) for x in L])),list(zip('ggssggs',[P(x[8]) for x in L]))])
i=s.index('{id:"bea-echhmaj-majeur-harm"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["bea-echhmaj-majeur-harm","v1938 : La majeur harmonique réécrite — le dernier slow, sax et guitare (Beatles)"],   // v1938\n')
s,n=re.subn(r'\n\["bea-echhmaj-majeur-harm","v(?!1938)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"bea-echhmaj-majeur-harm":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="bea-echhmaj-majeur-harm ','const REFAITES="')
s=rep(s,'>v1937 · 28/12</div>','>v1938 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
