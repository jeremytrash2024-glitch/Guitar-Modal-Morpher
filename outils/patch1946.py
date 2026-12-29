# python3 outils/patch1946.py [base v1945] — v1946 : « la ronde des six » rallongée (Jérémy : « elle tourne très vite en rond »). La ronde (24 temps) puis un pont de quatre accords de 8 temps : 35 s par tour au lieu de 15.
# Dans le pont, la note immobile (la basse en La) bouge enfin : Fa# Fa Ré Do#, puis retour au La ; la main continue par petits pas. Formes déjà validées : Fa# m x-9-7-6-7-x, Fa x-8-7-5-6-x, Ré m x-5-7-7-6-x ; Do# aug x-4-7-6-6-x. La batterie entre au pont. Le sommet (Fa#6) passe au début du pont, au 2e tour.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:2.4, basseDb:-7.2, basseHarmoniques:-12, soloDb:-5, phraseDb:12.4'   # mesurés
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
def deux(f,x,y,z,w): return f(x,y)+[[t+4,n,d] for t,n,d in f(z,w)]
L=[("F/A","5-x-7-5-6-x",4,(-4,-1),'0 C5 2.5 v|3 F5 .5|3.5 A4 .5','0 F5 .5|.5 A5 .5|1 C6 2 v|3 A5 .5|3.5 C6 .5'),
   ("Aaug","5-x-7-6-6-x",4,(-4,4),'0 C#5 2 v|2.5 F5 .5|3 A5 .5|3.5 G#5 .5','0 C#6 1 v|1 A5 .5|1.5 F5 .5|2 A5 .25|2.25 C#6 .25|2.5 D6 .5|3 C#6 .5|3.5 A5 .5'),
   ("Dm/A","5-x-7-7-6-x",4,(5,3),'0 A5 1|1 C6 .5|1.5 D6 2 v','0 D6 2 v|2 C#6 .25|2.25 D6 .25|2.5 A5 1 v|3.5 F5 .5'),
   ("D/A","5-x-7-7-7-x",4,(5,4),'0 D6 .5|.5 C#6 .5|1 A5 1|2 F#5 1.5 v','0 D6 .5|.5 A5 .5|1 F#5 1|2 A5 .5|2.5 D6 1 v'),
   ("F#m/A","5-x-7-6-7-x",4,(-3,-1),'.5 F#5 .5|1 G#5 .5|1.5 A5 .5|2 C#6 1.5 v','0 C#6 1.5 v|1.5 A5 .5|2 G#5 .5|2.5 F#5 1 v'),
   ("F#dim/A","5-x-7-5-7-x",4,(3,-1),'0 C6 1.5 v|1.5 A5 .5|2 F#5 1|3 G#5 .5|3.5 A5 .5','0 C6 1 v|1 A5 .25|1.25 G#5 .25|1.5 F#5 .5|2 A5 .5|2.5 C6 .5|3 G#5 .5|3.5 A5 .5'),
   ("F#m","x-9-7-6-7-x",8,(7,3,3,-1),'0 C#6 3 v|3.5 A5 .5|4 F#5 1|5 G#5 .5|5.5 A5 2 v','0 C#6 1 v|1 D6 .5|1.5 F#6 2.5 v|4.5 D6 .5|5 C#6 .5|5.5 A5 2 v'),
   ("F","x-8-7-5-6-x",8,(4,7,7,8),'0 C6 2.5 v|3 A5 .5|3.5 C6 .5|4 F5 3 v|7.5 G#5 .5','0 F5 .5|.5 A5 .5|1 C6 2.5 v|4 D6 .5|4.5 C6 .5|5 A5 .25|5.25 C6 .25|5.5 F6 2 v'),
   ("Dm","x-5-7-7-6-x",8,(-5,-9,-5,0),'0 A5 1|1 F5 1|2 D6 3 v|5.5 C#6 .5|6 A5 1.5 v','0 D6 2.5 v|3 C#6 .5|3.5 D6 .5|4 F6 1.5 v|6 D6 .5|6.5 A5 1 v'),
   ("C#aug","x-4-7-6-6-x",8,(-4,-8,-4,-5),'0 C#6 2.5 v|3 D6 .5|3.5 C#6 .5|4 A5 .5|4.5 G#5 .5|5 F5 2.5 v','0 F6 1 v|1 C#6 .5|1.5 A5 .5|2 C#6 2 v|4.5 G#5 .5|5 A5 .5|5.5 C#6 2 v')]
bs=lambda f,q: f(*q) if len(q)==2 else deux(f,*q)
OG=grille("prog-echhong-ionien-5-2",'lecons:{immobile:3, voicings:3, modal:2}, root:"A", scale:"A:hungarianMinor:2", fondamentale:"nom", feel:"droit", intro:1, batterieDes:6, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1946 */',
 "La ionien #5 #2 — la ronde des six (Échelle hongroise 2/7)",96,"progArp4",
 "Le geste : dans la ronde, un seul doigt bouge à chaque accord, et le La reste en bas. Puis vient le pont : la main continue ses petits pas, et c'est la basse qui descend, Fa#, Fa, Ré, Do#, avant de rentrer sur le La. Pour improviser : La ionien #5 #2 partout (La Do Do# Ré Fa Fa# Sol#). Tiens la note qui vient de bouger.",
 [(n,v,K,b,"",(bs(b1,q),bs(b2,q))) for (n,v,b,q,m1,m2) in L],[list(zip('sssgggsgsg',[P(x[4]) for x in L])),list(zip('gggsssgsgs',[P(x[5]) for x in L]))])
i=s.index('{id:"prog-echhong-ionien-5-2"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'"v1945 : La ionien #5 #2 réécrite — la ronde des six, synthé lead et guitare saturée (Progressif)"','"v1946 : La ionien #5 #2 réécrite — la ronde des six et son pont, synthé lead et guitare saturée (Progressif)"')
s=rep(s,'>v1945 · 29/12</div>','>v1946 · 29/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
