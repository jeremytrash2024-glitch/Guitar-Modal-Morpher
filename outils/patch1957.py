# python3 outils/patch1957.py [base v1956] — v1957 : échelles 6/7, La phrygien dominant (Jérémy : « J'aime bien la A mais ma préférée est la B »). « La phrygien dominant — le La tient, puis lâche » remplace « Échelle harmonique 5/7 » (metal-echharm-phrygien-dom, même id, Metal, ♩ 112).
# Partie 1, 6/8, nylon pincée : la basse tient La sous cinq accords, la main bouge à peine (cases 5 à 8), puis elle lâche : Sol, Si♭, La. Partie 2, ajoutée à la maquette, 4/4 en accords posés autour de Ré mineur : la basse marche ; le dernier accord, Fa maj7#5, a déjà les trois doigts du La du début. 60 s par tour, trois mélodies, trois tours de guitare. Nouveau rythme metalSix.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:13.6, basseDb:-4, basseHarmoniques:-12, soloDb:-6.9, phraseDb:2.6, jeuVivant:true'   # mesurés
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
K="A:harmonicMinor:4"
def b6(q,x): return (B(f"0,0,1.4 1.5,{q},.9 2.5,0,.4 3,0,1.4 4.5,{q},.9 5.5,{x},.4"), B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,0,.9 4,{q},.4 4.5,0,.4 5,{q},.4 5.5,{x},.4"))
def b4(q,x): return (B(f"0,0,2.4 2.5,0,.4 3,{q},.9 4,0,1.4 5.5,0,.4 6,{q},.9 7,{x},.9"),
                     B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,{q},.4 3.5,0,.4 4,0,.9 5,0,.4 5.5,{q},.9 6.5,0,.4 7,{x},.9"))
# guitare : p = mesures à 6/8, q = mesures à 4/4 ; geste + durée @corde *force (b grave, h le reste, n une note, d deux notes, r roulé, u vers le haut, p tout)
M={'p1':'0b.5 .5d.9@1*.8 1.5b.4*.8 2n.9@3 2.5n.5@2*.7','p2':'0r1.4*.9 1.5d.5@1*.8 2n.5@3 2.5n.5@2*.8','p3':'0b.9 1h.4*.8 1.5h.9 2.5u.4*.7','p4':'0b.5 .5n.9@1*.8 1n.9@2*.9 1.5n1.4@3 2.5d.5@1*.7',
'p5':'0b1.4 .5h.9*.9 1.5u.4*.7 2h.9*.85','p6':'0b.5 .5n.5@3*.9 1n.5@2*.8 1.5b.5*.8 2n.5@3 2.5n.5@1*.8','p7':'0r2.9*.95','p8':'0b.9 1d.5@2*.8 1.5n1.4@1*.9 2n.9@2*.8 2.5n.5@3*.9','p9':'.5h.4*.8 1h.4*.7 1.5b.5*.9 2h.9',
'q1':'0p2.4*.9 2.5h.9*.7 3.5h.4*.6','q2':'0b.9 .5h1.9*.8 2.5n.9@3*.9 3n.9@2*.8','q3':'0r3.4*.95 3.5n.5@3*.8','q4':'0b1.9 1d1.4@2*.8 2b.5*.7 2.5h1.4*.8','q5':'0n3@0 .5n2@1*.8 1n2@2*.85 1.5n2.4@3 3n.9@2*.7','q6':'0p1.9*.9 2h.4*.7 2.5h1.4*.85','q7':'0r3.9'}
FORCE2=0.43   # partie 2, réglée à la mesure
def mes(k):
    o=[]
    for x in M[k].split():
        b,t,d,i,f=re.fullmatch(r'([\d.]+)([a-z])([\d.]+)(?:@(\d))?(?:\*([\d.]+))?',x).groups(); o.append([float(b),t,float(d),int(i or 0),round(float(f or 1)*(FORCE2 if k[0]=='q' else 1),2)])
    return o
TG=['p1 p4|p2 p1|p4 p2|p3 p1|p2 p4|p1 p3|p4 p2|p3 p7|q1 q2|q3 q4|q6 q5|q1 q4|q3 q2|q6 q1|q5 q4|q6 q7','p5 p3|p6 p5|p3 p9|p5 p6|p8 p3|p5 p9|p6 p3|p5 p7|q5 q2|q4 q5|q2 q6|q5 q1|q4 q2|q3 q5|q2 q4|q1 q7','p8 p2|p4 p8|p2 p6|p4 p7|p8 p4|p6 p2|p8 p1|p6 p7|q3 q1|q5 q6|q4 q3|q2 q5|q6 q4|q1 q3|q6 q2|q5 q7']
SG=[[c.split() for c in x.split('|')] for x in TG]
for x in SG:
    p=[m for c in x for m in c]; assert len(x)==16 and all(u!=v for u,v in zip(p,p[1:])),p
def GU(k): return 'riff:%s, riff2:%s, riff3:%s, '%tuple(j([mes(z) for z in SG[t][k]]) for t in range(3))
O='sig:4,groove:"metalPose",'
L=[("A","5-x-7-6-5-x",(7,0),'0 A4 .5|.5 A#4 .5|1 C#5 1.5 v|3 E5 .5|3.5 D5 .5|4 C#5 1.75 v','0 E5 1.5 v|2 F5 .5|2.5 E5 .5|3 C#5 .5|3.5 D5 .5|4 E5 1.75 v'),
   ("Bb/A","5-x-8-7-6-x",(5,0),'0 D5 1.5 v|1.5 F5 .5|2 E5 .5|2.5 D5 .5|3 A#4 2.5 v','.5 D5 .5|1 F5 .5|1.5 A5 1.5 v|3.5 G5 .5|4 F5 1.75 v'),
   ("Gm/A","5-x-8-7-8-x",(5,0),'0 D5 .5|.5 E5 .5|1 F5 .5|1.5 G5 1.5 g v|3 F5 .5|3.5 E5 .5|4 D5 1.75 v','0 A#5 1.5 v|2 A5 .5|2.5 G5 .5|3 D5 2.5 v'),
   ("A7b9","5-x-8-6-8-x",(4,0),'0 G5 1 v|1 E5 .5|1.5 C#5 1.5 v|3 D5 .5|3.5 E5 .5|4 G5 1.75 v','0 C#5 .5|.5 E5 .5|1 G5 .5|1.5 A#5 2 v|4 G5 .5|4.5 C#5 1.25 v'),
   ("Dm/A","5-x-7-7-6-x",(5,0),'0 A5 1.5 v|1.5 G5 .5|2 F5 .5|2.5 E5 .5|3 D5 2.5 v','0 D5 .5|.5 F5 .5|1 A5 .5|1.5 D6 2 G v|4 C#6 .5|4.5 A5 1.25 v'),
   ("Gm6","3-x-2-3-3-x",(7,2),'0 A#5 1.5 v|1.5 A5 .5|2 G5 .5|2.5 F5 .5|3 E5 2.5 v','0 D6 1.5 v|1.5 C#6 .5|2 A#5 .5|2.5 A5 .5|3 G5 2.5 v'),
   ("Bbmaj7","6-x-7-7-6-x",(7,0),'0 D6 2 G v|2 A5 .5|2.5 A#5 .5|3 F5 2.5 v','0 D5 .5|.5 F5 .5|1 A5 2 v|3.5 G5 .5|4 F5 1.75 v'),
   ("A","5-x-7-6-5-x",(7,4),'0 E5 .5|.5 F5 .5|1 G5 .5|1.5 C#6 1.5 t v|3 A#5 .5|3.5 G5 .5|4 A5 1.75 v','0 E5 1.5 v|1.5 D5 .5|2 C#5 .5|2.5 A#4 .5|3 A4 2.5 v')]
L4=[("Dm","x-5-7-7-6-x",(-5,-1),'0 D5 .5|.5 F5 .5|1 A5 3.5 v|5 G5 .5|5.5 F5 2 v','0 F5 2.5 v|3 E5 .5|3.5 D5 .5 f|4 A5 3 v'),
    ("C#dim7","x-4-5-3-5-x",(3,-4),'0 G5 2.5 v|3 F5 .5|3.5 E5 .5|4 C#5 3 v','0 A#5 3 t v|3.5 A5 .5|4 G5 1.5 v|6 E5 1.5 v'),
    ("Gm","3-x-5-3-3-x",(7,1),'.5 G5 .5|1 A#5 .5|1.5 D6 3 G v|5 C#6 .5|5.5 A#5 2 v','0 A#4 .5|.5 D5 .5|1 G5 3 v|4.5 A5 .5|5 A#5 2.5 v'),
    ("A7","5-x-5-6-5-x",(7,4),'0 C#6 2.5 v|3 A#5 .5|3.5 A5 .5|4 G5 1.5 v|6 E5 1.5 v','0 A5 2.5 v|3 G5 .5|3.5 F5 .5|4 E5 3 v'),
    ("Dm","x-5-7-7-6-x",(-5,-5),'0 F5 1 v|1 E5 .5|1.5 F5 .5|2 A5 2 v|4.5 G5 .5|5 D5 2.5 v','.5 A5 .5 f|1 C#6 .5|1.5 D6 2.5 v|4.5 E6 .5|5 D6 2.5 v'),
    ("Bbmaj7","6-x-7-7-6-x",(7,-5),'0 D5 2.5 v|3 E5 .5|3.5 F5 .5|4 A5 3 v','0 A#5 .5|.5 D6 .5|1 F6 3 G v F|4.5 E6 .5|5 D6 2.5 v'),
    ("Em7b5","x-7-8-7-8-x",(3,0),'0 A#5 .5|.5 A5 .5|1 G5 2.5 v|4 F5 .5|4.5 E5 2.5 v','0 D6 2.5 v|3 A#5 .5|3.5 A5 .5|4 G5 3 v'),
    ("Fmaj7#5","x-8-7-6-5-x",(4,2),'0 F5 2.5 v|3 G5 .5|3.5 A5 .5|4 C#6 2.5 v|7 A#5 .5','0 A5 .5|.5 C#6 .5|1 E6 3 t v|4.5 C#6 .5|5 A5 2.5 v')]
T3=[('0 C#5 .5|.5 D5 .5|1 E5 1.75 v','3 C#5 .5|3.5 A#4 .5|4 A4 1.75 v'),('0 D5 .5|.5 E5 .5|1 F5 1.75 v','3 A5 .5|3.5 G5 .5|4 F5 1.75 v'),
    ('0 G5 .5|.5 F5 .5|1 D5 1.75 v','3 G5 .5|3.5 A5 .5|4 A#5 1.75 t v'),('0 E5 .5|.5 F5 .5|1 G5 1.75 v','3 A#5 .5|3.5 D6 .5|4 C#6 1.75 l v'),
    ('0 D5 .5|.5 C#5 .5|1 D5 1.75 v','3 A5 .5|3.5 C#6 .5|4 D6 1.75 v'),('0 D5 .5|.5 E5 .5|1 G5 1.75 v','3 A#5 .5|3.5 A5 .5|4 G5 1.75 v'),
    ('0 F5 .5|.5 G5 .5|1 A5 1.75 v','3 D6 .5|3.5 C#6 .5|4 A#5 1.75 v'),('0 G5 .5|.5 F5 .5|1 E5 1.75 v','3 A#5 .5|3.5 C#6 .5|4 E6 1.75 G v'),
    ('0 A5 4 v|4.5 G5 .5|5 F5 2.5 v',''),('','0 E5 .5|.5 G5 .5|1 A#5 3 t v|4.5 A5 .5|5 G5 2.5 v'),('0 D5 3 v|3.5 F5 .5|4 G5 3 v',''),('','0 G5 2.5 v|3 A5 .5|3.5 A#5 .5|4 C#6 3 t v'),
    ('0 D6 3 v|3.5 C#6 .5|4 A5 3 v',''),('','0 F5 .5|.5 A5 .5|1 D6 3 G v|4.5 C#6 .5|5 A5 2.5 v'),('0 G5 2.5 v|3 F5 .5|3.5 E5 .5|4 D5 3 v',''),('','0 C#6 2.5 v|3 A#5 .5|3.5 A5 .5|4 E5 1.5 v|6 A5 .5|6.5 C#6 1 v')]
DU=[6]*8+[8]*8; ID="metal-echharm-phrygien-dom"
OG=grille(ID,'lecons:{harmonique:3, modal:2, immobile:3, voicings:1}, root:"A", sig:3, scale:K_, fondamentale:"nom", feel:"droit", melodieDes:8, batterieDes:4, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"clarinette", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '.replace('K_','"'+K+'"')+NIV+',   /* v1957 : réécrite */',
 "La phrygien dominant — le La tient, puis lâche (Échelle harmonique 5/7)",112,"metalSix",
 "Le geste : la basse tient La, la main reste entre les cases 5 et 8 et bouge à peine. Puis la basse lâche, et tu te retrouves en Ré mineur, à quatre temps, accords posés. Le dernier, Fa maj7#5, a déjà les trois doigts du La du début. Pour improviser : La phrygien dominant partout (La Si♭ Do# Ré Mi Fa Sol). Le saut Si♭ → Do#, c'est la couleur : sers-t'en, puis retombe sur La.",
 [(n,v,K,6,GU(k),b6(*q)) for k,(n,v,q,m1,m2) in enumerate(L)]+[(n,v,K,8,O+GU(8+k),b4(*q)) for k,(n,v,q,m1,m2) in enumerate(L4)],
 [list(zip('ssggssgg'+'ssggssgs',[P(x[3]) for x in L+L4])),list(zip('ggssggss'+'ggssggsg',[P(x[4]) for x in L+L4]))])
ph3=[]; t0=0
for (c,g),d in zip(T3,DU):
    ph3+=[[n[1],t0+n[0],n[2]]+n[3:] for n in (P(c) if c else [])]; t0+=d
OG=rep(OG,'\nchords:[','\nphrase3:'+j(ph3)+',\nchords:['); m=OG.split(',soloEcrit2:'); assert len(m)==17
for k,(c,g) in enumerate(T3): m[k+1]=re.sub(r'\}(,\n|\]\}$)',lambda z:',soloEcrit3:'+j(P(g) if g else [])+'}'+z[1],m[k+1],count=1)
OG=',soloEcrit2:'.join(m); assert OG.count('soloEcrit3:')==16
i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'\nescalier5:{label:',"""
metalSix:{label:"🤘 Metal 6/8", kit:"metal", mesure:3,   // v1957
drum:{kick:[[0,1],[1,.6]],snare:[[1.5,1]],hihat:[[0,.5],[.5,.3],[1,.36],[1.5,.5],[2,.3],[2.5,.36]]},
drumB:{kick:[[0,1],[2.5,.6]],snare:[[1.5,1]],hihat:[[0,.5],[.5,.3],[1,.36],[1.5,.5],[2,.3]]},
guitar:{mode:"strum",hits:[[0,.9],[1.5,.9]]}},
escalier5:{label:""")
s=rep(s,'metalPose metalGrave gallop','metalPose metalGrave metalSix gallop'); s=rep(s,'metalGrave:"guitar", gallop:"guitar",','metalGrave:"guitar", metalSix:"guitar", gallop:"guitar",')
s=rep(s,'["metalGrave","Metal 3 + 3 + 2","la corde grave, puis le reste"]]]','["metalGrave","Metal 3 + 3 + 2","la corde grave, puis le reste"],["metalSix","Metal 6/8","deux fois trois croches"]]]')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1957 : La phrygien dominant réécrite — le La tient, puis lâche, 6/8 puis quatre temps, nylon, clarinette et guitare (Metal)"],   // v1957\n'%ID)
s,n=re.subn(r'\n\["%s","v(?!1957)\d+[^\n]*\],[^\n]*'%ID,'',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"%s":[\d.]+,'%ID,'',s); print('volumes automatiques retirés :',n)
i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
s=rep(s,'>v1956 · 30/12</div>','>v1957 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
