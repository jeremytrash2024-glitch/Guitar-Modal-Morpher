# python3 outils/patch1953.py [base v1952] — v1953 : échelles 4/7, La dorien b2 (Jérémy : « B »). « La dorien b2 — un ton, un ton, un demi-ton » remplace « Échelle mélodique 5/7 » (metal-echmel-dorien-b2, même id, Metal, ♩ 126).
# Partie 1, rythmique saturée en 3 + 3 + 2 : La m → Sol m, Ré → Do, la forme glisse d'un ton ; la dernière fois, Si♭ aug, à un demi-ton du La. Partie 2, ajoutée à la maquette, guitare claire en arpèges : trois doigts restent posés, la basse change ; au retour, un doigt lâche (Si♭ → La) et ça s'éclaire en Ré. 61 s par tour, trois mélodies, sax et guitare saturée. Nouveau rythme metalGrave.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:8, basseDb:-5.5, basseHarmoniques:-12, soloDb:-7, phraseDb:4.8, jeuVivant:true'   # mesurés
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
K="A:melodicMinor:1"
def b1(q,x): return (B(f"0,0,1.4 1.5,0,.4 2,{q},.9 3,0,.9 4,0,1.4 5.5,0,.4 6,{q},.9 7,{x},.9"),
                     B(f"0,0,.9 1,0,.4 1.5,0,.4 2,{q},.9 3,0,.4 3.5,{q},.4 4,0,.9 5,0,.4 5.5,0,.4 6,{q},.4 6.5,0,.4 7,{x},.9"))
