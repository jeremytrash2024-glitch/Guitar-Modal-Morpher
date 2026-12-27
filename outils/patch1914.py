# python3 outils/patch1914.py [base v1913] — v1914 : « La lydien augmenté #2 » (cin-echhmaj-lydien-aug-2, Cinéma) réécrite entièrement. Jérémy, sur trois idées (planche et MP3) : « Un mélange de la C pour l'arrangement et le rendu et de la A pour l'idée d'accords et le solo. »
# De la A : La tenu, un doigt fait Do ou Do#, l'autre Fa ou Fa#, un seul bouge à la fois ; et sa mélodie, passée de 6/8 en 4/4. De la C : ♩ 72, nylon posée et relances, basse aux doigts, batterie légère, guitare claire.
# Ajouté : le shakuhachi répond à la guitare claire (proposé avec les idées, le même couple que La ultralocrien) ; un 2e tour écrit.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:12.5, basseDb:-3.5, basseHarmoniques:-12, soloDb:9.5, phraseDb:4'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
T1=['0 C5 1|1 F5 .5|1.5 A5 .5|2 C6 2 v',
    '0 C#6 1.5 v|1.5 A5 .5|2 F5 2 v',
    '0 F#5 1|1 G#5 .5|1.5 A5 .5|2 C#6 2 v',
    '0 C6 1.5 v|1.5 A5 .5|2 F#5 .5|2.5 D#5 .5|3 F#5 1',
    '0 F5 .5|.5 C5 .5|1 F5 .5|1.5 A5 .5|2 C6 1 v|3 A5 .5|3.5 F5 .5',
    '0 F#5 1|1 A5 .5|1.5 C6 .5|2 D#6 2 v',
    '0 C#6 1.5 v|1.5 A5 .5|2 F#5 .5|2.5 G#5 .5|3 A5 .5|3.5 C#6 .5',
    '0 C#6 1|1 A5 .5|1.5 F5 .5|2 C#5 1.5 v']
T2=['0 A5 1.5 v|1.5 C6 .5|2 A5 .5|2.5 F5 .5|3 C5 1',
    '0 C#5 1|1 F5 .5|1.5 A5 .5|2 C#6 2 v',
    '0 F#5 .5|.5 A5 .5|1 C#6 .5|1.5 F#6 1.5 v|3 C#6 .5|3.5 A5 .5',
    '0 C6 1|'+run(1,'A5 C6 D#6 C6')+'|2 A5 .5|2.5 F#5 1.5 v',
    '0 C6 1.5 v|1.5 A5 .5|2 F5 2 v',
    '0 F#5 1.5 v|1.5 A5 .5|2 C6 2 v',
    run(0,'C#5 F#5 A5 C#6')+'|1 F#5 1 v|'+run(2,'A5 G#5 F#5 G#5')+'|3 A5 1',
    '0 F5 1|1 A5 .5|1.5 C#6 .5|2 F6 1 v|3 C#6 .5']
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
# le La sur chaque premier temps ; la basse chante ensuite la note du doigt qui vient de bouger
BA=[('0,0,2.5 2.5,8,1 3.5,0,.5', '0,0,1.5 1.5,8,.5 2,12,1 3,8,.5 3.5,3,.5'),
    ('0,0,2.5 2.5,4,1 3.5,0,.5', '0,0,1.5 1.5,4,.5 2,12,1 3,8,.5 3.5,4,.5'),
    ('0,0,2.5 2.5,9,1 3.5,0,.5', '0,0,1.5 1.5,9,.5 2,12,1 3,9,.5 3.5,4,.5'),
    ('0,0,2.5 2.5,3,1 3.5,0,.5', '0,0,1.5 1.5,3,.5 2,12,1 3,9,.5 3.5,3,.5'),
    ('0,0,2.5 2.5,8,1 3.5,3,.5', '0,0,1.5 1.5,3,.5 2,8,1 3,12,.5 3.5,8,.5'),
    ('0,0,2.5 2.5,9,1 3.5,3,.5', '0,0,1.5 1.5,9,.5 2,12,1 3,3,.5 3.5,9,.5'),
    ('0,0,2.5 2.5,4,1 3.5,9,.5', '0,0,1.5 1.5,4,.5 2,9,1 3,12,.5 3.5,9,.5'),
    ('0,0,2.5 2.5,8,1 3.5,-1,.5','0,0,1.5 1.5,8,.5 2,12,1 3,4,.5 3.5,-1,.5')]
