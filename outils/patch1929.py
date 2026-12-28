# python3 outils/patch1929.py [base v1928] — v1929 : La locrien bb7, deux grilles sur les mêmes notes. Trois idées (planche et MP3) ; Jérémy : « A et C ».
# A « Un doigt à la fois » remplace l'ancienne (prog-echhmaj-locrien-bb7, Progressif ♩ 84) : La reste en basse, un seul doigt bouge à chaque accord : La dim7 → Fa 7 → Ré m7 → Ré 7 ; puis la main monte vers Si♭ et Do.
# C « La boîte à musique cassée » : nouvelle (cin-boite-musique-cassee, Cinéma, 6/8 ♩ 126), les mêmes notes entendues depuis Si♭ majeur harmonique ; clarinette et nylon.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIVA='rythmeDb:1.5, basseDb:-10.5, basseHarmoniques:-12, soloDb:-6, phraseDb:12'   # mesurés
NIVC='rythmeDb:11.5, basseDb:-1.8, basseHarmoniques:-12, soloDb:12.3, phraseDb:4.2'
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(a[3:]).replace('v','vib').replace('G','glissé')] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
# ---- A
def a1(a,h,z): return [[0,0,1.4],[1.5,a,.5],[2,0,.9],[3,h,.5],[3.5,z,.5]]
def a2(a,h,app): return [[0,0,.5],[.75,a,.25],[1,0,.5],[1.5,h,.5],[2,0,.5],[2.5,a,.5],[3,h,.5],[3.5,app,.5]]
SA="A:harmonicMajor:6"
A=[("Adim7","5-x-4-5-4-x",a1(6,3,6),a2(6,3,1),'0 A4 .5|.5 C5 .5|1 D#5 1.5 v|2.5 D5 .5|3 C5 1','0 D#5 1 v|'+run(1,'C5 D5 D#5 F5')+'|2 F#5 2 G v'),
   ("F7/A","5-x-3-5-4-x",a1(8,3,8),a2(8,3,1),'0 F5 2 v|2 D#5 .5|2.5 C5 .5|3 A4 1','0 F5 1 v|'+run(1,'D#5 F5 A5 C6')+'|2 D#6 1.5 v|3.5 C6 .5'),
   ("Dm7/A","5-x-3-5-3-x",a1(5,8,5),a2(5,8,1),'0 D5 .5|.5 F5 .5|1 A5 2 v|3 A#5 .5|3.5 A5 .5','0 D6 1.5 v|1.5 C6 .25|1.75 A#5 .25|2 A5 .5|2.5 F5 .5|3 D5 1'),
   ("D7/A","5-x-4-5-3-x",a1(5,9,0),a2(5,9,0),'0 F#5 2.5 v|2.5 A5 .5|3 C6 1 v',run(0,'D5 F#5 A5 C6')+'|1 D6 1.5 G v|2.5 C6 .5|3 A5 .5|3.5 F#5 .5'),
   ("Bbmaj7","6-x-7-7-6-x",a1(7,4,7),a2(7,4,-1),'0 D6 1.5 v|1.5 C6 .5|2 A#5 .5|2.5 F5 1.5 G v','0 F5 .5|.5 A5 .5|1 D6 1.5 v|'+run(2.5,'C6 A#5 A5 F5')+'|3.5 D5 .5'),
   ("Bbmaj7#5","6-x-7-7-7-x",a1(8,4,0),a2(8,4,0),'0 F#5 .5|.5 A#5 .5|1 D6 1.5 v|2.5 C6 .5|3 F#5 1','0 F#5 1 v|1 A#5 .5|1.5 D6 .5|2 C6 .5|2.5 D6 1.5 v'),
   ("Cm7b5","8-x-8-8-7-x",a1(6,10,6),a2(6,10,-2),'0 D#6 2 v|2 C6 .5|2.5 A#5 .5|3 F#5 1',run(0,'D#6 C6 A#5 C6')+'|1 D#6 .5|1.5 F#6 2 v|3.5 D#6 .5'),
   ("F7/C","8-x-7-8-6-x",a1(5,3,-2),a2(5,9,-2),'0 F5 .5|.5 A5 .5|1 C6 .5|1.5 D#6 1.5 v|3 C6 1','0 F6 1.5 v|1.5 D#6 .25|1.75 C6 .25|2 A5 .5|2.5 F5 .5|'+run(3,'D#5 F5 A5 C6'))]
OA=grille("prog-echhmaj-locrien-bb7",'lecons:{harmonique:3, immobile:3, modal:2, voicings:3}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseSon:"rudess", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1929 : réécrite */'%(SA,NIVA),
 "La locrien ♭♭7 — un doigt à la fois (Échelle majeure harmonique 7/7)",84,"progArp4",
 "Le geste : le La reste en basse, et d'un accord à l'autre un seul doigt bouge d'une case. Le diminué devient Fa 7, puis Ré m7, puis Ré 7. Ensuite la main monte vers Si♭ et Do. Pour improviser : La locrien ♭♭7 partout (La Si♭ Do Ré Mi♭ Fa Sol♭). Pose-toi sur la note du doigt qui vient de bouger : Mi♭, Fa, Ré, Fa#.",
 [(n,v,SA,4,'',(b1,b2)) for n,v,b1,b2,_,_ in A],[list(zip('ssssgggg',[P(x[4]) for x in A])),list(zip('ggggssss',[P(x[5]) for x in A]))])
