# python3 outils/patch1961.py [base v1960] — v1961 : échelles 7/7, La phrygien b4 (Jérémy : « B et C » ; et « solos de guitare et violon en question/réponse est une bonne idée »). « La phrygien b4 — une case plus haut » remplace « Échelle majeure harm. 6/7 » (metal-echhmaj-phrygien-b4, même id, Metal, ♩ 132).
# Partie 1, 6/8, nylon : La m, puis la même forme une case plus haut, Si♭ m ; ça tourne et finit sur La (Do devient Do#). Partie 2, ajoutée à la maquette, 4/4 en accords posés, autour de Fa. Le violon demande, la guitare répond ; l'inverse au 2e tour ; les deux dans chaque accord au 3e. Nappe chaude écrite, dès le début. 51 s par tour.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:13.6, basseDb:-4, basseHarmoniques:-12, soloDb:-7.3, phraseDb:9.5, nappeDb:3.5, nappeDebutDb:3, jeuVivant:true'   # mesurés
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
K="A:harmonicMajor:2"
def b6(q,x): return (B(f"0,0,1.4 1.5,{q},.9 2.5,0,.4 3,0,1.4 4.5,{q},.9 5.5,{x},.4"), B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,0,.9 4,{q},.4 4.5,0,.4 5,{q},.4 5.5,{x},.4"))
def b4(q,x): return (B(f"0,0,2.4 2.5,0,.4 3,{q},.9 4,0,1.4 5.5,0,.4 6,{q},.9 7,{x},.9"),
                     B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,{q},.4 3.5,0,.4 4,0,.9 5,0,.4 5.5,{q},.9 6.5,0,.4 7,{x},.9"))
# guitare : p = mesures à 6/8, q = mesures à 4/4 ; geste + durée @corde *force (b grave, h le reste, n une note, d deux notes, r roulé, u vers le haut, p tout)
M={'p1':'0b.5 .5d.9@1*.8 1.5b.4*.8 2n.9@3 2.5n.5@2*.7','p2':'0r1.4*.9 1.5d.5@1*.8 2n.5@3 2.5n.5@2*.8','p3':'0b.9 1h.4*.8 1.5h.9 2.5u.4*.7','p4':'0b.5 .5n.9@1*.8 1n.9@2*.9 1.5n1.4@3 2.5d.5@1*.7',
'p5':'0b1.4 .5h.9*.9 1.5u.4*.7 2h.9*.85','p6':'0b.5 .5n.5@3*.9 1n.5@2*.8 1.5b.5*.8 2n.5@3 2.5n.5@1*.8','p7':'0r2.9*.95','p8':'0b.9 1d.5@2*.8 1.5n1.4@1*.9 2n.9@2*.8 2.5n.5@3*.9','p9':'.5h.4*.8 1h.4*.7 1.5b.5*.9 2h.9',
'p10':'0b.5 .5h.4*.8 1u.4*.7 1.5b.5*.9 2h.4*.8 2.5u.4*.7','p11':'0b.9 1h.4*.8 1.5n.5@3 2n.5@2*.8 2.5n.5@1*.8',
'q1':'0p2.4*.9 2.5h.9*.7 3.5h.4*.6','q2':'0b.9 .5h1.9*.8 2.5n.9@3*.9 3n.9@2*.8','q3':'0r3.4*.95 3.5n.5@3*.8','q4':'0b1.9 1d1.4@2*.8 2b.5*.7 2.5h1.4*.8','q5':'0n3@0 .5n2@1*.8 1n2@2*.85 1.5n2.4@3 3n.9@2*.7','q6':'0p1.9*.9 2h.4*.7 2.5h1.4*.85','q7':'0r3.9'}
FORCE2=0.38   # partie 2, réglée à la mesure
def mes(k):
    o=[]
    for x in M[k].split():
        b,t,d,i,f=re.fullmatch(r'([\d.]+)([a-z])([\d.]+)(?:@(\d))?(?:\*([\d.]+))?',x).groups(); o.append([float(b),t,float(d),int(i or 0),round(float(f or 1)*(FORCE2 if k[0]=='q' else 1),2)])
    return o
TG=['p1 p4|p2 p10|p11 p4|p3 p1|p10 p2|p11 p3|p4 p10|p3 p7|q1 q4|q3 q2|q6 q5|q1 q2|q3 q4|q5 q6|q2 q1|q4 q7','p10 p3|p5 p11|p10 p6|p5 p9|p11 p8|p10 p5|p6 p3|p9 p7|q5 q3|q2 q6|q4 q1|q5 q4|q6 q2|q1 q3|q5 q6|q2 q7','p8 p11|p10 p8|p2 p3|p11 p10|p6 p1|p8 p2|p10 p11|p6 p7|q2 q5|q1 q6|q3 q4|q6 q3|q5 q1|q2 q4|q3 q5|q1 q7']
SG=[[c.split() for c in x.split('|')] for x in TG]
for x in SG:
    p=[m for c in x for m in c]; assert len(x)==16 and all(u!=v for u,v in zip(p,p[1:])),p
def GU(k): return 'riff:%s, riff2:%s, riff3:%s, '%tuple(j([mes(z) for z in SG[t][k]]) for t in range(3))
O='sig:4,groove:"metalPose",'
L=[("Am","5-x-7-5-5-x",(7,0),'0 A4 .5|.5 C5 .5|1 E5 .5|1.5 A5 1.5 v|3 G5 .5|3.5 E5 .5|4 C5 1.75 v','0 C5 .5|.5 E5 .5|1 A5 2 v|3.5 G5 .5|4 E5 1.75 v'),
   ("Bbm","6-x-8-6-6-x",(7,0),'0 A#4 .5|.5 C#5 .5|1 F5 .5|1.5 A#5 1.5 v|3 A5 .5|3.5 F5 .5|4 C#5 1.75 v','0 C#5 .5|.5 F5 .5|1 A#5 2 v|3.5 A5 .5|4 F5 1.75 v'),
   ("Am","5-x-7-5-5-x",(7,0),'0 E5 1.5 v|1.5 F5 .5|2 E5 .5|2.5 C5 .5|3 A5 2.5 v','0 A5 1.5 v|1.5 C6 .5|2 A5 .5|2.5 G5 .5|3 E5 2.5 v'),
   ("Gm7b5","3-x-3-3-2-x",(3,3),'0 F5 1.5 v|1.5 G5 .5|2 F5 .5|2.5 C#5 .5|3 A#5 2.5 G v','0 A#5 1.5 v|1.5 C#6 .5|2 A#5 .5|2.5 A5 .5|3 G5 2.5 v'),
   ("C7b9","x-3-2-3-2-x",(4,-8),'0 G5 .5|.5 A#5 .5|1 C6 .5|1.5 C#6 1.5 v|3 C6 .5|3.5 A#5 .5|4 E5 1.75 v','0 E5 .5|.5 G5 .5|1 A#5 .5|1.5 C6 2 v|3.5 C#6 .5|4 A#5 1.75 v'),
   ("F","x-8-10-10-10-x",(7,4),'0 A5 .5|.5 G5 .5|1 F5 .5|1.5 C6 1.5 G v|3 A#5 .5|3.5 G5 .5|4 A5 1.75 v','0 F5 .5|.5 G5 .5|1 A5 .5|1.5 C6 2 v|3.5 A#5 .5|4 A5 1.75 v'),
   ("Bbm","6-x-8-6-6-x",(7,0),'0 C#6 1.5 v|1.5 A#5 .5|2 A5 .5|2.5 F5 .5|3 C#5 2.5 v','0 F5 1.5 v|1.5 G5 .5|2 A5 .5|2.5 A#5 .5|3 C#6 2.5 t v'),
   ("A","5-x-7-6-5-x",(7,-5),'0 C#6 1.5 v|1.5 A#5 .5|2 A5 .5|2.5 G5 .5|3 E5 .5|3.5 C#5 .5|4 A4 1.75 v','0 E5 1.5 v|1.5 F5 .5|2 E5 .5|2.5 C#5 .5|3 A4 2.5 v')]
L4=[("F","x-8-7-5-6-x",(7,4),'0 C5 .5|.5 F5 .5|1 A5 3 v|4.5 G5 .5|5 F5 2.5 v','0 A5 .5|.5 C6 .5|1 F6 3 G v F|4.5 E6 .5|5 C6 2.5 v'),
    ("Bbm","6-x-8-6-6-x",(7,3),'0 C#5 .5|.5 F5 .5|1 A#5 3 t v|4.5 A5 .5|5 F5 2.5 v','0 F5 .5|.5 A#5 .5|1 C#6 3 v|4.5 C6 .5|5 A#5 2.5 v'),
    ("C7","x-3-5-3-5-x",(-5,-8),'0 G5 2.5 v|3 A5 .5|3.5 A#5 .5|4 C6 3 v','0 C6 2.5 v|3 A#5 .5|3.5 G5 .5|4 E5 3 v'),
    ("F","x-8-7-5-6-x",(7,0),'0 C6 2.5 v|3 A#5 .5|3.5 A5 .5|4 F5 3 v','0 A5 2.5 v|3 G5 .5|3.5 E5 .5|4 F5 3 v'),
    ("Edim7","x-7-8-6-8-x",(3,4),'0 A#5 2.5 v|3 A5 .5|3.5 G5 .5|4 E5 3 v','0 E5 .5|.5 G5 .5|1 A#5 .5|1.5 C#6 2.5 v|4.5 E6 .5|5 C#6 2.5 v'),
    ("Am","5-x-7-5-5-x",(7,0),'0 C6 3 l v|3.5 A5 .5|4 G5 .5|4.5 E5 2.5 v','0 E5 .5|.5 A5 .5|1 C6 3 v|4.5 G5 .5|5 A5 2.5 v'),
    ("Gm7b5","3-x-3-3-2-x",(3,1),'0 F5 .5|.5 G5 .5|1 A#5 2.5 v|4 A5 .5|4.5 G5 2.5 v','0 C#6 2.5 v|3 C6 .5|3.5 A#5 .5|4 G5 3 v'),
    ("A","5-x-7-6-5-x",(7,0),'0 G5 .5|.5 A5 .5|1 C#6 3.5 v|5 A#5 .5|5.5 A5 2 v','0 E5 2.5 v|3 F5 .5|3.5 E5 .5|4 C#5 3 v')]
T3=[('0 E5 .5|.5 F5 .5|1 E5 1.75 v','3 E5 .5|3.5 F5 .5|4 C5 1.75 v'),('0 F5 .5|.5 G5 .5|1 F5 1.75 v','3 F5 .5|3.5 G5 .5|4 C#5 1.75 v'),
    ('0 C5 .5|.5 E5 .5|1 A5 1.75 v','3 C6 .5|3.5 G5 .5|4 E5 1.75 v'),('0 G5 .5|.5 A5 .5|1 A#5 1.75 v','3 C#6 .5|3.5 A#5 .5|4 G5 1.75 v'),
    ('0 C6 .5|.5 A#5 .5|1 C#6 1.75 v','3 C6 .5|3.5 A#5 .5|4 E5 1.75 v'),('0 A5 .5|.5 G5 .5|1 C6 1.75 v','3 A5 .5|3.5 G5 .5|4 F5 1.75 v'),
    ('0 A#5 .5|.5 A5 .5|1 F5 1.75 v','3 A5 .5|3.5 C6 .5|4 A#5 1.75 v'),('0 G5 .5|.5 F5 .5|1 E5 1.75 v','3 A#5 .5|3.5 A5 .5|4 C#6 1.75 t v'),
    ('0 A5 2.5 v|3 A#5 .5|3.5 A5 .5|4 C6 3 v',''),('','0 A#5 2.5 v|3 C6 .5|3.5 A#5 .5|4 C#6 3 t v'),('0 E5 .5|.5 G5 .5|1 C6 3 v|4.5 A#5 .5|5 G5 2.5 v',''),('','0 F5 .5|.5 A5 .5|1 C6 3 G v|4.5 A#5 .5|5 A5 2.5 v'),
    ('0 G5 3 v|3.5 F5 .5|4 E5 3 v',''),('','0 A5 3 v|3.5 G5 .5|4 C6 3 v'),('0 C#6 3 v|3.5 A#5 .5|4 G5 3 v',''),('','0 E5 .5|.5 A5 .5|1 C#6 3 v|4.5 G5 .5|5 A5 2.5 v')]
NA=['A3 E4 C5','A#3 F4 C#5','A3 E4 C5','A#3 G4 C#5','A#3 E4 C5','A3 F4 C5','A#3 F4 C#5','A3 E4 C#5','A3 F4 C5','A#3 F4 C#5','A#3 G4 C5','A3 F4 C5','A#3 G4 C#5','A3 E4 C5','A#3 F4 C#5','A3 E4 C#5']
DU=[6]*8+[8]*8; ID="metal-echhmaj-phrygien-b4"
OG=grille(ID,'lecons:{harmonique:3, modal:2, immobile:3, voicings:1}, root:"A", sig:3, scale:K_, fondamentale:"nom", feel:"droit", melodieDes:8, batterieDes:4, voix:"nylon", nappe:"chaudeE", echo:true, nappeAccord:true, phraseSon:"violon", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '.replace('K_','"'+K+'"')+NIV+',   /* v1961 : réécrite */',
 "La phrygien b4 — une case plus haut (Échelle majeure harm. 6/7)",132,"metalSix",
 "Le geste : La m, puis la même forme une case plus haut, Si♭ m. Ça danse à 6/8, puis ça se pose à quatre temps, autour de Fa. Au bout de chaque partie, La : le Do devient Do#. Pour improviser : La phrygien b4 partout (La Si♭ Do Do# Mi Fa Sol). Do assombrit, Do# éclaircit. Écoute le violon poser sa question, et réponds-lui.",
 [(n,v,K,6,GU(k),b6(*q)) for k,(n,v,q,m1,m2) in enumerate(L)]+[(n,v,K,8,O+GU(8+k),b4(*q)) for k,(n,v,q,m1,m2) in enumerate(L4)],
 [list(zip('sg'*8,[P(x[3]) for x in L+L4])),list(zip('gs'*8,[P(x[4]) for x in L+L4]))])
ph3=[]; t0=0
for (c,g),d in zip(T3,DU):
    ph3+=[[n[1],t0+n[0],n[2]]+n[3:] for n in (P(c) if c else [])]; t0+=d
OG=rep(OG,'\nchords:[','\nphrase3:'+j(ph3)+',\nchords:['); m=OG.split(',soloEcrit2:'); assert len(m)==17
for k,(c,g) in enumerate(T3): m[k+1]=re.sub(r'\}(,\n|\]\}$)',lambda z:',soloEcrit3:'+j(P(g) if g else [])+'}'+z[1],m[k+1],count=1)
OG=',soloEcrit2:'.join(m); assert OG.count('soloEcrit3:')==16
m=OG.split(',soloEcrit:'); assert len(m)==17
for k,n in enumerate(NA): m[k]+=',nappeNotes:'+j(n.split())
OG=',soloEcrit:'.join(m)
i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1961 : La phrygien b4 réécrite — une case plus haut, 6/8 puis quatre temps, violon et guitare en question / réponse (Metal)"],   // v1961\n'%ID)
s,n=re.subn(r'\n\["%s","v(?!1961)\d+[^\n]*\],[^\n]*'%ID,'',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"%s":[\d.]+,'%ID,'',s); print('volumes automatiques retirés :',n)
i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
s=rep(s,'>v1960 · 30/12</div>','>v1961 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
