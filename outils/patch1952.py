# python3 outils/patch1952.py [base v1951] — v1952 : échelles 3/7, La locrien (Jérémy : « C »). « La locrien — la porte murée » remplace « Échelle des modes 7/7 · La locrien » (metal-echelle-locrien, même id, Metal, ♩ 132).
# Partie 1, valse en arpèges : tout mène à Si♭, le Fa 7 l'appelle, on tombe sur La m7♭5. Partie 2, ajoutée à la maquette, 4/4 en accords posés : la porte s'ouvre, on est chez soi en Si♭, puis le Fa 7 referme. 51 s par tour, trois mélodies, la mélodie entre au 9e accord. Nouveaux rythmes metalValse et metalPose.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:1, basseDb:-4.5, basseHarmoniques:-12, soloDb:-7.3, phraseDb:3, jeuVivant:true'   # mesurés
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
K="A:6"
def b3(q,x): return (B(f"0,0,1.9 2,{q},.9 3,0,1.9 5,{x},.9"), B(f"0,0,.9 1,{q},.4 1.5,0,.4 2,{q},.9 3,0,.9 4,{q},.4 4.5,0,.4 5,{x},.9"))
def b4(q,x): return (B(f"0,0,2.4 2.5,0,.4 3,{q},.9 4,0,1.4 5.5,0,.4 6,{q},.9 7,{x},.9"),
                     B(f"0,0,.9 1,0,.4 1.5,{q},.9 2.5,0,.4 3,{q},.4 3.5,0,.4 4,0,.9 5,0,.4 5.5,{q},.9 6.5,0,.4 7,{x},.9"))
S1=R([0,"p",2.3],[2.5,"h",.9],[3.5,"h",.4]); S2=R([0,"b",.9],[.5,"h",1.4],[2,"h",.4],[3,"h",.9]); S3=R([0,"b",1.4],[1.5,"h",.9],[2.5,"h",1.4]); S4=R([0,"p",1.4],[1.5,"h",.4],[2,"h",.4],[3,"h",.9])
O='sig:4,groove:"metalPose",'+RR('[%s,%s]'%(S1,S2),'[%s,%s]'%(S3,S4))
L=[("Am7b5","5-x-5-5-4-x",(3,5),'0 D#5 2.5 v|3 C5 .5|3.5 A4 2 v','0 A4 .5|.5 C5 .5|1 D#5 2.25 l v|3.5 D5 .5|4 C5 1.75 v'),
   ("Ebmaj7","x-6-8-7-8-x",(-5,0),'0 D5 2.5 v|3 D#5 .5|3.5 G5 2 v','0 G5 .5|.5 F5 .5|1 D#5 1|2 G5 .5|2.5 A#5 3 t v'),
   ("Dm7","x-5-7-5-6-x",(-5,-5),'0 F5 1.5 v|2 A5 .5|2.5 C6 .5|3 A5 2.5 v','0 A5 2.5 v|3 G5 .5|3.5 F5 .5|4 D5 1.75 v'),
   ("Gm7","3-x-3-3-3-x",(7,3),'0 A#5 2.5 t v|3 A5 .5|3.5 G5 .5|4 D5 1.75 v','0 D5 .5|.5 F5 .5|1 G5 2 v|3.5 A5 .5|4 A#5 1.75 v'),
   ("Am7b5","5-x-5-5-4-x",(3,5),'0 C5 .5|.5 D#5 .5|1 G5 2 v|3.5 F5 .5|4 D#5 1.75 v','0 C6 1.5 v|2 A5 .5|2.5 G5 .5|3 D#5 2.5 t v'),
   ("Ebmaj7","x-6-8-7-8-x",(-5,-1),'0 A#5 2.5 v|3 A5 .5|3.5 G5 .5|4 D#5 1.75 v','0 D6 2.5 G v|3 C6 .5|3.5 A#5 .5|4 G5 1.75 v'),
   ("Cm7","x-3-5-3-4-x",(-5,-5),'0 C5 .5|.5 D#5 .5|1 G5 .5|1.5 A#5 2 v|4 C6 1.75 G v','0 D#5 1.5 v|2 F5 .5|2.5 G5 .5|3 C6 2.5 v'),
   ("F7","x-8-7-8-6-x",(7,4),'0 D#6 2.5 t v|3 D6 .5|3.5 C6 .5|4 A5 1.75 v','0 A5 .5|.5 A#5 .5|1 C6 2 v|3.5 A5 .5|4 F5 1.75 v')]