# ---- C
def c1(x,y,z): return [[0,0,1.9],[2,x,.9],[3,y,1.9],[5,z,.9]]
def c2(a,h,app): return [[0,0,1.4],[1.5,a,.5],[2,h,.9],[3,0,1.4],[4.5,a,.5],[5,app,.9]]
SC="A#:harmonicMajor:0"
RF='riff:[[[0,"b",2.8],[0,"h",1.4],[1.5,"h",1.4]],[[0,"n",1.9,1],[.5,"n",1.9,2],[1,"n",1.4,3],[1.5,"n",1.4,2],[2,"n",.9,1],[2.5,"n",.5,2]]],'   # la main pose, puis la boîte égrène
C=[("Bb","6-x-8-7-6-x",c1(7,4,7),c2(7,4,-1),'0 D5 2 v|2 F5 1|3 A#5 3 v','0 A#4 .5|.5 D5 .5|1 F5 1|2 D5 1|3 A#5 3 v'),
   ("Ebm/Bb","6-x-8-8-7-x",c1(8,5,8),c2(8,5,-1),'0 F#5 2 v|2 F5 1|3 D#5 3 v','0 A#5 1|1 F#5 1|2 F5 1|3 F#5 1.5 v|4.5 D#5 1.5 v'),
   ("Bb","6-x-8-7-6-x",c1(7,4,0),c2(7,4,0),'0 F5 2|2 D5 1|3 A#4 3 v','0 D5 .5|.5 F5 .5|1 A#5 1|2 C6 1|3 D6 3 v'),
   ("Adim7","5-x-4-5-4-x",c1(6,3,-3),c2(6,3,-4),'0 C5 2 v|2 D#5 1|3 F#5 3 v','0 C6 1|1 A5 1|2 F#5 1|3 D#5 3 v'),
   ("Gbmaj7#5","x-9-8-7-6-x",c1(4,8,-1),c2(4,8,8),'0 D6 2 v|2 A#5 1|3 F#5 3 v','0 A#5 2 v|2 D6 1|3 F6 3 v'),
   ("Ebm","x-6-8-8-7-x",c1(7,3,2),c2(7,3,-9),'0 A#5 2 v|2 F#5 1|3 D#5 3 v','0 F#5 .5|.5 A#5 .5|1 D#6 2 v|3 D6 1|4 A#5 2 v'),
   ("F7","x-8-7-8-6-x",c1(7,4,4),c2(7,4,4),'0 F5 1|1 A5 1|2 C6 1|3 D#6 3 v','0 C6 1|1 D#6 1|2 C6 1|3 A5 1.5 v|4.5 F5 1.5 v'),
   ("Bb","6-x-8-7-6-x",c1(7,4,0),c2(7,4,-1),'0 D6 3 v|3 C6 1|4 A#5 2 v','0 D5 1|1 F5 1|2 A5 1|3 A#5 3 v')]
OC=grille("cin-boite-musique-cassee",'lecons:{harmonique:3, modal:2, cadences:2, voicings:1}, root:"A#", scale:"%s", fondamentale:"nom", sig:3, feel:"droit", intro:1, batterieDes:4, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"clarinette", soloGuitare:"nylon", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1929 : nouvelle */'%(SC,NIVC),
 "La boîte à musique cassée — Si♭ majeur harmonique",126,"berceuse",
 "Le geste : une berceuse en Si♭. Au 2e accord, deux doigts montent d'une case et la douceur se fissure ; au 3e, ils reviennent. Pour improviser : Si♭ majeur harmonique partout (Si♭ Do Ré Mi♭ Fa Sol♭ La), les mêmes notes que La locrien ♭♭7. Pose le Sol♭ sur Mi♭ m, puis laisse-le tomber sur le Fa.",
 [(n,v,SC,6,RF,(b1,b2)) for n,v,b1,b2,_,_ in C],[list(zip('ssssgggg',[P(x[4]) for x in C])),list(zip('ggggssss',[P(x[5]) for x in C]))])
i=s.index('{id:"prog-echhmaj-locrien-bb7"'); s=s[:i]+OA+s[fin_grille(s,i):]
i=s.index('{id:"cin-berceuse-chateau"'); z=fin_grille(s,i); s=s[:z]+',\n'+OC+s[z:]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["prog-echhmaj-locrien-bb7","v1929 : La locrien ♭♭7 réécrite — un doigt à la fois (Progressif)"],   // v1929\n["cin-boite-musique-cassee","v1929 : La boîte à musique cassée — Si♭ majeur harmonique, clarinette et nylon (Cinéma)"],   // v1929\n')
s,n=re.subn(r'\n\["prog-echhmaj-locrien-bb7","v\d+"\],','',s); assert n==1
s,n=re.subn(r'\n"prog-echhmaj-locrien-bb7":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="prog-echhmaj-locrien-bb7 ','const REFAITES="')
s=rep(s,'>v1928 · 28/12</div>','>v1929 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
