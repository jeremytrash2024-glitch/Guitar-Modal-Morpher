# python3 outils/patch1913.py [base v1912] — v1913 : « La lydien augmenté » (cin-echmel-lydien-aug, Cinéma) réécrite entièrement. Jérémy : « à réécrire » ; trois idées envoyées (planche et MP3) ; « La B. J'aime bien la A aussi mais je préfère la B. »
# L'escalier : La à vide dessous, deux triades majeures (Do# et Si) sur les trois cordes aiguës, renversement après renversement, jusqu'en case 11, puis retour. 5/4, ♩ 138, électrique claire en arpèges.
# Instruments de la mélodie laissés à mon choix : synthé lead et guitare légèrement saturée, pour les détacher des arpèges clairs.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:1.5, basseDb:-5, basseHarmoniques:-12, soloDb:0.5, phraseDb:11'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
T1=['0 G#5 1.5 v|1.5 F5 .5|2 C#5 3 v',
    '0 D#5 .5|.5 F#5 1|1.5 B5 3 v',
    '0 C#6 1.5 v|1.5 B5 .5|2 G#5 1|3 F5 2 v',
    '0 F#5 .5|.5 B5 .5|1 D#6 3.5 v',
    '0 C#6 1|1 G#5 .5|1.5 B5 .5|2 C#6 3 v',
    '0 B5 1.5 v|1.5 A5 .5|2 F#5 3 v',
    '0 G#5 .5|.5 F5 .5|1 C#5 1|2 F5 3 v',
    '0 D#5 1.5 v|1.5 C#5 .5|2 B4 2.5 v']
T2=['0 C#5 .5|.5 F5 .5|1 G#5 .5|1.5 C#6 1.5 v|3 B5 .5|3.5 G#5 .5|4 F5 .5|4.5 G#5 .5',
    '0 F#5 .5|.5 B5 .5|1 D#6 1.5 v|2.5 C#6 .5|3 B5 .5|3.5 A5 .5|4 F#5 1',
    '0 G#5 .5|.5 C#6 .5|1 F6 2 v|'+run(3,'D#6 C#6 B5 G#5')+'|4 F5 1',
    run(0,'F#5 B5 D#6 B5')+'|1 F#6 2.5 v|3.5 D#6 .5|4 B5 1',
    '0 F6 1 v|1 D#6 .5|1.5 C#6 .5|'+run(2,'B5 C#6 B5 G#5')+'|3 F5 .5|3.5 G#5 .5|4 C#6 1',
    '0 D#6 1.5 v|1.5 B5 .5|2 A5 .5|2.5 F#5 .5|3 D#5 .5|3.5 F#5 .5|4 B5 1',
    '0 C#6 1|1 B5 .5|1.5 G#5 .5|2 F5 1.5 v|3.5 C#5 .5|4 F5 .5|4.5 G#5 .5',
    '0 F#5 1.5 v|1.5 D#5 .5|2 C#5 .5|2.5 D#5 .5|3 B4 1.5 v']
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
# le La en pédale sur 1 et 4 ; entre les deux, la basse monte puis redescend l'escalier elle aussi
BA=[('0,0,1.5 1.5,4,1 3,0,1 4,8,.5 4.5,11,.5','0,0,1 1,11,.5 1.5,12,1 3,0,.5 3.5,4,.5 4,8,.5 4.5,11,.5'),
    ('0,0,1.5 1.5,2,1 3,0,1 4,6,.5 4.5,9,.5', '0,0,1 1,9,.5 1.5,12,1 3,0,.5 3.5,2,.5 4,6,.5 4.5,9,.5'),
    ('0,0,1.5 1.5,8,1 3,0,1 4,8,.5 4.5,11,.5','0,0,1 1,8,.5 1.5,12,1 3,0,.5 3.5,4,.5 4,8,.5 4.5,11,.5'),
    ('0,0,1.5 1.5,6,1 3,0,1 4,9,.5 4.5,11,.5','0,0,1 1,6,.5 1.5,12,1 3,0,.5 3.5,6,.5 4,9,.5 4.5,11,.5'),
    ('0,0,1.5 1.5,8,1 3,0,1 4,11,.5 4.5,8,.5','0,0,1 1,11,.5 1.5,12,1 3,0,.5 3.5,11,.5 4,8,.5 4.5,4,.5'),
    ('0,0,1.5 1.5,6,1 3,0,1 4,9,.5 4.5,6,.5', '0,0,1 1,9,.5 1.5,12,1 3,0,.5 3.5,9,.5 4,6,.5 4.5,2,.5'),
    ('0,0,1.5 1.5,4,1 3,0,1 4,8,.5 4.5,4,.5', '0,0,1 1,8,.5 1.5,12,1 3,0,.5 3.5,8,.5 4,4,.5 4.5,2,.5'),
    ('0,0,1.5 1.5,2,1 3,0,1 4,2,.5 4.5,-1,.5','0,0,1 1,6,.5 1.5,12,1 3,0,.5 3.5,6,.5 4,2,.5 4.5,-1,.5')]
