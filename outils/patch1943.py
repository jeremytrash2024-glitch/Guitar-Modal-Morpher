# python3 outils/patch1943.py [base v1942] — v1943 : « La mineur harmonique — le Sol# veut rentrer chez lui » (cla-echharm-mineur, Classique ♩ 63, sans batterie). Trois idées (planche et MP3) ; Jérémy : « Ok » (mon avis : A).
# Corde de Ré : Sol# case 6 → La case 7, trois fois (La m(maj7) → La m, Mi 7 → La m/Mi, Mi 7♭9 → La m). La mélodie passe par le Sol#, puis commence l'accord suivant sur le La, aux deux tours.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:12, basseDb:14, basseHarmoniques:-12, soloDb:14, phraseDb:12'   # mesurés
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
K="A:harmonicMinor:0"
r1=[[0,"b",3.6],[1,"h",.9],[2,"h",1.7]]; r2=[[0,"p",2.4],[2.5,"h",.5],[3,"h",.9]]; r3=[[0,"b",3.6],[.5,"h",1.4],[2,"h",.9],[3,"h",.9]]; r4=[[0,"b",3.6],[1.5,"h",1.4],[3,"h",.9]]
L=[("Am(maj7)","5-x-6-5-5-x",4,"0,0,1.9 2,7,1.9","0,0,1.4 1.5,7,.4 2,7,.9 3,0,.9",R(r1),R(r3),'0 E5 1|1 G#5 2.5 v','.5 C5 .5|1 E5 .5|1.5 G#5 2 v'),
   ("Am","5-x-7-5-5-x",4,"0,0,1.9 2,3,.9 3,-4,.9","0,0,1.4 1.5,3,.4 2,7,.9 3,-4,.9",R(r2),R(r4),'0 A5 2.5 v|3 B5 .5|3.5 C6 .5','0 A5 1.5 v|1.5 B5 .5|2 C6 1.5 v'),
   ("E7","x-7-6-7-5-x",4,"0,0,1.9 2,4,.9 3,7,.9","0,0,1.4 1.5,4,.4 2,7,.9 3,4,.9",R(r1),R(r2),'0 B5 1|1 G#5 .5|1.5 D5 .5|2 E5 .5|2.5 G#5 1 v','.5 E5 .5|1 B5 .5|1.5 G#5 2 v'),
   ("Am/E","x-7-7-5-5-x",4,"0,0,1.9 2,5,.9 3,8,.9","0,0,1.4 1.5,0,.4 2,5,.9 3,8,.9",R(r3),R(r1),'0 A5 2 v|2.5 E5 .5|3 C5 .5|3.5 E5 .5','0 A5 1|1 C6 .5|1.5 E6 2 v'),
   ("Dm","x-5-7-7-6-x",4,"0,0,1.9 2,-5,.9 3,-9,.9","0,0,1.4 1.5,3,.4 2,-5,.9 3,-9,.9",R(r1),R(r4),'0 F5 1|1 A5 .5|1.5 D6 2 v','0 D6 1|1 A5 .5|1.5 F5 2 v'),
   ("E7b9","x-7-6-7-6-x",4,"0,0,1.9 2,7,.9 3,4,.9","0,0,1.4 1.5,4,.4 2,7,.9 3,4,.9",R(r2),R(r3),'0 B5 1|1 F5 .5|1.5 G#5 2 v','.5 D5 .5|1 F5 .5|1.5 B5 .5|2 G#5 1.5 v'),
   ("Am","5-x-7-5-5-x",8,"0,0,1.9 2,7,1.9 4,3,1.9 6,0,1.9","0,0,1.4 1.5,3,.4 2,7,1.9 4,3,1.9 6,0,1.9",R(r3,r2),R(r4,r1),'0 A5 2.5 v|3 E5 .5|3.5 C5 .5|4 A4 3 v','0 A5 3 v|4 C6 .5|4.5 B5 .5|5 A5 2.5 v')]
OG=grille("cla-echharm-mineur",'lecons:{harmonique:2, cadences:2, voicings:2, modal:1}, root:"A", scale:"A:harmonicMinor:0", fondamentale:"nom", feel:"droit", intro:1, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"violon", soloGuitare:"nylon", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"uprightReel", basseHauteurReelle:true, '+NIV+',   /* v1943 */',
 "La mineur harmonique — le Sol# veut rentrer chez lui (Échelle harmonique 4/7)",63,"classique",
 "Le geste : corde de Ré. Case 6, c'est Sol#, ça se retient ; case 7, c'est La, ça rentre. Le même doigt le fait trois fois, sur des accords différents. Pour improviser : La mineur harmonique partout (La Si Do Ré Mi Fa Sol#). Tiens le Sol# tant que le doigt est en case 6, puis pose le La en même temps que lui.",
 [(n,v,K,b,RR(r1,r2),(B(b1),B(b2))) for (n,v,b,b1,b2,r1,r2,m1,m2) in L],[list(zip('ssggssg',[P(x[7]) for x in L])),list(zip('ggssggs',[P(x[8]) for x in L]))])
i=s.index('{id:"cla-echharm-mineur"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cla-echharm-mineur","v1943 : La mineur harmonique réécrite — le Sol# veut rentrer chez lui, violon et nylon (Classique)"],   // v1943\n')
s,n=re.subn(r'\n\["cla-echharm-mineur","v(?!1943)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"cla-echharm-mineur":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="cla-echharm-mineur ','const REFAITES="')
# le roulement de caisse claire (« fill » du 8e accord) ne joue plus sur un rythme sans batterie : il tombait dans la Gymnopédie de Satie, le Clair de lune…
s=rep(s,'function _fillNow(idx){','function _grooveABatterie(n){ const g=DRUM_GROOVES[n]; return !g || !g.drum || [g.drum,g.drumB].some(d=>d && Object.values(d).some(l=>Array.isArray(l) && l.length)); }   // v1943\nfunction _fillNow(idx){')
a='if(_fillNow(chordIdx) && bar===nBars-1 &&'; assert s.count(a)==2; s=s.replace(a,'if(_fillNow(chordIdx) && _grooveABatterie(_gridGrooveName(chord, sig)) && bar===nBars-1 &&')
s=rep(s,'>v1942 · 28/12</div>','>v1943 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