L4=[("Bb","6-x-8-7-6-x",(7,0),'0 D5 .5|.5 F5 .5|1 A#5 3.5 v|5 A5 .5|5.5 F5 2 v','0 F5 .5|.5 A#5 .5|1 D6 3 G v|4.5 D#6 .5|5 F6 2.5 G v F'),
    ("Dm/A","5-x-7-7-6-x",(5,0),'0 A5 2.5 v|3 G5 .5|3.5 F5 .5|4 D5 3 v','0 D6 1.5 v|2 C6 .5|2.5 A5 .5|3 F5 .5|3.5 A5 3.5 v'),
    ("Gm","3-x-5-3-3-x",(7,7),'.5 G5 .5|1 A#5 .5|1.5 D6 3 G v|5 C6 .5|5.5 A#5 2 v','0 A#5 3 v|3.5 A5 .5|4 G5 1.5 v|6 D5 1.5 v'),
    ("Eb","x-6-5-3-4-x",(-5,-6),'0 G5 2.5 v|3 F5 .5|3.5 G5 .5|4 A#5 2.5 t v|7 G5 .5','0 D#5 .5|.5 F5 .5|1 G5 2.5 v|4 A#5 3 v'),
    ("Bb","6-x-8-7-6-x",(7,0),'0 F5 1 v|1 G5 .5|1.5 F5 .5|2 D5 2 v|4.5 F5 .5|5 A#5 2.5 v','.5 A#5 .5|1 C6 .5|1.5 D6 2.5 G v|4.5 C6 .5|5 A#5 2.5 v'),
    ("Dm/A","5-x-7-7-6-x",(5,5),'0 C6 .5|.5 A#5 .5|1 A5 3 v|4.5 F5 .5|5 D5 2.5 v','0 A5 .5|.5 C6 .5|1 D6 2.5 v|4 A5 .5|4.5 F5 3 v'),
    ("Cm","x-3-5-5-4-x",(-5,-5),'0 D#5 .5|.5 G5 .5|1 C6 3 G v|4.5 D6 .5|5 D#6 2.5 t v','0 G5 2.5 v|3 F5 .5|3.5 D#5 .5|4 C5 3 v'),
    ("F7","x-8-7-8-6-x",(7,5),'0 C6 2.5 v|3 A#5 .5|3.5 A5 .5|4 F5 2.5 v|7 D#5 .75','0 A5 .5|.5 C6 .5|1 D#6 3 t v|4.5 C6 .5|5 A5 2.5 v')]
T3=[('0 D#5 .5|.5 D5 .5|1 C5 1.75 v','3 D#5 .5|3.5 D5 .5|4 A4 1.75 v'),('0 G5 .5|.5 F5 .5|1 D#5 1.75 v','3 G5 .5|3.5 F5 .5|4 A#5 1.75 v'),
    ('0 F5 .5|.5 G5 .5|1 A5 1.75 v','3 F5 .5|3.5 G5 .5|4 C6 1.75 G v'),('0 D5 .5|.5 F5 .5|1 G5 1.75 v','3 D6 .5|3.5 C6 .5|4 A#5 1.75 v'),
    ('0 D#5 .5|.5 F5 .5|1 G5 1.75 v','3 D#6 .5|3.5 D6 .5|4 C6 1.75 v'),('0 D5 .5|.5 D#5 .5|1 G5 1.75 v','3 A#5 .5|3.5 A5 .5|4 G5 1.75 v'),
    ('0 C5 .5|.5 D5 .5|1 D#5 1.75 v','3 G5 .5|3.5 A5 .5|4 A#5 1.75 t v'),('0 F5 .5|.5 G5 .5|1 A5 1.75 v','3 C6 .5|3.5 D6 .5|4 D#6 1.75 t v'),
    ('0 A#5 4 v|4.5 A5 .5|5 F5 2.5 v',''),('','0 F5 .5|.5 A5 .5|1 D6 3 v|4.5 C6 .5|5 A5 2.5 v'),('0 G5 3 v|3.5 A5 .5|4 A#5 3 v',''),('','0 A#5 .5|.5 G5 .5|1 D#5 3 v|4.5 F5 .5|5 G5 2.5 v'),
    ('0 D5 3 v|3.5 D#5 .5|4 F5 3 v',''),('','0 F5 2.5 v|3 G5 .5|3.5 A5 .5|4 D6 3 G v'),('0 D#5 2.5 v|3 D5 .5|3.5 C5 .5|4 G5 3 v',''),('','0 C6 2.5 v|3 A#5 .5|3.5 A5 .5|4 F5 1.5 v|6 A5 .5|6.5 C6 1 v')]
