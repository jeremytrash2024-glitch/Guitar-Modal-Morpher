# python3 outils/patch1945.py [base v1944] — v1945 : « La ionien #5 #2 — la ronde des six » (prog-echhong-ionien-5-2, Progressif ♩ 96, arpèges). 1re des 7 échelles à réécrire. Trois idées (planche et MP3) ; Jérémy : « A ».
# Six accords, un seul doigt bouge à chaque fois, boucle comprise : corde de Sol Do Do# Ré, corde de Si Fa → Fa#, corde de Sol Do# Do, corde de Si Fa# → Fa. La mélodie tient la note qui vient de bouger, aux deux tours. Au 2e tour, le Fa6 puis le Fa#6.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:2.4, basseDb:-5.8, basseHarmoniques:-12, soloDb:-6.1, phraseDb:12.4'   # mesurés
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
K="A:hungarianMinor:2"
def b1(x,y): return B(f"0,0,1.4 1.5,0,.4 2,{x},.9 3,{y},.9")
def b2(x,y): return B(f"0,0,.9 1,0,.4 1.5,0,.4 2,{x},.9 3,{y},.9")
L=[("F/A","5-x-7-5-6-x",(-4,-1),'0 A4 .5|.5 C5 .5|1 F5 2.5 v','0 C5 .5|.5 A5 .5|1 F5 1.5 v|2.5 A5 .5|3 C6 .5'),
   ("Aaug","5-x-7-6-6-x",(-4,4),'0 C#5 2 v|2.5 F5 .5|3 A5 .5|3.5 G#5 .5','0 C#6 1 v|1 A5 .5|1.5 F5 .5|2 A5 .25|2.25 C#6 .25|2.5 D6 .5|3 C#6 .5|3.5 A5 .5'),
   ("Dm/A","5-x-7-7-6-x",(5,3),'0 A5 1|1 C6 .5|1.5 D6 2 v','0 D6 2 v|2 C#6 .25|2.25 D6 .25|2.5 F6 1 v|3.5 D6 .5'),
   ("D/A","5-x-7-7-7-x",(5,4),'0 D6 .5|.5 C#6 .5|1 A5 1|2 F#5 1.5 v','0 F#6 2 v|2.5 D6 .5|3 C#6 .5|3.5 A5 .5'),
   ("F#m/A","5-x-7-6-7-x",(-3,-1),'.5 F#5 .5|1 G#5 .5|1.5 A5 .5|2 C#6 1.5 v','0 C#6 1.5 v|1.5 A5 .5|2 G#5 .5|2.5 F#5 1 v'),
   ("F#dim/A","5-x-7-5-7-x",(3,-1),'0 C6 1.5 v|1.5 A5 .5|2 F#5 1|3 G#5 .5|3.5 A5 .5','0 C6 1 v|1 A5 .25|1.25 G#5 .25|1.5 F#5 .5|2 A5 .5|2.5 C6 .5|3 G#5 .5|3.5 A5 .5')]
OG=grille("prog-echhong-ionien-5-2",'lecons:{immobile:3, voicings:3, modal:2}, root:"A", scale:"A:hungarianMinor:2", fondamentale:"nom", feel:"droit", intro:1, batterieDes:3, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1945 */',
 "La ionien #5 #2 — la ronde des six (Échelle hongroise 2/7)",96,"progArp4",
 "Le geste : six accords, un seul doigt bouge à chaque fois. Il monte Do, Do#, Ré sur la corde de Sol, passe à Fa# sur la corde de Si, et revient par le même chemin. La ronde se referme seule. Pour improviser : La ionien #5 #2 partout (La Do Do# Ré Fa Fa# Sol#). Tiens la note qui vient de bouger, puis glisse vers la suivante.",
 [(n,v,K,4,"",(b1(*q),b2(*q))) for (n,v,q,m1,m2) in L],[list(zip('sssggg',[P(x[3]) for x in L])),list(zip('gggsss',[P(x[4]) for x in L]))])
i=s.index('{id:"prog-echhong-ionien-5-2"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["prog-echhong-ionien-5-2","v1945 : La ionien #5 #2 réécrite — la ronde des six, synthé lead et guitare saturée (Progressif)"],   // v1945\n')
s,n=re.subn(r'\n\["prog-echhong-ionien-5-2","v(?!1945)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"prog-echhong-ionien-5-2":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="prog-echhong-ionien-5-2 ','const REFAITES="')
s=rep(s,'>v1944 · 28/12</div>','>v1945 · 29/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
