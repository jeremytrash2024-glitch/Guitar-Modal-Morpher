# python3 outils/patch1962.py [base v1961] — v1962 : nouvelle grille Metal « Les deux tierces » (idée C de La phrygien b4 ; Jérémy : « B et C »).
# La 7#9 a Do et Do# à la fois. La main redescend le manche (12, 10, 8, 7, 6, 5), La m puis La : le Do# gagne. Ensuite les deux se disputent : Fa / Fa aug, Do/Mi / Do# dim/Mi, un seul doigt ; Sol m7♭5 et La m remontent vers la case 12. Le violon tient, la guitare répond pendant la tenue ; l'inverse au 2e tour ; un accord chacun au 3e. 80 s par tour, trois tours de folk. Batterie et mélodie entrent au 5e accord.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:15.8, basseDb:-1.5, basseHarmoniques:-12, soloDb:-6.3, phraseDb:8.6, nappeDb:2.5, nappeDebutDb:3, jeuVivant:true'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
MOTS={'v':'vib','t':'tiré½','T':'tiré','l':'lâché½','g':'glissé½','G':'glissé','f':'fantôme','F':'fort'}
def P(txt):
    o=[]
    for x in (txt.split('|') if txt else []):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(MOTS[z] for z in a[3:])] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
K="A:harmonicMajor:2"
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
SG=[[c.split() for c in x.split('|')] for x in ('a1 a3|a2 a5|a4 a6|a3 a2|a7|a8|r1 r4|r5 a1|r3 a4|r2 a6|r5 a3|r1 a2|r3 a5','a6 a4|a1 a3|a5 a2|a8 a1|a3|a5|r6 r2|r3 a2|r5 a6|r1 a5|r6 a4|r2 a3|r4 a1','r5 a2|r3 a6|r2 a1|r4 a5|a2|a4|r3 r6|r1 a6|r2 a5|r4 a3|r1 a1|r5 a4|r6 a6')]
# nom, doigté, temps, basse (q, x), nappe, supplément, puis pour chaque tour (synthé, guitare)
DO='groove:"doom",'; PO='groove:"metalPose",'
L=[("A7#9","x-12-11-12-13-x",8,(7,0),'A3 G4 C#5','',('0 G5 1|1 A5 1|2 C6 5.5 v','4 C#5 .5 f|4.5 E5 .5|5 G5 2.5 v'),('4 F5 .5|4.5 E5 .5|5 C#5 2.5 v','0 E5 1|1 F5 1|2 G5 5 v'),('2 E5 1|3 F5 1|4 G5 3.5 v','')),
 ("Gm7b5","x-10-11-10-11-x",8,(3,0),'A#3 G4 C#5','',('0 C6 1|1 A5 1|2 A#5 5.5 v','4 F5 .5 f|4.5 G5 .5|5 C#6 2.5 v'),('4 G5 .5|4.5 A5 .5|5 F5 2.5 v','0 G5 1|1 A5 1|2 A#5 5.5 t v'),('','2 G5 1|3 F5 1|4 C#5 3.5 v')),
 ("Fmaj7","x-8-10-9-10-x",8,(7,0),'A3 F4 C5','',('0 A#5 1|1 G5 1|2 A5 5.5 v','4 C5 .5 f|4.5 E5 .5|5 F5 2.5 v'),('4 G5 .5|4.5 F5 .5|5 E5 2.5 v','0 A#5 1|1 A5 1|2 C6 5.5 v'),('2 F5 1|3 G5 1|4 A5 3.5 v','')),
 ("Edim7","x-7-8-6-8-x",8,(3,5),'A#3 G4 C#5','',('0 A5 1|1 F5 1|2 G5 5.5 v','4 E5 .5 f|4.5 G5 .5|5 A#5 2.5 t v'),('4 F5 .5|4.5 G5 .5|5 E5 2.5 v','0 C6 1|1 A#5 1|2 C#6 5.5 t v'),('','2 A5 1|3 C6 1|4 A#5 3.5 l v')),
 ("Bbm(maj7)","6-x-7-6-6-x",4,(7,0),'A#3 F4 C#5','',('0 F5 3.5 v',''),('','0 C6 .5|.5 A#5 .5|1 A5 2.75 v'),('1 G5 .5|1.5 F5 .5|2 C#5 1.75 v','')),
 ("Am","5-x-7-5-5-x",4,(7,0),'A3 E4 C5','',('0 G5 .5|.5 F5 .5|1 C5 2.5 v',''),('','0 A#5 .5|.5 G5 .5|1 E5 2.75 l v'),('','1 F5 .5|1.5 G5 .5|2 A5 1.75 v')),
 ("A","5-x-7-6-5-x",8,(7,-5),'A3 E4 C#5',PO,('','0 C5 .5|.5 C#5 3 t v|4 E5 .5|4.5 F5 .5|5 A5 2.5 v'),('0 C6 .5|.5 C#6 3 v|4 A#5 .5|4.5 G5 .5|5 E5 2.5 v',''),('0 C5 .5|.5 C#5 2.5 v','4 E5 .5|4.5 G5 .5|5 C#6 2.5 t v')),
 ("F","x-8-7-5-6-x",8,(7,0),'A3 F4 C5',PO,('0 A4 .5|.5 C5 .5|1 F5 3 v|4.5 E5 .5|5 C5 2.5 v',''),('','0 C6 .5|.5 E6 .5|1 F6 3 g v F|4.5 E6 .5|5 C6 2.5 v'),('0 C5 2.5 v|3 E5 .5|3.5 G5 .5|4 A5 3.5 v','')),
 ("Fmaj7#5","x-8-7-6-5-x",8,(4,0),'A3 F4 C#5',PO,('','0 A4 .5|.5 C#5 .5|1 F5 3 g v|4.5 E5 .5|5 C#5 2.5 v'),('0 A5 .5|.5 G5 .5|1 F5 3 v|4.5 G5 .5|5 A5 2.5 v',''),('','0 C#5 2.5 v|3 E5 .5|3.5 G5 .5|4 A5 3.5 v')),
 ("C/E","x-7-5-5-5-x",8,(3,0),'C4 E4 G4 C5',PO,('0 E5 .5|.5 G5 .5|1 C6 3 v|4.5 A#5 .5|5 G5 2.5 v',''),('','0 C6 2.5 v|3 A#5 .5|3.5 A5 .5|4 G5 3 v'),('0 G5 3 v|3.5 F5 .5|4 E5 3.5 v','')),
 ("C#dim/E","x-7-5-6-5-x",8,(3,0),'C#4 E4 G4 C#5',PO,('','0 E5 .5|.5 G5 .5|1 C#6 3 v|4.5 A#5 .5|5 G5 2.5 v'),('0 C#6 2.5 v|3 A#5 .5|3.5 A5 .5|4 G5 3 v',''),('','0 G5 3 v|3.5 A5 .5|4 C#6 3.5 v')),
 ("Gm7b5","x-10-11-10-11-x",8,(3,1),'A#3 G4 C#5',PO,('0 A#5 2.5 v|3 A5 .5|3.5 G5 .5|4 F5 3 v',''),('','0 F5 .5|.5 G5 .5|1 A#5 .5|1.5 C#6 2.5 g v|4.5 C6 .5|5 A#5 2.5 v'),('0 C#6 3 v|3.5 C6 .5|4 A#5 3.5 v','')),
 ("Am","x-12-14-14-13-x",8,(7,0),'A3 E4 C5','',('','0 E5 .5|.5 A5 .5|1 C6 3 G v|4.5 A#5 .5|5 A5 2.5 v'),('0 E5 2.5 v|3 F5 .5|3.5 E5 .5|4 C5 3 v',''),('','0 C6 3 l v|3.5 G5 .5|4 E5 3.5 v'))]
