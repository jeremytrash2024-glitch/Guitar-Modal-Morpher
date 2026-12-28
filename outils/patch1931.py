# python3 outils/patch1931.py [base v1930] — v1931 : La mineur mélodique, deux grilles jazz. Jérémy sur l'ancienne : « un exemple de grille que j'aime pas. Dès le début ça sonne programmé » (accord plaqué pareil à chaque mesure, basse et mélodie improvisées par l'app) ;
# trois idées (planche et MP3) ; son choix : « A et B ». A « film noir » remplace l'ancienne (jz-echmel-melodique, swing lent ♩ 76) : la contrebasse parle, la guitare répond à côté du temps. B « La valse de minuit » : nouvelle (jz-valse-minuit, 3/4 ♩ 144).
# Moteur : riff2 = la guitare rythmique joue autrement un tour sur deux (comme basseLigne2 et soloEcrit2).
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIVA='rythmeDb:11.3, basseDb:12, basseHarmoniques:-12, soloDb:10, phraseDb:7.8'   # mesurés
NIVB='rythmeDb:12, basseDb:13, basseHarmoniques:-12, soloDb:9, phraseDb:4.5'
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(a[3:]).replace('v','vib').replace('G','glissé')] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
def N(*n): return [[i,x,.9] for i,x in enumerate(n)]                      # une note par temps
def W(l,i,x,y): return [n for n in l if n[0]!=i][:i]+[[i,x,.5],[i+.5,y,.4]]+[n for n in l if n[0]>i]   # deux croches au temps i
def R(*m): return json.dumps(list(m),separators=(',',':'))
def RR(a,b): return 'riff:%s, riff2:%s, '%(a,b)
S="A:melodicMinor:0"
Am7=("Am(maj7)","5-x-6-5-5-x"); Am6=("Am6","5-x-4-5-5-x"); D9=("D9","x-5-4-5-5-x"); Bm7=("Bm7","7-x-7-7-7-x"); E9=("E9","x-7-6-7-7-x"); Gs=("G#m7b5","4-x-4-4-3-x")
# ---- A : film noir
A=[(Am7,B("0,0,1 1,3,.5 1.5,7,2 4,0,1.5 5.5,7,.5 6,3,1 7,4,.9"),W(N(0,3,7,9,12,9,3,4),2,7,9),
    R([[1.5,"p",2.3]],[[1.5,"h",.4],[2.5,"p",1.3]]),R([[.5,"h",.4],[1.5,"p",1.8]],[[1.5,"p",2.3]]),
    '1.5 E5 .5|2 G#5 1.5 v|3.5 F#5 .5|4 E5 .5|4.5 C5 2.5 v','.5 C5 .5|1 E5 .5|1.5 G#5 .5|2 B5 .5|2.5 C6 1.5 v|4.5 B5 .5|5 G#5 .5|5.5 E5 2 v'),
   (D9,B("0,0,1 1,4,.5 1.5,7,2 4,0,1.5 5.5,4,.5 6,0,1 7,-2,.9"),W(N(0,4,7,10,12,7,0,-2),5,10,7),
    R([[.5,"h",.4],[1.5,"p",2.2]],[[2.5,"h",1.3]]),R([[1.5,"p",2.3]],[[.5,"h",.4],[1.5,"h",.4],[2.5,"p",1.3]]),
    '.5 E5 .5|1 F#5 .5|1.5 A5 1|2.5 C6 1.5 v|5 B5 .5|5.5 A5 .5|6 F#5 1.5 v','.5 F#5 .5|1 A5 .5|1.5 G#5 .5|2 F#5 .5|2.5 E5 1.5 v|4.5 C5 .5|5 D5 .5|5.5 F#5 2 v'),
   (Bm7,B("0,0,1 1,3,.5 1.5,7,2 4,0,1.5 5.5,3,.5 6,-2,1 7,-6,.9"),W(N(0,3,7,10,12,7,-2,-6),3,10,9),
    R([[1.5,"p",2.3]],[[.5,"h",.4],[1.5,"p",1.5]]),R([[.5,"p",.9],[2.5,"p",1.3]],[[1.5,"p",2.2]]),
    '1.5 D5 .5|2 F#5 .5|2.5 A5 1.5 v|4.5 G#5 .5|5 F#5 .5|5.5 D5 2 v','0 B5 1.5 v|1.5 C6 .5|2 B5 .5|2.5 A5 1|4.5 F#5 .5|5 A5 .5|5.5 B5 .5|6 D6 1.5 v'),
   (E9,B("0,0,1 1,4,.5 1.5,7,2 4,12,1 5,10,1 6,7,1 7,4,.9"),W(N(0,4,7,10,12,10,7,4),1,4,5),
    R([[1.5,"p",1.3],[3.5,"h",.4]],[[.5,"p",1.2]]),R([[1.5,"p",2.2]],[[.5,"h",.4],[1.5,"h",.4]]),
    '.5 B5 .5|1 G#5 .5|1.5 F#5 .5|2 E5 2 v|5.5 D5 .5|6 E5 .5|6.5 G#5 1.5 v','.5 G#5 .5|1 F#5 .5|1.5 E5 .5|2 D5 .5|2.5 B4 1.5 v|5.5 D5 .5|6 E5 .5|6.5 F#5 .5|7 G#5 1 v')]