def b2(q,x): return (B(f"0,0,2.4 2.5,0,.4 3,{q},.9 4,0,2.4 6.5,{q},.4 7,{x},.9"),
                     B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,{q},.4 3.5,0,.4 4,0,.9 5,0,.4 5.5,{q},.9 6.5,0,.4 7,{x},.9"))
G1=R([0,"b",.5],[.5,"h",1],[1.5,"b",.5],[2,"h",1],[3,"b",.5],[3.5,"h",.5]); G2=R([0,"b",.5],[.5,"h",1],[1.5,"b",.5],[2,"h",1.9])
G3=R([0,"b",.5],[.5,"h",.9],[1.5,"b",.5],[2,"h",.5],[2.5,"b",.5],[3,"h",.9]); G4=R([0,"b",1],[1,"h",.9],[2,"b",.5],[2.5,"h",1.4])
SA='son:"crunch",'+RR('[%s,%s]'%(G1,G2),'[%s,%s]'%(G3,G4)); CL='groove:"metalOuvert",'
L=[("Am","5-x-7-5-5-x",(7,0),'0 A4 .5|.5 C5 .5|1 E5 2.5 v|4 D5 .5|4.5 C5 .5|5 A4 2.5 v','0 A5 2 G v|2.5 G5 .5|3 E5 .5|3.5 C5 .5|4 E5 .5|4.5 A5 3 v'),
   ("Gm","3-x-5-3-3-x",(7,5),'0 G4 .5|.5 A#4 .5|1 D5 2.5 v|4 C5 .5|4.5 A#4 .5|5 G4 2.5 v','0 G5 2 v|2.5 F#5 .5|3 D5 .5|3.5 A#4 .5|4 D5 .5|4.5 G5 3 v'),
   ("D","x-5-7-7-7-x",(-5,0),'0 D5 .5|.5 F#5 .5|1 A5 2.5 v|4 C6 .5|4.5 A5 .5|5 F#5 2.5 v','0 F#5 2 v|2.5 E5 .5|3 D5 .5|3.5 A4 .5|4 D5 .5|4.5 F#5 3 v'),
   ("C","x-3-5-5-5-x",(-5,-2),'0 C5 .5|.5 E5 .5|1 G5 2.5 v|4 A#5 .5|4.5 G5 .5|5 E5 2.5 v','0 E5 2 v|2.5 D5 .5|3 C5 .5|3.5 G4 .5|4 C5 .5|4.5 E5 2.5 v'),
   ("Am","5-x-7-5-5-x",(7,0),'0 E5 2 v|2.5 D5 .5|3 E5 .5|3.5 A5 2 v|6 G5 .5|6.5 E5 1.25 v','0 E5 .5|.5 A5 .5|1 C6 2.5 G v|4 D6 .5|4.5 E6 1.5 G v|6.5 C6 .5|7 A5 .75'),
   ("Gm","3-x-5-3-3-x",(7,5),'0 D5 2 v|2.5 C5 .5|3 D5 .5|3.5 G5 2 v|6 F#5 .5|6.5 D5 1.25 v','0 D6 2.5 v|3 C6 .5|3.5 A#5 .5|4 G5 1.5 v|6 A5 .5|6.5 A#5 1.25 t v'),
   ("D","x-5-7-7-7-x",(-5,-5),'0 D6 2.5 G v|3 C6 .5|3.5 A5 .5|4 F#5 1.5 v|6 G5 .5|6.5 A5 1.25 v','0 A5 2.5 v|3 G5 .5|3.5 F#5 .5|4 D5 3 v'),
   ("Bbaug","6-x-8-7-7-x",(4,0),'0 D6 1.5 v|1.5 C6 .5|2 A#5 2.5 t v|5 A5 .5|5.5 F#5 2 v','0 F#5 1.5 v|1.5 E5 .5|2 D5 2.5 v|5 E5 .5|5.5 F#5 2 v')]
L4=[("Am7","5-x-5-5-5-x",(7,1),'0 E5 3 v|3.5 D5 .5|4 C5 1.5 v|6 D5 .5|6.5 E5 1.25 v','0 C6 2.5 v|3 A5 .5|3.5 G5 .5|4 E5 3 v'),
    ("Bbaug/A","5-x-8-7-7-x",(5,3),'0 F#5 3.5 v|4 E5 .5|4.5 D5 3 v','0 D6 2.5 v|3 C6 .5|3.5 A#5 .5|4 F#5 3 v'),
    ("Daug","x-5-8-7-7-x",(-4,-8),'.5 D5 .5|1 F#5 .5|1.5 A#5 3 t v|5 A5 .5|5.5 F#5 2 v','0 F#5 .5|.5 E5 .5|1 D5 3.5 v|5 E5 .5|5.5 F#5 2 v'),
    ("Gm(maj7)","3-x-4-3-3-x",(7,3),'0 G5 1.5 v|2 F#5 3 l v|5.5 D5 .5|6 A#4 1.5 v','0 G5 3 v|3.5 A5 .5|4 G5 .5|4.5 F#5 3 v'),
    ("Am7","5-x-5-5-5-x",(7,1),'.5 A4 .5|1 C5 .5|1.5 E5 .5|2 G5 3 v|5.5 E5 2 v','.5 E5 .5|1 G5 .5|1.5 A5 .5|2 C6 3 G v|5.5 A5 2 v'),
    ("Bbaug/A","5-x-8-7-7-x",(5,1),'.5 A#4 .5|1 D5 .5|1.5 E5 .5|2 F#5 3 v|5.5 D5 2 v','.5 F#5 .5|1 A#5 .5|1.5 C6 .5|2 D6 3 v|5.5 F#6 2 G v F'),
    ("D/A","5-x-7-7-7-x",(5,-3),'0 A5 3.5 l v|4 F#5 .5|4.5 A5 .5|5 D6 2.5 G v','0 F#5 3 v|3.5 E5 .5|4 D5 1.5 v|6 F#5 .5|6.5 A5 1.25 v'),
    ("Em7b5","x-7-8-7-8-x",(3,6),'0 G5 2.5 v|3 F#5 .5|3.5 E5 .5|4 D5 1.5 v|6 E5 1.5 v','0 D6 2 v|2.5 C6 .5|3 A#5 .5|3.5 G5 2 v|6 E5 1.5 v')]
T3=[('0 A4 .5|.5 C5 .5|1 E5 2.5 v','4 A5 .5|4.5 G5 .5|5 E5 2.5 v'),('0 G4 .5|.5 A#4 .5|1 D5 2.5 v','4 G5 .5|4.5 F#5 .5|5 D5 2.5 v'),
    ('0 F#5 .5|.5 A5 .5|1 F#5 2.5 v','4 D6 .5|4.5 C6 .5|5 A5 2.5 v'),('0 E5 .5|.5 G5 .5|1 E5 2.5 v','4 C6 .5|4.5 A#5 .5|5 G5 2.5 v'),
    ('0 E5 1 v|1 D5 .5|1.5 E5 2 v','4 C6 1 v|5 D6 .5|5.5 C6 2 v'),('0 D5 1 v|1 C5 .5|1.5 D5 2 v','4 A#5 1 v|5 C6 .5|5.5 D6 2 v'),
    ('0 A5 1 v|1 G5 .5|1.5 F#5 2 v','4 D6 1 v|5 C6 .5|5.5 A5 2 v'),('0 F#5 1 v|1 G5 .5|1.5 F#5 2 v','4 D6 1 v|5 C6 .5|5.5 A#5 2 t v'),
    ('0 G5 2.5 v|3 E5 .5|3.5 C5 .5|4 A4 3 v',''),('','0 D5 3 v|3.5 F#5 .5|4 A#5 3.5 t v'),('0 F#5 2.5 v|3 D5 .5|3.5 A#4 .5|4 D5 3 v',''),('','0 A#5 2.5 v|3 A5 .5|3.5 G5 .5|4 F#5 3 l v'),
    ('0 C5 1.5 v|2 D5 .5|2.5 E5 .5|3 G5 2 v|5.5 E5 2 v',''),('','0 A#5 1.5 t v|2 A5 .5|2.5 F#5 .5|3 D5 2 v|5.5 F#5 2 v'),('0 F#5 1.5 v|2 G5 .5|2.5 A5 .5|3 F#5 2 v|5.5 D5 2 v',''),('','0 G5 1.5 v|2 A5 .5|2.5 A#5 .5|3 D6 2 v|5.5 A#5 2 v')]
DU=[8]*16
OG=grille("metal-echmel-dorien-b2",'lecons:{melodique:3, voicings:3, modal:2, immobile:2}, root:"A", scale:"A:melodicMinor:1", fondamentale:"nom", feel:"droit", melodieDes:8, batterieDes:4, voix:"guitar", guitare:"electric", nappeAccord:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1953 : réécrite */',
 "La dorien b2 — un ton, un ton, un demi-ton (Échelle mélodique 5/7)",126,"metalGrave",
 "Le geste : la même forme glisse d'un ton, La m, Sol m, puis Ré, Do. La dernière fois, c'est Si♭ aug, à une case du La. Ensuite la saturation se tait : trois doigts restent posés, la basse bouge dessous, puis un doigt lâche et ça s'éclaire. Pour improviser : La dorien b2 partout (La Si♭ Do Ré Mi Fa# Sol). Le Si♭ assombrit, le Fa# éclaire : passe de l'un à l'autre.",
 [(n,v,K,8,SA,b1(*q)) for (n,v,q,m1,m2) in L]+[(n,v,K,8,CL,b2(*q)) for (n,v,q,m1,m2) in L4],
 [list(zip('ssggssgg'+'ssggssgs',[P(x[3]) for x in L+L4])),list(zip('ggssggss'+'ggssggsg',[P(x[4]) for x in L+L4]))])
ph3=[]; t0=0
for (c,g),d in zip(T3,DU):
    ph3+=[[n[1],t0+n[0],n[2]]+n[3:] for n in (P(c) if c else [])]; t0+=d
OG=rep(OG,'\nchords:[','\nphrase3:'+j(ph3)+',\nchords:['); m=OG.split(',soloEcrit2:'); assert len(m)==17
for k,(c,g) in enumerate(T3): m[k+1]=re.sub(r'\}(,\n|\]\}$)',lambda z:',soloEcrit3:'+j(P(g) if g else [])+'}'+z[1],m[k+1],count=1)
OG=',soloEcrit2:'.join(m); assert OG.count('soloEcrit3:')==16
i=s.index('{id:"metal-echmel-dorien-b2"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'\nescalier5:{label:',"""
metalGrave:{label:"🤘 Metal 4/4 (3 + 3 + 2, corde grave puis le reste)", kit:"metal",   // v1953
drum:{kick:[[0,1],[1.5,.85],[3,.7]],snare:[[2,1]],hihat:[[0,.5],[.5,.34],[1,.5],[1.5,.34],[2,.5],[2.5,.34],[3,.5],[3.5,.34]]},
drumB:{kick:[[0,1],[1.5,.85],[2.75,.6]],snare:[[2,1],[3.75,.3]],hihat:[[0,.5],[1,.5],[1.5,.34],[2,.5],[3,.5]]},
guitar:{mode:"strum",db:-10,hits:[[0,1.4],[1.5,1.4],[3,.9]]}},
escalier5:{label:""")
s=rep(s,'metalValse metalPose gallop','metalValse metalPose metalGrave gallop'); s=rep(s,'metalPose:"guitar", gallop:"guitar",','metalPose:"guitar", metalGrave:"guitar", gallop:"guitar",')
s=rep(s,'["metalPose","Metal posé","accords et relances"]]]','["metalPose","Metal posé","accords et relances"],["metalGrave","Metal 3 + 3 + 2","la corde grave, puis le reste"]]]')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["metal-echmel-dorien-b2","v1953 : La dorien b2 réécrite — un ton, un ton, un demi-ton, saturé puis clair, sax et guitare (Metal)"],   // v1953\n')
s,n=re.subn(r'\n\["metal-echmel-dorien-b2","v(?!1953)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"metal-echmel-dorien-b2":[\d.]+,','',s); print('volumes automatiques retirés :',n)
i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove("metal-echmel-dorien-b2"); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
s=rep(s,'>v1952 · 30/12</div>','>v1953 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