for x in SG:
    p=[m for c in x for m in c]; assert [len(c)*4 for c in x]==[l[2] for l in L] and all(u!=v for u,v in zip(p,p[1:])),p
ph=[[],[],[]]; ch=[]; t0=0
for k,(n,v,d,(q,x),na,sup,*T) in enumerate(L):
    for t in range(3): ph[t]+=[[z[1],t0+z[0],z[2]]+z[3:] for z in P(T[t][0])]
    b1,b2=ba(d,q,x); t0+=d
    ch.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",%s%sbasseLigne:%s,basseLigne2:%s,nappeNotes:%s,soloEcrit:%s,soloEcrit2:%s,soloEcrit3:%s}'%(n,d,v,K,sup,''.join('riff%s:%s,'%(['','2','3'][t],j([mes(z) for z in SG[t][k]])) for t in range(3)),j(b1),j(b2),j(na.split()),*[j(P(T[t][1])) for t in range(3)]))
ID="metal-deux-tierces"
OG='''{id:"%s", lecons:{harmonique:3, modal:3, voicings:2, basses:2}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", melodieDes:4, batterieDes:4, voix:"guitar", echo:true, nappeAccord:true, nappe:"chaudeE", phraseSon:"violon", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1962 : idée C de La phrygien b4 */
name:"Les deux tierces — La phrygien b4, Do ou Do# ?", tempo:72, groove:"atmos",
desc:"Le geste : La 7#9 a les deux tierces à la fois, Do et Do#. La main redescend tout le manche, La m arrive, puis un doigt avance d'une case : La. Ensuite Do et Do# se répondent, corde de Sol, case 5 puis 6, et tu remontes. Pour improviser : La phrygien b4 partout (La Si♭ Do Do# Mi Fa Sol). Tiens le Do, puis glisse sur le Do#.",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,K,NIV,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
i=s.index('{id:"metal-echhmaj-phrygien-b4"'); k=fin_grille(s,i); assert s[k]==','; s=s[:k+1]+'\n'+OG+s[k:]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1962 : nouvelle grille, Les deux tierces — La phrygien b4, Do ou Do#, folk, violon et guitare (Metal)"],   // v1962\n'%ID)
s=rep(s,'>v1961 · 30/12</div>','>v1962 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