R1='[[0,"p",2.3],[2.5,"h",.4],[3.25,"h",.7]]'; R2='[[0,"b",3.8],[.5,"h",1.4],[2,"n",1.9,2],[2.5,"n",1.4,3],[3,"n",.9,1]]'; R3='[[0,"b",3.8],[.5,"h",3.3]]'
SC="A:harmonicMajor:5"
F,AU,FM,FD=("F/A","x-0-7-5-6-x"),("Aaug","x-0-7-6-6-x"),("F#m/A","x-0-7-6-7-x"),("F#dim/A","x-0-7-5-7-x")
ACC=[F,AU,FM,FD,F,FD,FM,AU]
ph=[list(zip('ggssggss',map(P,T1))),list(zip('ssggssgg',map(P,T2)))]
O=grille("cin-echhmaj-lydien-aug-2",'lecons:{harmonique:3, immobile:3, modal:2, voicings:2}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"shakuhachi", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1914 : réécrite */'%(SC,NIV),
 "La lydien augmenté #2 — deux doigts, quatre accords (Échelle majeure harm. 1/7)",72,"cinePose",
 "Le geste : le La ne bouge pas. Un doigt fait Do ou Do#, l'autre Fa ou Fa#, et un seul bouge à la fois. Ça tourne dans un sens, puis dans l'autre. Pour improviser : La lydien augmenté #2 partout (La Do Do# Ré# Fa Fa# Sol#). Suis le doigt qui vient de bouger : sa note est toujours la bonne. Sur le manche, Do est écrit Si# et Fa, Mi#.",
 [(n,v,SC,4,'riff:%s,'%(R3 if i==7 else (R1,R2)[i%2]),(B(x),B(y))) for i,((n,v),(x,y)) in enumerate(zip(ACC,BA))],ph)
i=s.index('{id:"cin-echhmaj-lydien-aug-2"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'escalier5:{label:','''cinePose:{label:"🎬 Ballade posée (accords et relances)", kit:"jazz",   // v1914 : la batterie d'atmosPose, avec une 2e mesure plus vide
drum:{kick:[[0,.6],[2.5,.4]],hihat:[[0,.24],[1,.34],[1.5,.18],[3,.34]]},
drumB:{kick:[[0,.5]],snare:[[3,.16]],hihat:[[1,.3],[2.5,.18],[3,.3]]},
guitar:{mode:"strum",hits:[[0,2.3],[2.5,.4],[3.25,.7]]}},
escalier5:{label:''')
s=rep(s,'valseNylon escalier5 prog7','valseNylon escalier5 cinePose prog7'); s=rep(s,'escalier5:"guitar",','escalier5:"guitar", cinePose:"guitar",')
s=rep(s,'["escalier5","5/4 en arpèges",""],','["escalier5","5/4 en arpèges",""],["cinePose","Ballade posée","accords et relances"],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cin-echhmaj-lydien-aug-2","v1914 : La lydien augmenté #2 réécrite — deux doigts, quatre accords (Cinéma)"],   // v1914\n')
s,n=re.subn(r'\n\["cin-echhmaj-lydien-aug-2","v\d+"\],','',s); assert n<=1
s,n=re.subn(r'\n"cin-echhmaj-lydien-aug-2":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="cin-echhmaj-lydien-aug-2 ','const REFAITES="')
s=rep(s,'>v1913 · 27/12</div>','>v1914 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