OA=grille("jz-echmel-melodique",'lecons:{melodique:3, basses:2, cadences:2, voicings:2}, root:"A", scale:"%s", fondamentale:"nom", feel:"shuffle", intro:1, batterieDes:2, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseSon:"sax", phraseAuto:true, soloAuto:true, basseSon:"uprightReel", basseHauteurReelle:true, %s,   /* v1931 : réécrite */'%(S,NIVA),
 "La mineur mélodique — film noir (Échelle mélodique 3/7)",76,"swingLent",
 "Le geste : laisse la contrebasse parler sur le 1, réponds à côté du temps, puis tais-toi. Ré 9 et Mi 9 sont la même forme, deux cases plus haut. Pour improviser : La mineur mélodique partout (La Si Do Ré Mi Fa# Sol#). Pose le Sol# sur La m(maj7), le Fa# sur Ré 9, et laisse des trous.",
 [(n,v,S,8,RR(r1,r2),(b1,b2)) for (n,v),b1,b2,r1,r2,_,_ in A],[list(zip('sgsg',[P(x[5]) for x in A])),list(zip('gsgs',[P(x[6]) for x in A]))])
# ---- B : la valse
def bv(q,z): return B("0,0,2.4 2.5,0,.4 3,%d,1.9 5,%d,.9"%(q,z))
V1=R([[0,"b",2.8],[1.5,"h",1.3]],[[.5,"h",.4],[2,"h",.9]]); V2=R([[0,"b",2.8],[1,"h",.4],[2.5,"h",.4]],[[0,"h",1.4]]); V3=R([[0,"b",2.8],[1.5,"h",1.3]],[[1.5,"h",1.2]]); VF=R([[0,"b",2.8],[1.5,"h",1.3]],[[0,"p",2.5]])
V4=R([[0,"b",2.8],[1,"h",.4],[1.5,"h",1.3]],[[1.5,"h",1.3]]); V5=R([[0,"b",2.8],[1.5,"h",.4],[2.5,"h",.4]],[[.5,"h",1.3]]); V6=R([[0,"b",2.8],[.5,"h",1.2]],[[0,"h",.4],[1.5,"h",1.3]])
C=[(Am6,bv(7,3),N(0,7,9,12,7,3),V1,V4,'0 E5 2.5 v|2.5 F#5 .5|3 C5 2.5 v','0 C5 .5|.5 E5 .5|1 F#5 .5|1.5 A5 1|2.5 B5 .5|3 C6 2.5 v'),
   (Bm7,bv(7,-3),N(0,3,7,10,7,-3),V3,V5,'1 D5 .5|1.5 F#5 1|2.5 A5 .5|3 F#5 2.5 v','0 D6 1.5 v|1.5 B5 .5|2 A5 .5|2.5 F#5 .5|3 B5 2.5 v'),
   (Am6,bv(7,4),N(0,3,7,9,7,4),V2,V6,'.5 C5 .5|1 E5 .5|1.5 F#5 1|2.5 A5 3 v','.5 E5 .5|1 A5 .5|1.5 C6 1|2.5 B5 .5|3 A5 2.5 v'),
   (D9,bv(4,-5),N(0,4,7,12,4,-5),V3,V4,'0 C6 1.5 v|1.5 A5 .5|2 F#5 1|3 E5 2.5 v','0 F#5 .5|.5 A5 .5|1 C6 1|2 E6 1|3 D6 2.5 v'),
   (Gs,bv(6,-3),N(0,3,6,10,6,-3),V1,V5,'0 B5 1.5 v|1.5 G#5 1|2.5 F#5 .5|3 D5 2.5 v','0 D6 1.5 v|1.5 B5 .5|2 G#5 1|3 F#5 2.5 v'),
   (E9,bv(7,4),N(0,4,7,10,7,4),V2,V6,'1 E5 .5|1.5 G#5 1|2.5 B5 .5|3 D6 2.5 v','0 G#5 .5|.5 B5 .5|1 D6 .5|1.5 F#6 3 v|5 E6 .5'),
   (Am7,bv(7,3),N(0,3,7,11,7,-1),V1,V4,'0 C6 2.5 v|2.5 B5 .5|3 G#5 2.5 v','0 E6 1.5 v|1.5 C6 .5|2 B5 1|3 G#5 2.5 v'),
   (Am6,bv(9,-1),N(0,7,9,12,9,-1),VF,V3,'1 F#5 .5|1.5 E5 1|2.5 C5 .5|3 A4 2.5 v','0 F#5 1.5 v|1.5 E5 .5|2 C5 1|3 A4 1.5 v|5 B4 .5')]
