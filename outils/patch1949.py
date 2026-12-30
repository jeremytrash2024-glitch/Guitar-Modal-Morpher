# python3 outils/patch1949.py [base v1948] — v1949 : « le serpent à sept temps » rallongé (Jérémy : « Celle-ci est très bien. Si tu peux ajouter de quoi la rallonger c'est bien parce que je m'habitue vite aux patterns »).
# 1. Deuxième partie de six accords à 4 temps (48 temps) : la main reste cases 5 à 8, la basse marche Ré Fa La Si♭ Ré Mi. 54 s par tour au lieu de 32. 2. Troisième mélodie (phrase3 + soloEcrit3) : clarinette et guitare dans le même accord. Rythmique et basse alternent toujours sur deux tours : six tours avant une répétition exacte.
# 3. Moteur : soloEcrit3 (le Solo du 3e tour, quand il y a phrase3) ; melodieDes:N (la mélodie n'entre qu'au N+1e accord du lancement, à la place d'un tour entier d'intro). Nouveau rythme metalOuvert.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:8, basseDb:-2.8, basseHarmoniques:-12, soloDb:-7, phraseDb:4.3, jeuVivant:true'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
MOTS={'v':'vib','t':'tiré½','T':'tiré','l':'lâché½','g':'glissé½','G':'glissé','f':'fantôme','F':'fort'}
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(MOTS[z] for z in a[3:])] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
def N(*n): return [[i,x,.9] for i,x in enumerate(n)]
def W(l,i,x,y): return l[:i]+[[i,x,.5],[i+.5,y,.4]]+l[i+1:]
def R(*m): return json.dumps(list(m),separators=(',',':'))
def RR(a,b): return 'riff:%s, riff2:%s, '%(a,b)
K="A:2"
S1=R([0,"b",.5],[.5,"h",.9],[1.5,"b",.5],[2,"h",.4],[2.5,"h",.9]); S2=R([0,"b",1.4],[1.5,"h",.4],[2,"h",.4],[2.5,"h",.9])
S3=R([0,"b",.5],[.5,"h",.9],[1.5,"h",.4],[2,"b",.5],[2.5,"h",.4],[3,"h",.4]); S4=R([0,"b",.5],[.5,"h",.4],[1,"h",.4],[1.5,"b",.5],[2,"h",1.4])
P1=R([0,"p",2.3],[2.5,"h",.9]); P2=R([0,"b",.5],[.5,"h",1.9],[2.5,"h",.9])
RA=RR('[%s,%s]'%(S1,S2),'[%s,%s]'%(S3,S4)); RP=RR('[%s,%s]'%(P1,P2),'[%s,%s]'%(P2,S4))
def bas(x,y): return (B(f"0,0,1.4 1.5,0,.9 2.5,{x},.4 3,0,.4 3.5,0,1.4 5,0,.9 6,{y},.9"),
                      B(f"0,0,.5 .5,12,.4 1,0,.4 1.5,0,.5 2,{x},.4 2.5,0,.9 3.5,0,.5 4,12,.4 4.5,0,.4 5,0,.5 5.5,{x},.4 6,0,.4 6.5,{y},.4"))