def arp(ordre): return '[[0,"b",2.7],'+','.join('[%s,"n",%s,%d]'%(('%g'%(.5+i*.5)),('%.2f'%min(1.3,(4.5-i*.5)/1.8)).rstrip('0'),k) for i,k in enumerate(ordre))+']'
M=arp([1,2,3,2,3,1,3,2,3]); D=arp([3,2,1,2,3,3,2,1,2]); Z='[[0,"b",2.7],[.5,"n",2.4,1],[1,"n",2.2,2],[1.5,"n",1.9,3]]'   # monte, descend, puis laisse sonner la dernière marche
SC="A:melodicMinor:2"
ACC=[("C#/A","x-0-x-6-6-4",M),("B/A","x-0-x-8-7-7",M),("C#/A","x-0-x-10-9-9",M),("B/A","x-0-x-11-12-11",M),("C#/A","x-0-x-10-9-9",D),("B/A","x-0-x-8-7-7",D),("C#/A","x-0-x-6-6-4",D),("B/A","x-0-x-4-4-2",Z)]
ph=[list(zip('ssggssgg',map(P,T1))),list(zip('ggssggss',map(P,T2)))]
O=grille("cin-echmel-lydien-aug",'lecons:{harmonique:3, modal:2, immobile:1, voicings:2}, root:"A", scale:"%s", fondamentale:"nom", sig:5, feel:"droit", intro:1, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"rudess", soloGuitare:"electric", soloSon:"legere", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1913 : réécrite */'%(SC,NIV),
 "La lydien augmenté — l'escalier (Échelle mélodique 1/7)",138,"escalier5",
 "Le geste : le La à vide sonne dessous, et une petite triade grimpe sur les trois cordes aiguës, Do# puis Si, marche par marche jusqu'en case 11. Ensuite, elle redescend. Pour improviser : La lydien augmenté partout (La Si Do# Ré# Fa Fa# Sol#). Sur Do#, vise le Fa (écrit Mi# sur le manche) ; sur Si, le Fa#. Un seul demi-ton, et ça s'ouvre.",
 [(n,v,SC,5,'riff:%s,'%r,(B(x),B(y))) for (n,v,r),(x,y) in zip(ACC,BA)],ph)
i=s.index('{id:"cin-echmel-lydien-aug"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'valseNylon:{label:','''escalier5:{label:"🪜 5/4 en arpèges (3 + 2)", kit:"rock", mesure:5,   // v1913
drum:{kick:[[0,.9],[1.5,.55],[3,.75]],snare:[[4,.6]],hihat:[[0,.4],[.5,.22],[1,.22],[1.5,.4],[2,.22],[2.5,.22],[3,.4],[3.5,.22],[4,.4],[4.5,.22]]},
drumB:{kick:[[0,.9],[1.5,.55],[3,.75],[3.5,.4]],snare:[[2.5,.2],[4,.6]],hihat:[[0,.4],[.5,.22],[1,.22],[1.5,.4],[2,.22],[3,.4],[3.5,.22],[4,.4]],hihatO:[[4.5,.3]]},
guitar:{mode:"arp",garderArp:true,arpTient:2,vel:0.6,arpOrdre:[0,1,2,3,2,3,1,3,2,3],hits:[[0],[.5],[1],[1.5],[2],[2.5],[3],[3.5],[4],[4.5]]}},
valseNylon:{label:''')
s=rep(s,'atmos3 valseNylon prog7','atmos3 valseNylon escalier5 prog7'); s=rep(s,'valseNylon:"guitar",','valseNylon:"guitar", escalier5:"guitar",')
s=rep(s,'["valseNylon","Valse nylon","3/4"],','["valseNylon","Valse nylon","3/4"],["escalier5","5/4 en arpèges",""],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cin-echmel-lydien-aug","v1913 : La lydien augmenté réécrite — l\'escalier, 5/4 en arpèges (Cinéma)"],   // v1913\n')
s,n=re.subn(r'\n\["cin-echmel-lydien-aug","v\d+"\],','',s); assert n<=1
s,n=re.subn(r'\n"cin-echmel-lydien-aug":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="cin-echmel-lydien-aug ','const REFAITES="')
s=rep(s,'>v1912 · 27/12</div>','>v1913 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
