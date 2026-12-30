# python3 outils/patch1959.py [base v1958] — v1959 : nouvelle grille Metal « La main lit la gamme » (idée A de La phrygien dominant ; Jérémy : « J'aime bien la A », puis « Oui, la A après »).
# Construite comme « Le mur qui monte en Mi » : un seul trajet. La gamme se lit en montant sur la corde de Mi grave (La Si♭ Do# Ré Mi), ça se resserre (8 8 8 4 4), un grand La s'ouvre en case 12 (16 temps), puis elle se lit en redescendant sur la corde de La (Sol Fa Mi Ré Do#), Si♭, et La. 76 s par tour, trois mélodies, trois tours de folk. Au lancement, folk et nappe seules ; batterie et mélodie entrent à l'arrivée.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:16.5, basseDb:-4, basseHarmoniques:-12, soloDb:-6, phraseDb:8, nappeDb:2.5, nappeDebutDb:3, jeuVivant:true'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
MOTS={'v':'vib','t':'tiré½','T':'tiré','l':'lâché½','g':'glissé½','G':'glissé','f':'fantôme','F':'fort'}
def P(txt):
    o=[]
    for x in (txt.split('|') if txt else []):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(MOTS[z] for z in a[3:])] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
K="A:harmonicMinor:4"
def ba(d,q,x):
    if d==16: return B(f"0,0,5.9 6,0,1.9 8,0,3.9 12,{q},1.9 14,0,1.9"),B(f"0,0,2.9 3,{q},.9 4,0,3.4 8,0,2.9 11,{q},.9 12,0,1.9 14,{q},.9 15,{x},.9")
    if d==4: return B(f"0,0,1.9 2,{q},.9 3,{x},.9"),B(f"0,0,.9 1.5,0,.4 2,{q},.9 3,{x},.9")
    return B(f"0,0,3.4 4,{q},1.9 6,0,.9 7,{x},.9"),B(f"0,0,1.4 1.5,0,.4 2,{q},.9 3,0,.9 4,0,1.4 5.5,{q},.4 6,0,.9 7,{x},.9")
M={'a1':'0f3@0 .5f2@1*.8 1f2@2*.9 2f2@3 2.5f1.5@2*.7 3f1@1*.8','a2':'0f2@0*.8 1f2@2*.9 1.5f2@3 2.5f1.5@1*.7 3.5f.5@2*.8','a3':'0f3@0 .5f2@2*.8 1f2@3 1.5f2@2*.7 2.5f1.5@1*.8 3f1@3*.9','a4':'0f3@1*.9 .5f3@2*.8 1f3@3 3f1@2*.7 3.5f.5@1*.7',
'a5':'0f3@0 .25f3@1*.8 .5f3@2*.85 .75f3@3 2f2@2*.7 2.5f1.5@3*.8 3.5f.5@1*.7','a6':'0f2@0*.8 .5f2@3*.9 1.5f2@2*.8 2f2@1*.7 3f1@3','a7':'0f2@0 .5f2@1*.8 1f2@2*.9 1.5f2@3 2f2@2*.9 2.5f1.5@3 3f1@2 3.5f.5@3*1.1','a8':'0f2@0 .5f2@2*.8 .75f2@3*.7 1f2@1*.8 1.5f2@2*.9 2f2@0 2.5f1.5@2*.8 2.75f1@3*.8 3f1@2*.9 3.5f.5@3*1.05',
'r1':'0f4@0*1.1 .1f3.9@1 .2f3.8@2 .3f3.7@3*1.1 2f2@3*.8 2.5f1.5@2*.7','r2':'0f4@0*.9 1f3@1*.7 2f2@2*.8 3f1@3*.9','r3':'0f4@0 .5f3@2*.8 1f3@3 2.5f1.5@1*.7','r4':'0f4@0*.9 .1f3.9@1*.8 .2f3.8@2*.8 .3f3.7@3*.9','r5':'0f3@0 .08f3@2*.9 .16f3@3 1.5f2@1*.8 2f2@2*.9 3f1@3*.8','r6':'0f4@0 .1f3.9@1*.9 .2f3.8@2*.9 .3f3.7@3 2f2@1*.7 3f1@2*.7 3.5f.5@3*.8'}
def mes(k):
    o=[]
    for x in M[k].split():
        b,t,d,i,f=re.fullmatch(r'([\d.]+)([a-z])([\d.]+)(?:@(\d))?(?:\*([\d.]+))?',x).groups(); o.append([float(b),t,float(d),int(i or 0),round(float(f or 1),2)])
    return o
