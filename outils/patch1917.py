# python3 outils/patch1917.py [base v1916] — v1917 : La locrien bb3 bb7, deux grilles au lieu d'une (Cinéma). Trois idées (planche et MP3) ; Jérémy : « On peut faire la A et la B ? »
# A « Le compte à rebours » : remplace cin-echhong-locrien-bb3-bb7. La à vide en croches comme une horloge, Ré → Ré m → Si♭ → Mi♭ m au-dessus. À la fin du tour, l'horloge reste seule.
# B « La berceuse du château » : nouvelle, cin-berceuse-chateau. Les mêmes notes vues de leur vraie maison, Mi♭ mineur hongrois ; 6/8 à la nylon, la même forme glisse entre Si et Si♭.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIVA='rythmeDb:9, basseDb:-4, basseHarmoniques:-12, soloDb:9, phraseDb:4'   # mesurés
NIVB='rythmeDb:11.5, basseDb:-4.5, basseHarmoniques:-12, soloDb:11, phraseDb:6.5'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
# ---- A
A1=['1 A4 .5|1.5 D5 .5|2 F#5 2 v|4.5 D5 .5|5 F#5 .5|5.5 A5 2.5 v',
    '0 F5 2.5 v|2.5 D5 .5|3 A4 1|4.5 D5 .5|5 F5 .5|5.5 A5 2 v',
    '0 A#5 2.5 v|2.5 A5 .5|3 F5 1|4 D5 .5|4.5 F5 .5|5 A#5 3 v',
    '0 F#5 1|1 A#5 1|2 D#6 2 v|4 D6 .5|4.5 A#5 .5|5 A5 .5|5.5 F#5 2 v']
A2=['0 A5 1.5 v|1.5 F#5 .5|2 D5 1|3 F#5 .5|3.5 A5 .5|4 D6 2.5 v|6.5 A5 .5|7 F#5 1',
    run(0,'D5 F5 A5 D6')+'|1 F6 2 v|3 D6 .5|3.5 A#5 .5|4 A5 .5|4.5 F5 .5|5 D5 .5|5.5 F5 2 v',
    '0 D6 1.5 v|1.5 A#5 .5|2 F5 1|3 A#5 .5|3.5 B5 .5|4 A#5 2 v|6 F5 1|7 D5 1',
    '0 F#5 .5|.5 A#5 .5|1 D#6 .5|1.5 F#6 1.5 v|'+run(3,'F6 D#6 D6 A#5')+'|4 A5 .5|4.5 A#5 .5|5 F#5 1|6 D#5 1.5 v']
AB=[('0,0,1.5 2,0,1 3,9,1 4,0,1.5 6,0,.5 6.5,5,.5 7,9,1','0,0,1 1.5,5,.5 2,9,1 3,12,1 4,0,1 5,9,.5 5.5,5,.5 6,0,.5 6.5,5,.5 7,9,.5 7.5,8,.5'),
    ('0,0,1.5 2,0,1 3,8,1 4,0,1.5 6,0,.5 6.5,5,.5 7,8,1','0,0,1 1.5,5,.5 2,8,1 3,12,1 4,0,1 5,8,.5 5.5,5,.5 6,0,.5 6.5,5,.5 7,8,.5 7.5,5,.5'),
    ('0,0,1.5 2,0,1 3,5,1 4,0,1.5 6,0,.5 6.5,5,.5 7,8,1','0,0,1 1.5,5,.5 2,8,1 3,13,1 4,0,1 5,8,.5 5.5,5,.5 6,0,.5 6.5,1,.5 7,5,.5 7.5,8,.5'),
    ('0,0,1.5 2,0,1 3,6,1 4,0,1.5 6,0,.5 6.5,6,.5 7,1,1','0,0,1 1.5,6,.5 2,9,1 3,13,1 4,0,1 5,9,.5 5.5,6,.5 6,0,.5 6.5,9,.5 7,6,.5 7.5,1,.5')]