DU=[6]*8+[8]*8
OG=grille("metal-echelle-locrien",'lecons:{cadences:3, modal:3, metrique:2, voicings:1}, root:"A", sig:3, scale:"A:6", fondamentale:"nom", feel:"droit", melodieDes:8, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"shakuhachi", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1952 : réécrite */',
 "La locrien — la porte murée (Échelle des modes 7/7, version Metal)",132,"metalValse",
 "Le geste : une valse où tout mène à Si♭. Le Fa 7 l'appelle, et tu tombes sur La m7♭5. Puis la porte s'ouvre, à quatre temps : te voilà en Si♭, accords posés, jusqu'au Fa 7 qui referme. Pour improviser : La locrien partout (La Si♭ Do Ré Mi♭ Fa Sol), ce sont les notes de Si♭ majeur. Dans la valse, appuie sur le Mi♭ ; derrière la porte, chante autour du Si♭ et du Ré.",
 [(n,v,K,6,"",b3(*q)) for (n,v,q,m1,m2) in L]+[(n,v,K,8,O,b4(*q)) for (n,v,q,m1,m2) in L4],
 [list(zip('ssggssgg'+'ssggssgs',[P(x[3]) for x in L+L4])),list(zip('ggssggss'+'ggssggsg',[P(x[4]) for x in L+L4]))])
ph3=[]; t0=0
for (c,g),d in zip(T3,DU):
    ph3+=[[n[1],t0+n[0],n[2]]+n[3:] for n in (P(c) if c else [])]; t0+=d
OG=rep(OG,'\nchords:[','\nphrase3:'+j(ph3)+',\nchords:['); m=OG.split(',soloEcrit2:'); assert len(m)==17
for k,(c,g) in enumerate(T3): m[k+1]=re.sub(r'\}(,\n|\]\}$)',lambda z:',soloEcrit3:'+j(P(g) if g else [])+'}'+z[1],m[k+1],count=1)
OG=',soloEcrit2:'.join(m); assert OG.count('soloEcrit3:')==16
i=s.index('{id:"metal-echelle-locrien"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'\nescalier5:{label:',"""
metalValse:{label:"🤘 Metal 3/4 (valse, arpèges)", kit:"metal", mesure:3,   // v1952
drum:{kick:[[0,1],[1.5,.5]],snare:[[2,.8]],hihat:[[0,.42],[1,.34],[2,.42]]},
drumB:{kick:[[0,1],[2.5,.5]],snare:[[1,.4],[2,.8]],hihat:[[0,.42],[.5,.28],[1,.34],[1.5,.28],[2,.42]]},
guitar:{mode:"arp",garderArp:true,arpTient:3,vel:0.6,arpOrdre:[0,1,2,3,2,1],arpOrdre2:[0,2,3,2,1,2],hits:[[0],[.5],[1],[1.5],[2],[2.5]]}},
metalPose:{label:"🤘 Metal 4/4, accords posés", kit:"metal",   // v1952
drum:{kick:[[0,1],[2.5,.8]],snare:[[2,1]],hihat:[[0,.5],[1,.4],[2,.5],[3,.4]]},
drumB:{kick:[[0,1],[1.5,.6],[2.75,.6]],snare:[[2,1],[3.75,.3]],hihat:[[0,.5],[1,.4],[2,.5]],hihatO:[[3,.4]]},
guitar:{mode:"strum",db:7,hits:[[0,2.4],[2.5,.9],[3.5,.4,"u"]]}},
escalier5:{label:""")
s=rep(s,'["metal","metal metalSept metalOuvert gallop','["metal","metal metalSept metalOuvert metalValse metalPose gallop'); s=rep(s,'metalOuvert:"guitar", gallop:"guitar",','metalOuvert:"guitar", metalValse:"guitar", metalPose:"guitar", gallop:"guitar",')
s=rep(s,'["metalOuvert","Metal ouvert","arpèges"]]]','["metalOuvert","Metal ouvert","arpèges"],["metalValse","Metal 3/4","valse, arpèges"],["metalPose","Metal posé","accords et relances"]]]')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["metal-echelle-locrien","v1952 : La locrien réécrite — la porte murée, valse puis quatre temps, shakuhachi et guitare saturée (Metal)"],   // v1952\n')
s,n=re.subn(r'\n\["metal-echelle-locrien","v(?!1952)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"metal-echelle-locrien":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'metal-djent-locrien metal-echelle-locrien ','metal-djent-locrien ')
s=rep(s,'>v1951 · 30/12</div>','>v1952 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