OC=grille("jz-valse-minuit",'lecons:{melodique:3, cadences:2, metrique:2, voicings:2}, root:"A", scale:"%s", fondamentale:"nom", sig:3, feel:"shuffle", intro:1, batterieDes:4, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"clarinette", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"uprightReel", basseHauteurReelle:true, %s,   /* v1931 : nouvelle */'%(S,NIVB),
 "La valse de minuit — La mineur mélodique",144,"valseNylon",
 "Le geste : La m6 est la maison, tu pars et tu reviens. La basse donne le 1, l'accord tombe après. Pour improviser : La mineur mélodique partout (La Si Do Ré Mi Fa# Sol#). Pose-toi sur le Fa# quand tu es à la maison ; garde le Sol# pour Mi 9 et La m(maj7).",
 [(n,v,S,6,RR(r1,r2),(b1,b2)) for (n,v),b1,b2,r1,r2,_,_ in C],[list(zip('ssggssgg',[P(x[5]) for x in C])),list(zip('ggssggss',[P(x[6]) for x in C]))])
i=s.index('{id:"jz-echmel-melodique"'); s=s[:i]+OA+',\n'+OC+s[fin_grille(s,i):]
# ---- moteur : riff2
s=rep(s,'function _scheduleGuitarBar(barStartTime,','''// v1931 — riff2 : un tour sur deux, la guitare rythmique joue sa variante (même compte des tours que basseLigne2)
function _riffDuTour(gr,chord,idx){ if(!chord || !Array.isArray(chord.riff2) || !gr || !gr.chords || !gr.chords.length) return chord; const t=Math.floor(idx/gr.chords.length)-(gr.intro|0); return t%2===1 ? Object.assign({},chord,{riff:chord.riff2}) : chord; }
function _scheduleGuitarBar(barStartTime,''')
s=rep(s,'_gridGrooveName(chord, sig), barIdx, chord, g.beats, beatSec, g.bar, chordBeats);','_gridGrooveName(chord, sig), barIdx, _riffDuTour(gr,chord,chordIdx), g.beats, beatSec, g.bar, chordBeats);')
s=rep(s,'_gridGrooveName(chord, sig), barIdx, chord, barBeats, beatSec, bar, chordBeats);','_gridGrooveName(chord, sig), barIdx, _riffDuTour(gr,chord,chordIdx), barBeats, beatSec, bar, chordBeats);')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["jz-echmel-melodique","v1931 : La mineur mélodique réécrite — film noir (Jazz)"],   // v1931\n["jz-valse-minuit","v1931 : La valse de minuit — clarinette, nylon et contrebasse (Jazz)"],   // v1931\n')
s,n=re.subn(r'\n\["jz-echmel-melodique","v\d+"\],','',s); assert n==1
s,n=re.subn(r'\n"jz-echmel-melodique":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'const REFAITES="jz-echmel-melodique ','const REFAITES="')
s=rep(s,'>v1930 · 28/12</div>','>v1931 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
