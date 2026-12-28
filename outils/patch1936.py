# python3 outils/patch1936.py [base v1935] — v1936 : « La dorien b5 — un chagrin en Sol majeur » (jz-echhmaj-dorien-b5, Jazz swing ♩ 138). Trois idées (planche et MP3) ; Jérémy : « B ».
# Un seul doigt raconte tout, corde de Si : Mi♭ (case 4) sur La m7♭5, Ré 7♭9, Do m(maj7) ; Ré (case 3) sur Sol maj7. Chaque mélodie de Sol maj7 commence sur ce Ré. Violon et guitare claire, contrebasse qui marche.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:8.4, basseDb:15, basseHarmoniques:-12, soloDb:7.4, phraseDb:12.7'   # mesurés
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
K="A:harmonicMajor:1"
D1="0,0,.9 1,-2,.9 2,-5,.9 3,-8,.9"
L=[("Am7b5","5-x-5-5-4-x",4,"0,0,.9 1,-2,.9 2,3,.9 3,6,.9",W(N(0,3,10,6),2,10,9),R([[0,"h",.9],[1.5,"h",.4]]),R([[.5,"h",.4],[1.5,"p",1.6]]),
     '0 A5 .5|.5 C6 1|1.5 D#6 2.5 v','.5 D#5 .5|1 G5 .5|1.5 C6 1 v|2.5 A5 .5|3 G5 .5|3.5 D#5 .5'),
   ("D7b9","x-5-4-5-4-x",4,D1,W(N(0,4,-2,-8),2,-2,-3),R([[1.5,"h",.4],[2.5,"h",1.2]]),R([[0,"h",.4],[2.5,"h",.9]]),
     '0 C6 .5|.5 A5 .5|1 F#5 1.5 v|2.5 D#5 1|3.5 D5 .5','0 F#5 .5|.5 A5 .5|1 C6 .5|1.5 D#6 1.5 v|3 C6 .5|3.5 A5 .5'),
   ("Gmaj7","3-x-4-4-3-x",8,"0,0,.9 1,4,.9 2,7,.9 3,11,.9 4,12,.9 5,11,.9 6,7,.9 7,4,.9",W(N(0,4,7,12,7,4,5,4),3,12,11),R([[.5,"h",.4],[1.5,"p",1.8]],[[1.5,"h",.4],[3.5,"h",.4]]),R([[0,"p",1.4],[2.5,"h",.4]],[[.5,"h",.4],[1.5,"h",1.2]]),
     '0 D5 1.5 v|1.5 F#5 .5|2 G5 .5|2.5 B5 2.5 v|5.5 A5 .5|6 G5 .5|6.5 D5 1.5 v','0 D6 1.5 v|1.5 B5 .5|2 D6 .5|2.5 F#6 2 v|4.5 D6 .5|5 B5 .5|5.5 A5 .5|6 G5 1.5 v'),
   ("Cm(maj7)","x-3-5-4-4-x",4,"0,0,.9 1,3,.9 2,7,.9 3,3,.9",W(N(0,3,7,3),2,7,6),R([[0,"h",.4],[1.5,"p",2]]),R([[1.5,"h",.4],[2.5,"h",1.2]]),
     '.5 G5 .5|1 B5 .5|1.5 D#6 2.5 v','0 D#5 .5|.5 G5 .5|1 B5 .5|1.5 C6 1 v|2.5 B5 .5|3 G5 .5|3.5 D#5 .5'),
   ("D7b9","x-5-4-5-4-x",4,D1,W(N(0,-2,-5,-8),1,-2,-3),R([[.5,"h",.4],[2.5,"h",1.2]]),R([[0,"h",.4],[1.5,"p",1.8]]),
     '0 C6 .5|.5 A5 .5|1 F#5 .5|1.5 D#5 2 v|3.5 C5 .5','0 F#5 .5|.5 A5 .5|1 C6 1|2 D#6 1.5 v|3.5 C6 .5'),
   ("Gmaj7","3-x-4-4-3-x",8,"0,0,.9 1,4,.9 2,7,.9 3,11,.9 4,12,.9 5,7,.9 6,4,.9 7,0,.9",W(N(0,4,7,11,12,7,4,0),5,7,5),R([[0,"p",1.4],[2.5,"h",.4]],[[1.5,"p",2.2]]),R([[.5,"h",.4],[1.5,"p",1.8]],[[.5,"h",.4],[2.5,"h",.4]]),
     '0 D5 2.5 v|3 B5 .5|3.5 A5 .5|4 B5 .5|4.5 D6 2.5 v','0 D5 .5|.5 F#5 .5|1 G5 .5|1.5 B5 2 v|4 A5 .5|4.5 F#5 .5|5 D5 2 v')]
OG=grille("jz-echhmaj-dorien-b5",'lecons:{harmonique:3, cadences:3, voicings:2, modal:1}, root:"A", scale:"A:harmonicMajor:1", fondamentale:"nom", feel:"shuffle", intro:1, batterieDes:3, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"violon", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"uprightReel", basseHauteurReelle:true, '+NIV+',   /* v1936 */',
 "La dorien b5 — un chagrin en Sol majeur (Échelle majeure harm. 5/7)",138,"jazz",
 "Le geste : écoute le doigt de la corde de Si. Case 4, c'est Mi♭ : La m7♭5, Ré 7♭9, Do m(maj7), le chagrin. Il recule d'une case, sur le Ré, et c'est Sol majeur. Pour improviser : La dorien b5 partout (La Si Do Ré Mi♭ Fa# Sol). Tiens le Mi♭ sur les accords sombres et laisse-le tomber sur le Ré quand Sol arrive.",
 [(n,v,K,b,RR(r1,r2),(B(b1),b2)) for (n,v,b,b1,b2,r1,r2,m1,m2) in L],[list(zip('ssgsgs',[P(x[7]) for x in L])),list(zip('ggsgsg',[P(x[8]) for x in L]))])
i=s.index('{id:"jz-echhmaj-dorien-b5"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["jz-echhmaj-dorien-b5","v1936 : La dorien b5 réécrite — un chagrin en Sol majeur, swing, violon et guitare (Jazz)"],   // v1936\n')
s,n=re.subn(r'\n\["jz-echhmaj-dorien-b5","v(?!1936)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"jz-echhmaj-dorien-b5":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="jz-echhmaj-dorien-b5 ','const REFAITES="')
s=rep(s,'>v1935 · 28/12</div>','>v1936 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