SG=[[c.split() for c in x.split('|')] for x in ('a1 a2|a3 a4|a5 a6|a7|a8|r1 r2 r3 r4|r5 a2|r3 a6|r1 a4|r5 a1|a7|a3|r4 a2','a4 a1|a6 a5|a2 a3|a8|a7|r6 r3 r5 r2|r1 a3|r5 a4|r6 a2|r3 a5|a3|a8|r1 r4','r5 a6|r2 a1|r4 a5|a3|a5|r4 r1 r2 r6|r3 a4|r6 a1|r5 a3|r4 a6|a2|a7|r3 r2')]
# nom, doigté, temps, basse (q, x), nappe, supplément, puis pour chaque tour (synthé, guitare)
DO='groove:"doom",'; PO='groove:"metalPose",'
L=[("Asus4","5-x-7-7-5-x",8,(7,0),'A3 E4 D5','',('0 A4 1|1 A#4 1|2 D5 5.5 v','4.5 F5 .5 f|5 E5 .5|5.5 D5 .5|6 E5 1.5 v'),('4 A4 .5|4.5 A#4 .5|5 D5 2.5 v','0 E5 1|1 F5 1|2 E5 5 v'),('2 E5 1|3 D5 1|4 A4 3.5 v','')),
 ("Bbmaj7","6-x-7-7-6-x",8,(7,0),'A#3 F4 D5','',('0 D5 1|1 E5 1|2 F5 5.5 v','4 G5 .5 f|4.5 A5 .5|5 A#5 .5|5.5 A5 2 l v'),('4 D5 .5|4.5 E5 .5|5 F5 2.5 v','0 F5 1|1 G5 1|2 A5 5.5 v'),('','2 A5 1|3 G5 1|4 F5 3.5 v')),
 ("C#dim7","9-x-8-9-8-x",8,(3,0),'A#3 G4 E5','',('0 F5 1|1 E5 1|2 G5 5.5 v','4 E5 .5 f|4.5 G5 .5|5 A#5 .5|5.5 C#6 2 v'),('4 F5 .5|4.5 E5 .5|5 G5 2.5 v','0 G5 1|1 A5 1|2 A#5 5.5 t v'),('2 C#5 1|3 D5 1|4 E5 3.5 v','')),
 ("Dm(maj7)","10-x-11-10-10-x",4,(-5,0),'A3 F4 C#5','',('0 G5 .5|.5 F5 .5|1 A5 2.75 v',''),('','0 A5 .5|.5 A#5 .5|1 C#6 2.75 v'),('','1 F5 .5|1.5 G5 .5|2 A5 1.75 v')),
 ("Em7b5","12-x-12-12-11-x",4,(3,3),'A#3 G4 D5','',('0 A5 .5|.5 G5 .5|1 A#5 2.75 v',''),('','0 A#5 .5|.5 C#6 .5|1 D6 2.75 g v'),('1 G5 .5|1.5 A5 .5|2 A#5 1.75 v','')),
 ("A","x-12-14-14-14-x",16,(7,0),'A3 E4 A4 C#5',DO,('0 A#5 .5|.5 C#6 6 v|7 A#5 .5|7.5 A5 6 l v','4 E5 .5 f|4.5 F5 .5|5 G5 .5|5.5 A5 2 G v|9.5 D6 .5|10 C#6 .5|10.5 A#5 .5|11 E5 3.5 v'),('4 A5 .5|4.5 A#5 .5|5 C#6 2.5 v|9.5 G5 .5|10 A5 .5|10.5 A#5 .5|11 A5 3.5 v','0 D6 .5|.5 E6 6 T v F|7 D6 .5|7.5 C#6 6 l v'),('0 A5 .5|.5 A#5 .5|1 A5 5 v','7 A5 .5|7.5 A#5 .5|8 C#6 6 v')),
 ("Gm","x-10-12-12-11-x",8,(7,0),'A#3 G4 D5',PO,('0 A#5 5 v|5.5 A5 .5|6 G5 1.75 v','2 D5 .5 f|2.5 F5 .5|3 G5 2 v'),('2 G5 .5|2.5 A5 .5|3 A#5 2.5 v','0 D6 5 v|5.5 C#6 .5|6 A#5 1.75 v'),('0 D5 2.5 v|3 F5 .5|3.5 G5 .5|4 A#5 3.5 v','')),
 ("Fmaj7#5","x-8-7-6-5-x",8,(4,0),'A3 F4 C#5',PO,('0 A5 5 v|5.5 G5 .5|6 F5 1.75 v','2 F5 .5 f|2.5 A5 .5|3 C#6 2 v'),('2 E5 .5|2.5 G5 .5|3 F5 2 v','0 C#6 5 v|5.5 A#5 .5|6 A5 1.75 l v'),('','0 E5 2.5 v|3 F5 .5|3.5 G5 .5|4 A5 3.5 v')),
 ("Em7b5","x-7-8-7-8-x",8,(3,9),'A#3 E4 D5',PO,('0 G5 5 v|5.5 F5 .5|6 E5 1.75 v','2 E5 .5 f|2.5 G5 .5|3 A#5 2 t v'),('2 D5 .5|2.5 F5 .5|3 E5 2 v','0 A#5 5 v|5.5 A5 .5|6 G5 1.75 v'),('0 A#4 2.5 v|3 D5 .5|3.5 F5 .5|4 G5 3.5 v','')),
 ("Dm","x-5-7-7-6-x",8,(-5,0),'A3 F4 D5',PO,('0 F5 5 v|5.5 E5 .5|6 D5 1.75 v','2 A5 .5 f|2.5 C#6 .5|3 D6 2 v'),('2 C#5 .5|2.5 E5 .5|3 D5 2 v','0 A5 5 v|5.5 G5 .5|6 F5 1.75 v'),('','0 D5 2.5 v|3 F5 .5|3.5 A5 .5|4 D6 3.5 G v')),
 ("C#dim7","x-4-5-3-5-x",4,(3,-4),'A#3 E4 C#5','',('0 E5 2.5 v|3 D5 .5|3.5 C#5 .5',''),('','0 G5 2.5 v|3 F5 .5|3.5 E5 .5'),('1 G5 .5|1.5 F5 .5|2 E5 1.75 v','')),
 ("Bbmaj7","6-x-7-7-6-x",4,(7,0),'A#3 F4 D5','',('0 D5 2.5 v|3 C#5 .5|3.5 A#4 .5',''),('','0 F5 2.5 v|3 E5 .5|3.5 D5 .5'),('','1 A5 .5|1.5 G5 .5|2 F5 1.75 v')),
 ("A","5-x-7-6-5-x",8,(7,0),'A3 E4 C#5','',('0 A4 5 v','3 C#5 .5 f|3.5 D5 .5|4 E5 3 v'),('3 E5 .5|3.5 D5 .5|4 A4 3 v','0 C#5 5 l v'),('0 E5 2.5 v|3 D5 .5|3.5 C#5 .5|4 A4 3.5 v',''))]
