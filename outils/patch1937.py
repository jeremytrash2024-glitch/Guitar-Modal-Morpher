# python3 outils/patch1937.py [base v1936] — v1937 : La ionien #5, deux grilles Beatles. Trois idées (planche et MP3) ; Jérémy : « A et B ».
# A « le Fa# baisse la tête » remplace l'ancienne (bea-echharm-ionien-5, ♩ 84) : corde de Si, Fa# case 7 → Fa case 6, sur La puis sur Ré (Ré majeur devient mineur). Folk, clarinette, guitare légèrement saturée.
# B « Le quatuor sous la pluie » : nouvelle (bea-quatuor-pluie, ♩ 132) : Fa# m → La aug/Fa, les deux Fa# glissent d'une case, les doigts du milieu restent. Nylon en coups secs, violon, guitare claire.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIVA='rythmeDb:16.5, basseDb:3, basseHarmoniques:-12, soloDb:1.8, phraseDb:3.8'   # mesurés
NIVB='rythmeDb:9.8, basseDb:1.6, basseHarmoniques:-12, soloDb:9, phraseDb:12.8'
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
K="A:harmonicMinor:2"
com='lecons:{harmonique:3, cadences:2, voicings:2, modal:1}, root:"A", scale:"A:harmonicMinor:2", fondamentale:"nom", feel:"droit", intro:1, %s echo:true, nappeAccord:true, soloGuitare:"electric", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1937 */'
s1=[[0,"p",1.4],[1.5,"h",.9],[2.5,"h",.4],[3,"h",.9]]; s2=[[0,"p",1.9],[2,"h",.4],[2.5,"h",1.3]]; s3=[[0,"b",.9],[.5,"h",.9],[1.5,"h",1.4],[3,"h",.9]]; s4=[[0,"p",2.4],[2.5,"h",.4],[3,"h",.4],[3.5,"h",.4]]; s5=[[0,"b",1.4],[.5,"h",1.4],[2,"h",.9],[3,"h",.9]]
A=[("F#m/A","5-x-7-6-7-x",4,"0,0,1.9 2.5,0,.4 3,-1,.9","0,0,1.4 1.5,0,.4 2,4,.9 3,-1,.9",s1,s5,'0 C#5 .5|.5 D5 .5|1 F#5 2.5 v','.5 C#5 .5|1 F#5 .5|1.5 A5 2 v'),
   ("Aaug","5-x-7-6-6-x",4,"0,0,1.9 2.5,0,.4 3,4,.9","0,0,1.4 1.5,0,.4 2,-4,.9 3,4,.9",s2,s4,'0 F5 2 v|2.5 C#5 .5|3 B4 .5','0 C#6 1 v|1 A5 .5|1.5 G#5 .5|2 F5 1.5 v'),
   ("D","x-5-7-7-7-x",4,"0,0,1.9 2.5,0,.4 3,-5,.9","0,0,1.4 1.5,0,.4 2,4,.9 3,-5,.9",s1,s3,'.5 A4 .5|1 D5 .5|1.5 F#5 2 v','0 F#5 1|1 A5 .5|1.5 D6 2 v'),
   ("Dm","x-5-7-7-6-x",4,"0,0,1.9 2.5,-5,.4 3,-6,.9","0,0,1.4 1.5,0,.4 2,3,.9 3,-6,.9",s3,s2,'0 F5 2.5 v|3 D5 .5|3.5 C#5 .5','0 F5 .5|.5 A5 .5|1 D6 .5|1.5 F6 2 v|3.5 D6 .5'),
   ("F#m/A","5-x-7-6-7-x",4,"0,0,1.9 2.5,0,.4 3,-1,.9","0,0,1.4 1.5,4,.4 2,9,.9 3,-1,.9",s1,s4,'0 A5 1|1 G#5 .5|1.5 F#5 2 v','0 C#6 .5|.5 B5 .5|1 A5 .5|1.5 F#5 2 v'),
   ("Aaug","5-x-7-6-6-x",4,"0,0,1.9 2.5,-4,.4 3,4,.9","0,0,1.4 1.5,-1,.4 2,-4,.9 3,4,.9",s2,s5,'0 F5 .5|.5 G#5 .5|1 A5 2.5 v','0 F5 1 v|1 A5 .5|1.5 C#6 2 v'),
   ("Bm","x-2-4-4-3-x",4,"0,0,1.9 2.5,0,.4 3,3,.9","0,0,1.4 1.5,0,.4 2,7,.9 3,3,.9",s3,s1,'0 D6 1|1 C#6 .5|1.5 B5 2 v','0 B5 .5|.5 C#6 .5|1 D6 1 v|2 B5 .5|2.5 F#5 1 v'),
   ("C#7","x-4-3-4-2-x",4,"0,0,1.9 2.5,0,.4 3,-5,.9","0,0,1.4 1.5,0,.4 2,4,.9 3,-5,.9",s2,s4,'0 B5 .5|.5 G#5 .5|1 F5 2 v|3.5 G#5 .5','0 G#5 1|1 F5 .5|1.5 C#5 2 v')]
