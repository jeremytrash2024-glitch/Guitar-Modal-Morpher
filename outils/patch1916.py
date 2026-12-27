# python3 outils/patch1916.py [base v1915] — v1916 : « La lydien #2 #6 » (cin-echhong-lydien-2-6, Cinéma) réécrite entièrement. Trois idées (planche et MP3) ; Jérémy : « A bien que C j'aime bien aussi. »
# Film d'espion : La m(maj7), La m7, La 7 (un seul doigt à la fois), puis La♭ maj7 (la forme descend, le Sol reste). ♩ 120, coups secs à contretemps. Guitare claire et sax : la même phrase, une seule note change, Sol# → Sol. À la fin du tour, la guitare s'arrête net et la basse reste seule.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:9.5, basseDb:-4, basseHarmoniques:-12, soloDb:7, phraseDb:6'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
T1=['0 E5 1|1 D#5 .5|1.5 E5 .5|2 G#5 2 v|4 A5 .5|4.5 G#5 .5|5 E5 .5|5.5 C5 2 v',
    '0 E5 1|1 D#5 .5|1.5 E5 .5|2 G5 2 v|4 A5 .5|4.5 G5 .5|5 E5 .5|5.5 C5 2 v',
    '0 C#5 .5|.5 E5 .5|1 G5 1|2 A5 .5|2.5 C#6 2.5 v|5 A5 .5|5.5 G5 2 v',
    '0 G5 1.5 v|1.5 D#5 .5|2 C5 .5|2.5 D#5 .5|3 G#5 .5|3.5 G5 1.5 v|5 D#5 .5|5.5 C5 .5']
T2=['0 A4 .5|.5 C5 .5|1 E5 .5|1.5 G#5 1.5 v|3 E5 .5|3.5 D#5 .5|4 E5 .5|4.5 C5 .5|5 A4 2.5 v',
    '0 A4 .5|.5 C5 .5|1 E5 .5|1.5 G5 1 v|2.5 A5 .5|'+run(3,'C6 A5 G5 E5')+'|4 D#5 .5|4.5 E5 .5|5 G5 .5|5.5 A5 2 v',
    '0 G5 1.5 v|1.5 E5 .5|2 C#5 .5|2.5 E5 .5|3 G5 .5|3.5 A5 1.5 v|5 G5 .5|5.5 E5 2 v',
    '0 D#6 1.5 v|1.5 C6 .5|2 G5 .5|2.5 D#5 .5|'+run(3,'C5 D#5 G5 G#5')+'|4 C6 .5|4.5 G5 1.5 v']
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
BA=[('0,0,1.5 1.5,7,.5 2.5,7,.5 3,11,1 4,0,1.5 5.5,7,.5 6.5,7,.5 7,11,.5','0,0,1 1,7,.5 1.5,11,.5 2.5,7,.5 3,3,1 4,0,1 5,-5,.5 5.5,0,.5 6,3,.5 6.5,7,.5 7,11,.5 7.5,7,.5'),
    ('0,0,1.5 1.5,7,.5 2.5,7,.5 3,10,1 4,0,1.5 5.5,7,.5 6.5,7,.5 7,3,.5', '0,0,1 1,7,.5 1.5,10,.5 2.5,7,.5 3,3,1 4,0,1 5,-5,.5 5.5,0,.5 6,3,.5 6.5,7,.5 7,10,.5 7.5,3,.5'),
    ('0,0,1.5 1.5,4,.5 2.5,7,.5 3,10,1 4,0,1.5 5.5,4,.5 6.5,7,.5 7,0,.5', '0,0,1 1,4,.5 1.5,7,.5 2.5,10,.5 3,7,1 4,0,1 5,4,.5 5.5,7,.5 6,10,.5 6.5,7,.5 7,4,.5 7.5,0,.5'),
    ('0,0,1.5 1.5,7,.5 2.5,7,.5 3,11,1 4,0,.5 5,7,.5 5.5,4,.5 6,7,.5 6.5,11,.5 7,7,.5 7.5,0,.5','0,0,1 1,7,.5 1.5,11,.5 2.5,7,.5 3,4,1 4,0,.5 4.5,0,.5 5,4,.5 5.5,7,.5 6,11,.5 6.5,7,.5 7,4,.5 7.5,0,.5')]
S1='[[0,"b",.4],[1,"h",.2],[1.5,"h",.5],[2.5,"b",.4],[3,"h",.2],[3.5,"h",.25]]'; S2='[[0,"b",.4],[1,"h",.2],[1.5,"h",.5],[2.5,"n",.4,1],[3,"n",.4,2],[3.5,"n",.27,3]]'; S3='[[0,"p",.2],[.5,"p",.25]]'
SC="A:hungarianMinor:5"
ACC=[("Am(maj7)","5-x-6-5-5-x"),("Am7","5-x-5-5-5-x"),("A7","5-x-5-6-5-x"),("Abmaj7","4-x-5-5-4-x")]
ph=[list(zip('gsgs',map(P,T1))),list(zip('sgsg',map(P,T2)))]
O=grille("cin-echhong-lydien-2-6",'lecons:{harmonique:3, immobile:2, modal:2, metrique:1}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:2, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1916 : réécrite */'%(SC,NIV),
 "La lydien #2 #6 — film d'espion (Échelle hongroise 1/7)",120,"espion",
 "Le geste : un seul doigt recule ou avance d'une case à chaque accord. Pour La♭ maj7, la forme descend d'une case et le Sol reste en place. Coups secs, à contretemps. Pour improviser : La lydien #2 #6 partout (La Do Do# Ré# Mi Sol Sol#). Joue une phrase, puis la même en changeant une seule note : Sol# sur le premier accord, Sol sur le deuxième.",
 [(n,v,SC,8,'riff:[%s,%s],'%(S1,S3 if i==3 else S2),(B(x),B(y))) for i,((n,v),(x,y)) in enumerate(zip(ACC,BA))],ph)
i=s.index('{id:"cin-echhong-lydien-2-6"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'cinePose:{label:','''espion:{label:"🕵️ Film d'espion (coups secs)", kit:"jazz",   // v1916
drum:{kick:[[0,.8],[2.5,.6]],snare:[[1,.4],[3,.45]],hihat:[[0,.3],[.5,.2],[1,.3],[1.5,.2],[2,.3],[2.5,.2],[3,.3],[3.5,.2]]},
drumB:{kick:[[0,.8],[1.5,.4],[2.5,.6]],snare:[[1,.4],[3,.45],[3.75,.2]],hihat:[[0,.3],[.5,.2],[1,.3],[1.5,.2],[2,.3],[2.5,.2],[3,.3],[3.5,.2]]},
guitar:{mode:"strum",hits:[[0,.4],[1,.2],[1.5,.5],[2.5,.4],[3,.2],[3.5,.25]]}},
cinePose:{label:''')
s=rep(s,'cinePose:"guitar",','cinePose:"guitar", espion:"guitar",')
s=rep(s,'["cinePose","Ballade posée","accords et relances"],','["cinePose","Ballade posée","accords et relances"],["espion","Film d\'espion","coups secs"],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cin-echhong-lydien-2-6","v1916 : La lydien #2 #6 réécrite — film d\'espion (Cinéma)"],   // v1916\n')
s,n=re.subn(r'\n\["cin-echhong-lydien-2-6","v\d+"\],','',s); assert n<=1
s,n=re.subn(r'\n"cin-echhong-lydien-2-6":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="cin-echhong-lydien-2-6 ','const REFAITES="')
s=rep(s,'>v1915 · 27/12</div>','>v1916 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