L=[("Am","x-0-7-5-5-x",RA,(1,-2),'0 E5 1.25 v|1.5 F5 .5|2 E5 .5|2.5 D5 .5|3 C5 .5|3.5 A#4 .5|4 A4 2.5 v','0 A4 .25 f|.25 C5 .25|.5 E5 .5|1 A5 2.25 l v|3.5 G5 .5|4 E5 .5|4.5 C5 2.25 v'),
   ("Bb/A","x-0-8-7-6-x",RA,(1,-2),'0 F5 1.25 v|1.5 G5 .5|2 F5 .5|2.5 E5 .5|3 D5 .5|3.5 C5 .5|4 A#4 2.5 v','0 D5 .5|.5 F5 .5|1 A#5 1.75 t v|3 A5 .25|3.25 A#5 .25|3.5 A5 .5|4 F5 .5|4.5 D5 2.25 v'),
   ("C/A","x-0-10-9-8-x",RA,(3,1),'0 G5 1.25 v|1.5 A5 .5|2 G5 .5|2.5 F5 .5|3 E5 .5|3.5 D5 .5|4 C5 2.5 v','0 E5 .5|.5 G5 .5|1 C6 2 v|3.5 A#5 .5|4 C6 .5|4.5 G5 2 v'),
   ("Bb/A","x-0-8-7-6-x",RA,(1,-2),'.5 D5 .5|1 F5 .5|1.5 A#5 2.5 t v|4.5 A5 .5|5 F5 .5|5.5 D5 1.25 v','.5 A#5 .5|1 D6 1.75 v|3 C6 .5|3.5 A#5 .5|4 A5 .5|4.5 F5 2 v'),
   ("Am","x-0-7-5-5-x",RA,(1,-2),'0 A5 1.25 v|1.5 A#5 .5|2 A5 .5|2.5 G5 .5|3 E5 .5|3.5 F5 .5|4 E5 2.5 v','0 E5 .25|.25 F5 .25|.5 E5 .5|1 C6 2 G v|3.5 D6 .5|4 C6 .5|4.5 A5 2 l v'),
   ("Gm/A","x-0-5-3-3-x",RA,(-2,1),'0 G5 1.25 v|1.5 F5 .5|2 D5 .5|2.5 C5 .5|3 D5 .5|3.5 A#4 2.5 v','.5 A#5 .5|1 D6 1.5 G v|2.5 C6 .5|3 A#5 .5|3.5 G5 .5|4 F5 .5|4.5 D5 2 v'),
   ("Am","x-0-7-5-5-x",RA,(1,-2),'0 E5 .5|.5 A5 .5|1 C6 2 v|3.5 A#5 .5|4 A5 2.5 l v','0 C5 .5|.5 E5 .5|1 A5 1.5 v|2.5 A#5 .5|3 A5 .5|3.5 E5 3 v'),
   ("Bb/A","x-0-8-7-6-x",RA,(1,-2),'0 D6 1.5 G v|1.5 C6 .5|2 A#5 .5|2.5 A5 .5|3 F5 .5|3.5 D5 .5|4 F5 .5|4.5 A#5 2 t v','0 F5 1.25 v|1.5 D5 .5|2 F5 .5|2.5 A5 .5|3 A#5 2 v|5.5 D6 1.25 v'),
   ("Gm","3-x-5-3-3-x",RP,(3,2),'.5 A#4 .5|1 D5 .5|1.5 G5 2.5 G v|4.5 F5 .5|5 D5 .5|5.5 A#4 1.25 v','0 D6 2 v|2.5 C6 .5|3 A#5 .5|3.5 G5 2.5 v'),
   ("Bb","6-x-8-7-6-x",RP,(-5,2),'0 D5 1.25 v|1.5 F5 .5|2 A#5 2 v|4.5 A5 .5|5 F5 .5|5.5 D5 1.25 v','.5 D6 .5|1 F6 2.5 g v F|3.75 D6 .5|4.25 C6 .25|4.5 A#5 2.25 t v')]