for x in SG:
    p=[m for c in x for m in c]; assert [len(c)*4 for c in x]==[l[2] for l in L] and all(u!=v for u,v in zip(p,p[1:])),p
ph=[[],[],[]]; ch=[]; t0=0
for k,(n,v,d,(q,x),na,sup,*T) in enumerate(L):
    for t in range(3): ph[t]+=[[z[1],t0+z[0],z[2]]+z[3:] for z in P(T[t][0])]
    b1,b2=ba(d,q,x); t0+=d
    ch.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",%s%sbasseLigne:%s,basseLigne2:%s,nappeNotes:%s,soloEcrit:%s,soloEcrit2:%s,soloEcrit3:%s}'%(n,d,v,K,sup,''.join('riff%s:%s,'%(['','2','3'][t],j([mes(z) for z in SG[t][k]])) for t in range(3)),j(b1),j(b2),j(na.split()),*[j(P(T[t][1])) for t in range(3)]))
ID="metal-main-lit-gamme"
OG='''{id:"%s", lecons:{harmonique:3, modal:3, voicings:2, basses:2}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", melodieDes:5, batterieDes:5, voix:"guitar", echo:true, nappeAccord:true, nappe:"chaudeE", phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1959 : idée A de La phrygien dominant, sur le modèle du Mur */
name:"La main lit la gamme — La phrygien dominant, on monte et on redescend", tempo:76, groove:"atmos",
desc:"Le geste : lis la gamme avec la note grave. En montant, sur la corde de Mi : La, Si♭, Do#, Ré, Mi. Ça se resserre, et un grand La s'ouvre en case 12. En redescendant, sur la corde de La : Sol, Fa, Mi, Ré, Do#, puis Si♭ et La. Pour improviser : La phrygien dominant partout (La Si♭ Do# Ré Mi Fa Sol). Monte avec la main, tiens une note en haut, puis laisse-toi redescendre.",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,K,NIV,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
i=s.index('{id:"metal-echharm-phrygien-dom"'); k=fin_grille(s,i); assert s[k]==','; s=s[:k+1]+'\n'+OG+s[k:]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1959 : nouvelle grille, La main lit la gamme — La phrygien dominant qui monte puis redescend le manche, folk, synthé lead et guitare (Metal)"],   // v1959\n'%ID)
s=rep(s,'>v1958 · 30/12</div>','>v1959 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