c=lambda *t:[[x,"h" if i else "p",.4] for i,x in enumerate(t)]
q=[c(0,1,2,3),c(0,1,2.5,3),c(0,1,2,2.5,3),c(0,1.5,3),c(0,.5,1.5,2.5),c(0,1,2,3,3.5)]
G=[("F#m","x-9-7-6-7-x",8,"0,0,.9 1,0,.4 2,7,.9 3,3,.9 4,0,.9 5,0,.4 6,3,.9 7,-1,.9",W(N(0,0,7,3,12,7,3,-1),5,7,5),(q[0],q[1]),(q[4],q[5]),'0 C#5 .5|.5 F#5 .5|1 A5 1.5 v|3 G#5 .5|3.5 F#5 .5|4 C#5 2.5 v','.5 F#5 .5|1 G#5 .5|1.5 A5 2 v|4 F#5 .5|4.5 C#5 .5|5 F#5 2.5 v'),
   ("Aaug/F","x-8-7-6-6-x",8,"0,0,.9 1,0,.4 2,4,.9 3,8,.9 4,0,.9 5,0,.4 6,4,.9 7,8,.9",W(N(0,0,4,8,12,8,4,8),2,4,6),(q[2],q[3]),(q[0],q[4]),'.5 F5 .5|1 A5 .5|1.5 C#6 2 v|4 B5 .5|4.5 A5 .5|5 F5 2.5 v','0 F5 .5|.5 A5 .5|1 C#6 1.5 v|3 D6 .5|3.5 C#6 .5|4 F6 2.5 v|7 C#6 .5'),
   ("D","x-5-7-7-7-x",8,"0,0,.9 1,0,.4 2,-5,.9 3,4,.9 4,0,.9 5,0,.4 6,-5,.9 7,0,.9",W(N(0,0,-5,4,0,-5,-1,0),4,0,4),(q[0],q[1]),(q[2],q[5]),'0 F#5 .5|.5 A5 .5|1 D6 2 v|3.5 C#6 .5|4 B5 1|5 A5 2.5 v','.5 D5 .5|1 F#5 .5|1.5 A5 2 v|4 C#6 .5|4.5 D6 .5|5 A5 2.5 v'),
   ("C#7","x-4-3-4-2-x",8,"0,0,.9 1,0,.4 2,-5,.9 3,4,.9 4,0,.9 5,0,.4 6,-5,.9 7,-8,.9",W(N(0,0,-5,4,0,-5,-5,-8),5,-5,-4),(q[2],q[3]),(q[1],q[4]),'0 G#5 .5|.5 B5 .5|1 C#6 1.5 v|3 B5 .5|3.5 G#5 .5|4 F5 2.5 v|7 G#5 .5|7.5 F5 .5','0 B5 .5|.5 C#6 .5|1 G#5 2 v|3.5 B5 .5|4 G#5 1|5 F5 2.5 v')]
b_=lambda x: B(x) if isinstance(x,str) else x
def faire(id,ent,nom,t,desc,L,o1,o2):
    m=lambda x: x if isinstance(x,tuple) else (x,)
    return grille(id,ent,nom,t,"ringo",desc,[(n,v,K,b,RR(R(*m(r1)),R(*m(r2))),(b_(b1),b_(b2))) for (n,v,b,b1,b2,r1,r2,m1,m2) in L],[list(zip(o1,[P(x[7]) for x in L])),list(zip(o2,[P(x[8]) for x in L]))])
OA=faire("bea-echharm-ionien-5",com%('batterieDes:4, voix:"guitar", guitare:"acoustic", phraseSon:"clarinette", soloSon:"legere",',NIVA),"La ionien #5 — le Fa# baisse la tête (Échelle harmonique 2/7)",84,
 "Le geste : un seul doigt, corde de Si. Case 7, c'est Fa# ; case 6, c'est Fa. D'abord sur La, puis le même geste sur Ré, et Ré majeur devient mineur. Pour improviser : La ionien #5 partout (La Si Do# Ré Fa Fa# Sol#). Tiens le Fa#, puis laisse-le tomber sur le Fa en même temps que le doigt.",A,'ssggssgg','ggssggss')
OB=faire("bea-quatuor-pluie",com%('batterieDes:2, voix:"nylon", phraseSon:"violon", soloSon:"claire",',NIVB),"Le quatuor sous la pluie — La ionien #5",132,
 "Le geste : de Fa# m à La aug/Fa, le Fa# du bas et celui du haut glissent ensemble d'une case ; les deux doigts du milieu restent. Des coups secs, comme des archets. Pour improviser : La ionien #5 partout (La Si Do# Ré Fa Fa# Sol#). Sur Fa# m, tourne autour du Fa# ; sur La aug et Do# 7, pose-toi sur le Fa.",G,'sgsg','gsgs')
i=s.index('{id:"bea-echharm-ionien-5"'); s=s[:i]+OA+',\n'+OB+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["bea-echharm-ionien-5","v1937 : La ionien #5 réécrite — le Fa# baisse la tête, ballade (Beatles)"],   // v1937\n["bea-quatuor-pluie","v1937 : Le quatuor sous la pluie — La ionien #5, coups d\'archet (Beatles)"],   // v1937\n')
s,n=re.subn(r'\n\["bea-echharm-ionien-5","v(?!1937)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"bea-echharm-ionien-5":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="bea-echharm-ionien-5 ','const REFAITES="')
s=rep(s,'>v1936 · 28/12</div>','>v1937 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