def b4(q,x): return (B(f"0,0,2.4 2.5,0,.4 3,{q},.9 4,0,2.4 6.5,{q},.4 7,{x},.9"),
                     B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,{q},.4 3.5,0,.4 4,0,.9 5,0,.4 5.5,{q},.9 6.5,0,.4 7,{x},.9"))
O='sig:4,groove:"metalOuvert",'
L4=[("Dm","x-5-7-7-6-x",O,(7,-7),'0 A4 .5|.5 D5 .5|1 F5 2.5 v|4 E5 .5|4.5 F5 .5|5 A5 2.5 v','.5 A5 .5|1 D6 2.5 v|4 C6 .5|4.5 A#5 .5|5 A5 2.5 v'),
    ("F","x-8-7-5-6-x",O,(7,2),'0 C6 2.5 v|3 A#5 .5|3.5 A5 .5|4 F5 1 v|5.5 G5 .5|6 A5 1.5 G v','0 F5 .5|.5 G5 .5|1 A5 1.5 v|3 C6 2 v|5.5 A5 .5|6 F5 1.5 v'),
    ("Am7","5-x-5-5-5-x",O,(7,0),'0 G5 2 v|2.5 E5 .5|3 D5 .5|3.5 C5 2 v|6 D5 .5|6.5 E5 1.25 v','0 E5 .5|.5 G5 .5|1 C6 2 G v|3.5 A#5 .5|4 A5 .5|4.5 G5 .5|5 E5 2.25 v'),
    ("Bbmaj7","6-x-7-7-6-x",O,(7,2),'0 F5 1 v|1 E5 .5|1.5 D5 2 v|4 C5 .5|4.5 A#4 2.5 v','.5 D5 .5|1 F5 .5|1.5 A5 .5|2 A#5 2 t v|4.5 A5 .5|5 F5 .5|5.5 D5 2 v'),
    ("Dm","x-5-7-7-6-x",O,(7,-9),'.5 D5 .5|1 F5 .5|1.5 A5 .5|2 D6 2.5 G v|5 C6 .5|5.5 A5 1.75 v','0 F5 2 v|2.5 E5 .5|3 D5 .5|3.5 A4 1.5 v|5.5 D5 .5|6 F5 1.75 v'),
    ("Em7b5","x-7-8-7-8-x",O,(3,6),'0 A#5 1.5 v|1.5 A5 .5|2 G5 1 v|3.5 F5 .5|4 E5 2 v|6.5 D5 .5|7 A#4 .75','0 G5 .5|.5 A#5 .5|1 D6 2 G v|3.5 C6 .5|4 A#5 2 t v|6.5 G5 .5|7 F5 .5|7.5 E5 .5')]
# 3e tour : (clarinette, guitare) dans chaque accord
T3=[('0 A4 .5|.5 A#4 .5|1 A4 .5|1.5 E5 1.75 v','3.5 A4 .5|4 A#4 .5|4.5 A4 .5|5 E5 1.75 v'),
    ('0 A#4 .5|.5 D5 .5|1 C5 .5|1.5 F5 1.75 v','3.5 A#4 .5|4 D5 .5|4.5 F5 .5|5 A#5 1.75 t v'),
    ('0 C5 .5|.5 E5 .5|1 D5 .5|1.5 G5 1.75 v','3.5 C5 .5|4 E5 .5|4.5 G5 .5|5 C6 1.75 G v'),
    ('0 D6 1 v|1 C6 .5|1.5 A#5 1.5 v','3.5 D6 1 v|4.5 C6 .5|5 A#5 .5|5.5 F5 1.25 v'),
    ('0 E5 .25|.25 F5 .25|.5 E5 .5|1 C5 .5|1.5 A4 1.75 v','3.5 E5 .25|3.75 F5 .25|4 E5 .5|4.5 A5 .5|5 C6 1.75 v'),
    ('0 A#5 .5|.5 A5 .5|1 G5 2 v','3.5 A#5 .5|4 A5 .5|4.5 G5 .5|5 D5 1.75 v'),
    ('0 C6 .5|.5 A#5 .5|1 A5 2 v','3.5 C6 .5|4 A#5 .5|4.5 A5 .5|5 E5 1.75 l v'),
    ('0 F5 .5|.5 A5 .5|1 A#5 2 v','3.5 F5 .5|4 A5 .5|4.5 A#5 .5|5 D6 1.75 G v'),
    ('0 D5 .5|.5 G5 .5|1 A#5 2 v','3.5 D6 .5|4 C6 .5|4.5 A#5 .5|5 G5 1.75 v'),
    ('0 F5 .5|.5 A#5 .5|1 D6 2 v','3.5 F5 .5 f|4 A#5 .5|4.5 D6 2.25 v'),
    ('0 D5 3 v|3.5 E5 .5|4 F5 1.5 v|6 E5 .5|6.5 D5 1.25 v',''),('','.5 C5 .5|1 F5 .5|1.5 A5 2.5 v|4.5 G5 .5|5 F5 .5|5.5 C5 2 v'),
    ('0 E5 3 v|3.5 F5 .5|4 G5 1.5 v|6 F5 .5|6.5 E5 1.25 v',''),('','0 D5 .5|.5 F5 .5|1 A5 .5|1.5 D6 2.5 v|4.5 C6 .5|5 A#5 .5|5.5 A5 2 v'),
    ('0 A5 2.5 v|3 G5 .5|3.5 F5 1.5 v|5.5 E5 .5|6 D5 1.75 v',''),('','0 E5 .5|.5 G5 .5|1 A#5 2.5 t v|4 A5 .5|4.5 G5 .5|5 E5 1.5 v|7 A#4 .75')]
DU=[7]*10+[8]*6
L=[l+(7,bas) for l in L]+[l+(8,b4) for l in L4]
OG=grille("metal-echelle-phrygien",'lecons:{modal:3, metrique:2, voicings:2, immobile:2}, root:"A", sig:3.5, scale:"A:2", fondamentale:"nom", feel:"droit", melodieDes:10, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"clarinette", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1948 : réécrite ; v1949 : deuxième partie, troisième mélodie */',
 "La phrygien — le serpent à sept temps (Échelle des modes 6/7, version Metal)",132,"metalSept",
 "Le geste : la corde de La à vide gronde, une triade glisse dessus. Compte 3 + 2 + 2. Puis la mesure s'ouvre à quatre temps et tout s'inverse : ta main reste cases 5 à 8, c'est la basse qui marche. Pour improviser : La phrygien partout (La Si♭ Do Ré Mi Fa Sol). Dans la première partie, laisse tomber le Si♭ sur le La ; dans la deuxième, chante long.",
 [(n,v,K,d,sup,f(*q)) for (n,v,sup,q,m1,m2,d,f) in L],[list(zip('ssggssgggs'+'ggssgs',[P(x[4]) for x in L])),list(zip('ggssggsssg'+'ssggsg',[P(x[5]) for x in L]))])
ph3=[]; t0=0
for (c,g),d in zip(T3,DU):
    ph3+=[[n[1],t0+n[0],n[2]]+n[3:] for n in (P(c) if c else [])]; t0+=d
OG=rep(OG,'\nchords:[','\nphrase3:'+j(ph3)+',\nchords:['); m=OG.split(',soloEcrit2:'); assert len(m)==17
for k,(c,g) in enumerate(T3): m[k+1]=re.sub(r'\}(,\n|\]\}$)',lambda z:',soloEcrit3:'+j(P(g) if g else [])+'}'+z[1],m[k+1],count=1)
OG=',soloEcrit2:'.join(m); assert OG.count('soloEcrit3:')==16
i=s.index('{id:"metal-echelle-phrygien"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'\nescalier5:{label:',''' 
metalOuvert:{label:"🤘 Metal 4/4 ouvert (arpèges, demi-temps)", kit:"metal",   // v1949
drum:{kick:[[0,1],[2.5,.65]],snare:[[2,.9]],hihat:[[1,.34],[3,.34]],hihatO:[[0,.4]]},
drumB:{kick:[[0,1],[.75,.5],[2.5,.65],[3.5,.6]],snare:[[2,.9]],hihat:[[0,.42],[1,.34],[2,.42],[3,.34]]},
guitar:{mode:"arp",garderArp:true,arpTient:3,vel:0.3,arpOrdre:[0,2,1,2,3,2,1,2],arpOrdre2:[0,1,2,1,3,1,2,1],hits:[[0],[.5],[1],[1.5],[2],[2.5],[3],[3.5]]}},
escalier5:{label:'''.lstrip(' '))
s=rep(s,'["metal","metal metalSept gallop','["metal","metal metalSept metalOuvert gallop'); s=rep(s,'metalSept:"guitar", gallop:"guitar",','metalSept:"guitar", metalOuvert:"guitar", gallop:"guitar",')
s=rep(s,'["metalSept","Metal 7/8","3 + 2 + 2"]]]','["metalSept","Metal 7/8","3 + 2 + 2"],["metalOuvert","Metal ouvert","arpèges"]]]')
# moteur : soloEcrit3 et melodieDes
s=rep(s,'else if(_soloMode==="ecrit" && _tour3) evs=[];','else if(_soloMode==="ecrit" && _tour3) evs=(Array.isArray(ch.soloEcrit3) && ch.soloEcrit3.length) ? _soloEcritBar(Object.assign({},ch,{soloEcrit:ch.soloEcrit3}),barBeats,barDansAccord,debutDansAccord) : [];   // v1949 : soloEcrit3 = le Solo du 3e tour')
s=rep(s,'const N=((_tour2?ch.soloEcrit2:ch.soloEcrit)||[])','const N=((_tour3?ch.soloEcrit3:_tour2?ch.soloEcrit2:ch.soloEcrit)||[])')
s=rep(s,'if(_tourI<0 && !_gridRafOn) return;','if((_tourI<0 || chordIdx<((gr&&gr.melodieDes)|0)) && !_gridRafOn) return;   /* v1949 : melodieDes:N = la mélodie n’entre qu’après N accords de rythmique */')
s=rep(s,'-(gr.intro|0); if(_tourP<0) return;','-(gr.intro|0); if(_tourP<0 || chordIdx<(gr.melodieDes|0)) return;')
s=rep(s,'B.base=Math.max(Math.floor(_gridCursor/L), gr.intro|0);','B.base=Math.max(Math.floor(_gridCursor/L), gr.intro|0, gr.melodieDes?1:0);')
s=rep(s,'"v1948 : La phrygien réécrite — le serpent à sept temps, clarinette et guitare saturée (Metal)"','"v1949 : La phrygien réécrite — le serpent à sept temps, en deux parties, clarinette et guitare saturée (Metal)"')
s=rep(s,'>v1948 · 29/12</div>','>v1949 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
