# python3 outils/patch1921.py [base v1920] — v1921 : La locrien #6 réécrite, « la basse saute » (prog-echharm-locrien-6, Progressif ♩ 92). Trois idées (planche et MP3) ; Jérémy : « B, sans hésiter ».
# Trois doigts restent, seule la basse saute La → Mi♭ (le triton du locrien) ; puis un doigt descend de Sol à Fa# (la #6) et la basse refait le même saut. Rythme rockGrave : la corde grave, puis le reste.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:8.5, basseDb:-10.5, basseHarmoniques:-12, soloDb:-5.5, phraseDb:12.5'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(a[3:]).replace('v','vib').replace('G','glissé')] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
def B2(o,a,b,c,app): return [[0,0,.5],[.75,o,.25],[1.5,0,.5],[2,a,.5],[2.5,b,.5],[3,c,.5],[3.5,app,.5]]
S="A:harmonicMinor:1"
R1='riff:[[[0,"b",.5],[.5,"h",1],[1.5,"b",.5],[2,"h",1],[3,"b",.5],[3.5,"h",.5]]],'; R2='riff:[[[0,"b",.5],[.5,"h",1],[1.5,"b",.5],[2,"h",1],[3,"n",1,1],[3.5,"n",.5,2]]],'
L=[("Am7b5","5-x-5-5-4-x",R1,"0,0,1 1.5,0,1 3,6,.5 3.5,5,.5",B2(12,3,6,3,5),
    '0 D#5 1 v|1 C5 .5|1.5 D5 .5|2 D#5 .5|2.5 G5 1.5 v','0 A4 .5|.5 C5 .5|1 D#5 1.5 G v|'+run(2.5,'D5 C5 D5 D#5')+'|3.5 G5 .5'),
   ("Cm/Eb","x-6-5-5-4-x",R2,"0,0,1 1.5,0,1 3,4,.5 3.5,-5,.5",B2(4,9,4,0,-5),
    '0 G5 .5|.5 D#5 .5|1 C5 1|2 D#5 .5|2.5 C6 1.5 v','0 C6 1.5 v|1.5 A#5 .25|1.75 A5 .25|2 G5 .5|2.5 D#5 .5|3 G5 1'),
   ("Adim7","5-x-4-5-4-x",R1,"0,0,1 1.5,0,1 3,6,.5 3.5,5,.5",B2(12,9,6,3,5),
    '0 D#5 1 v|1 C5 .5|1.5 D5 .5|2 D#5 .5|2.5 F#5 1.5 v','0 F#5 1.5 v|1.5 G5 .25|1.75 F#5 .25|2 D#5 .5|2.5 C5 .5|'+run(3,'A4 C5 D#5 F#5')),
   ("D#dim","x-6-4-5-4-x",R2,"0,0,1 1.5,0,1 3,3,.5 3.5,-9,.5",B2(3,9,6,3,-9),
    '0 F#5 .5|.5 D#5 .5|1 C5 1|2 F#5 .5|2.5 A5 .5|3 C6 1 v',run(0,'A5 C6')+'|.5 D#6 1.5 v|'+run(2,'C6 A5 F#5 A5')+'|3 C6 1 v'),
   ("Gm","3-x-5-3-3-x",R1,"0,0,1 1.5,0,1 3,7,.5 3.5,0,.5",B2(12,7,3,7,0),
    run(0,'D5 G5')+'|.5 A#5 .5|1 D6 1.5 G v|2.5 C6 .5|3 A#5 .5|3.5 A5 .5','0 A#5 .5|.5 C6 .5|1 D6 1 v|'+run(2,'C6 A#5 A5 G5')+'|3 A#5 1'),
   ("D/F#","2-x-4-2-3-x",R1,"0,0,1 1.5,0,1 3,3,.5 3.5,8,.5",B2(12,3,8,3,8),
    '0 F#5 1|1 A5 .5|1.5 D6 1.5 v|3 C6 .5|3.5 A5 .5','0 A5 .5|.5 F#5 .5|1 D5 .5|1.5 F#5 .5|2 A5 .5|2.5 D6 1.5 v'),
   ("Ebmaj7","x-6-5-3-3-x",R1,"0,0,1 1.5,0,1 3,7,.5 3.5,0,.5",B2(4,7,4,7,0),
    '0 A#5 1 v|1 G5 .5|1.5 D#5 .5|2 G5 .5|2.5 A#5 .5|3 D#6 1 v',run(0,'D#5 G5 A#5 D6')+'|1 D#6 1.5 v|2.5 D6 .5|3 A#5 1'),
   ("D7","x-5-4-5-3-x",R2,"0,0,1 1.5,0,1 3,7,.5 3.5,-4,.5",B2(12,7,10,7,-4),
    '0 D6 .5|.5 C6 .5|1 A5 .5|1.5 F#5 .5|2 D#5 .5|2.5 D5 1.5 v','0 C6 .5|.5 D6 .5|1 F#6 1.5 v|'+run(2.5,'D6 C6 A5 F#5')+'|3.5 D5 .5')]
O=grille("prog-echharm-locrien-6",'lecons:{harmonique:3, basses:3, immobile:3, modal:2, voicings:1}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseSon:"rudess", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1921 : réécrite */'%(S,NIV),
 "La locrien #6 — la basse saute (Échelle harmonique 6/7)",92,"rockGrave",
 "Le geste : trois doigts restent, seule la basse saute de La à Mi♭. Puis un doigt descend de Sol à Fa#, et la basse refait le même saut. La corde grave d'abord, puis le reste de l'accord. Pour improviser : La locrien #6 partout (La Si♭ Do Ré Mi♭ Fa# Sol). Tiens le Sol sur La m7♭5, puis laisse-le tomber sur le Fa# quand le doigt descend.",
 [(n,v,S,4,r,(B(b1),b2)) for n,v,r,b1,b2,_,_ in L],[list(zip('ssssgggg',[P(x[5]) for x in L])),list(zip('ggggssss',[P(x[6]) for x in L]))])
i=s.index('{id:"prog-echharm-locrien-6"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["prog-echharm-locrien-6","v1921 : La locrien #6 réécrite — la basse saute (Progressif)"],   // v1921\n')
s,n=re.subn(r'\n\["prog-echharm-locrien-6","v\d+"\],','',s); assert n==1
s,n=re.subn(r'\n"prog-echharm-locrien-6":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="prog-echharm-locrien-6 ','const REFAITES="')
s=rep(s,'>v1920 · 27/12</div>','>v1921 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