tic=lambda l:'['+','.join('[%s,%s]'%('%g'%b,x) for b,x in l)+']'
K=lambda b:(b,'"b",.2'); H1=tic([K(0),K(.5),(1,'"h",.25'),K(1.5),K(2),K(2.5),(3,'"h",.25'),K(3.5)]); H2=tic([K(0),K(.5),(1,'"h",.25'),K(1.5),(2,'"n",1,3'),(2.5,'"n",.7,2'),(3,'"n",.5,1'),K(3.5)]); H3=tic([K(i*.5) for i in range(8)])
SA="A:hungarianMinor:3"; CA=[("D/A","x-0-7-7-7-x"),("Dm/A","x-0-7-7-6-x"),("Bb/A","x-0-8-7-6-x"),("Ebm/A","x-0-8-8-7-x")]
OA=grille("cin-echhong-locrien-bb3-bb7",'lecons:{harmonique:3, immobile:3, modal:2, voicings:1}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:2, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"shakuhachi", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1917 : réécrite */'%(SA,NIVA),
 "La locrien ♭♭3 ♭♭7 — le compte à rebours (Échelle hongroise 7/7)",92,"horloge",
 "Le geste : le La à vide bat en croches, comme une horloge. Trois doigts restent groupés entre les cases 6 et 8 : Ré, puis un doigt recule et c'est Ré m, puis Si♭, puis Mi♭ m. Pour improviser : La locrien ♭♭3 ♭♭7 partout (La Si♭ Si Ré Mi♭ Fa Sol♭). Sur Ré, vise le Fa# (écrit Sol♭) ; sur Ré m, laisse-le tomber sur le Fa.",
 [(n,v,SA,8,'riff:[%s,%s],'%(H1,H3 if i==3 else H2),(B(x),B(y))) for i,((n,v),(x,y)) in enumerate(zip(CA,AB))],[list(zip('gsgs',map(P,A1))),list(zip('sgsg',map(P,A2)))])
# ---- B
B1=['0 D#5 1.5|1.5 F5 .5|2 F#5 1|3 D#5 3 v',
    '0 D5 1|1 F5 .5|1.5 F#5 .5|2 F5 1|3 D5 3 v',
    '0 D#5 1|1 F#5 1|2 B5 1|3 D#6 2 v|5 B5 1',
    '0 A#5 1.5 v|1.5 A5 .5|2 F5 1|3 D5 2.5 v',
    '0 F#5 1|1 F5 .5|1.5 F#5 .5|2 D#5 1|3 A#4 2.5 v',
    '0 B4 1|1 D#5 .5|1.5 F5 .5|2 F#5 1|3 D#5 2.5 v',
    '0 F5 1|1 A#5 1|2 D6 2 v|4 A#5 1|5 F5 1',
    '0 D#6 1|1 D6 .5|1.5 A#5 .5|2 D#5 1|3 F#5 2.5 v']
B2=['0 A#5 .5|.5 F#5 .5|1 D#5 .5|1.5 F#5 .5|2 A#5 1|3 D#6 3 v',
    '0 D6 1|1 D#6 .5|1.5 D6 .5|2 A#5 1|3 F5 .5|3.5 D6 .5|4 F6 2 v',
    '0 F#5 1.5 v|1.5 D#5 .5|2 B4 1|3 F#5 2.5 v',
    '0 F5 1|1 D5 .5|1.5 D#5 .5|2 D5 1|3 A#4 2.5 v',
    '0 A#4 .5|.5 D#5 .5|1 F5 .5|1.5 F#5 .5|2 A5 .5|2.5 A#5 .5|3 D#6 3 v',
    '0 D#6 1.5 v|1.5 D6 .5|2 B5 1|3 F#5 3 v',
    '0 A#4 1|1 D5 1|2 F5 1|3 F#5 .5|3.5 F5 1.5 v|5 D5 1',
    '0 D#5 1|1 F5 .5|1.5 F#5 .5|2 D5 1|3 F#5 2.5 v']
e='0,0,1.5 1.5,-5,1 3,0,1.5 4.5,3,1'; q='0,0,1.5 1.5,7,1 3,0,1.5 4.5,4,1'
e2='0,0,1 1,-5,.5 1.5,3,.5 2,7,1 3,0,1 4,3,.5 4.5,7,.5 5,%d,1'; q2='0,0,1 1,7,.5 1.5,12,.5 2,7,1 3,0,1 4,4,.5 4.5,7,.5 5,%d,1'
BB=[(e,e2%-4),(q,q2%0),(q,q2%0),(q,q2%4),(e,e2%-5),(q,q2%0),(q,q2%4),(e,e2%-1)]   # l'accord suivant est amené par un demi-ton
def bm(o): return '[[0,"b",2.8],'+','.join('[%g,"n",%g,%d]'%(.5+i*.5,min(1.3,2.5-i*.5),k) for i,k in enumerate(o))+']'
M='[%s,%s]'%(bm([1,2,3,2,1]),bm([3,2,1,2,3])); Z='[%s,[[0,"b",2.8],[.5,"n",2.4,1],[1,"n",1.9,2],[1.5,"n",1.4,3]]]'%bm([1,2,3,2,1])
SB="D#:hungarianMinor:0"; E_,S_,I_=("Ebm","x-6-8-8-7-x"),("Bb","6-x-8-7-6-x"),("B","7-x-9-8-7-x")
CB=[E_,S_,I_,S_,E_,I_,S_,("Ebm(maj7)","x-6-8-7-7-x")]
OB=grille("cin-berceuse-chateau",'lecons:{harmonique:3, modal:2, cadences:2, voicings:1}, root:"D#", scale:"%s", fondamentale:"nom", sig:3, feel:"droit", intro:1, batterieDes:4, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"nylon", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1917 : nouvelle */'%(SB,NIVB),
 "La berceuse du château — Mi♭ mineur hongrois",126,"berceuse",
 "Le geste : la même forme glisse d'une case entre Si et Si♭, et retourne toujours à Mi♭ m, sans quitter les cases 6 à 9. Au dernier accord, un seul doigt recule. Pour improviser : Mi♭ mineur hongrois partout (Mi♭ Fa Sol♭ La Si♭ Si Ré), les mêmes notes que La locrien ♭♭3 ♭♭7. Sur Si, pose le Ré# ; sur Si♭, laisse-le tomber sur le Ré.",
 [(n,v,SB,6,'riff:%s,'%(Z if i==7 else M),(B(x),B(y))) for i,((n,v),(x,y)) in enumerate(zip(CB,BB))],[list(zip('ssggssgg',map(P,B1))),list(zip('ggssggss',map(P,B2)))])
i=s.index('{id:"cin-echhong-locrien-bb3-bb7"'); s=s[:i]+OA+',\n'+OB+s[fin_grille(s,i):]
s=rep(s,'espion:{label:','''horloge:{label:"⏱️ L'horloge (le grave bat en croches)", kit:"jazz",   // v1917
drum:{kick:[[0,.7],[2.5,.4]],snare:[[3,.2]],hihat:[[0,.42],[1,.26],[2,.36],[3,.26]]},
drumB:{kick:[[0,.7],[1.5,.4]],snare:[[3,.2],[3.5,.14]],hihat:[[0,.42],[1,.26],[2,.36],[3,.26]]},
guitar:{mode:"strum",hits:[[0,.5],[1,.4],[2,.5],[3,.4]]}},
berceuse:{label:"🏰 Berceuse 6/8 (boîte à musique)", kit:"jazz", mesure:3,   // v1917
drum:{kick:[[0,.6]],snare:[[1.5,.16]],hihat:[[0,.22],[1.5,.22],[2.5,.14]]},
drumB:{kick:[[0,.6],[2.5,.3]],snare:[[1.5,.2]],hihat:[[0,.22],[1,.14],[1.5,.22]]},
guitar:{mode:"strum",hits:[[0,1.4],[1.5,1.4]]}},
espion:{label:''')
s=rep(s,'espion:"guitar",','espion:"guitar", horloge:"guitar", berceuse:"guitar",')
s=rep(s,'["espion","Film d\'espion","coups secs"],','["espion","Film d\'espion","coups secs"],["horloge","L\'horloge",""],["berceuse","Berceuse 6/8",""],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cin-berceuse-chateau","v1917 : La berceuse du château — Mi♭ mineur hongrois, nylon et sax (Cinéma)"],   // v1917\n["cin-echhong-locrien-bb3-bb7","v1917 : La locrien ♭♭3 ♭♭7 réécrite — le compte à rebours (Cinéma)"],   // v1917\n')
s,n=re.subn(r'\n\["cin-echhong-locrien-bb3-bb7","v\d+"\],','',s); assert n<=1
s,n=re.subn(r'\n"cin-echhong-locrien-bb3-bb7":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="cin-echhong-locrien-bb3-bb7 ','const REFAITES="')
s=rep(s,'>v1916 · 27/12</div>','>v1917 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
