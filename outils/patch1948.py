# python3 outils/patch1948.py [base v1947] — v1948 : échelles 2/7, La phrygien (Jérémy : « C »). « La phrygien — le serpent à sept temps » remplace « Échelle des modes 6/7 · La phrygien » (metal-echelle-phrygien, même id, Metal, 7/8 ♩ 132).
# La corde de La à vide dessous, une triade glisse dessus ; ajouté à la maquette : une sortie de deux accords (Sol m, Si♭) où la basse quitte enfin le La, et retombe Si♭ → La au bouclage. 32 s par tour. Nouveau rythme metalSept (3 + 2 + 2). jeuVivant (v1947).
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
   ("Bb","6-x-8-7-6-x",RP,(-5,0),'0 D5 1.25 v|1.5 F5 .5|2 A#5 2 v|4.5 A5 .5|5 F5 .5|5.5 D5 1.25 v','.5 D6 .5|1 F6 2.5 g v F|3.75 D6 .5|4.25 C6 .25|4.5 A#5 2.25 t v')]
OG=grille("metal-echelle-phrygien",'lecons:{modal:3, metrique:2, voicings:2, immobile:2}, root:"A", sig:3.5, scale:"A:2", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"clarinette", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1948 : réécrite */',
 "La phrygien — le serpent à sept temps (Échelle des modes 6/7, version Metal)",132,"metalSept",
 "Le geste : la corde de La à vide gronde, et une triade glisse dessus, cases 5, 6, 8, puis revient. À la fin, la basse quitte le La : Sol, Si♭, et elle retombe d'une case. Compte 3 + 2 + 2 : la corde grave, puis le reste. Pour improviser : La phrygien partout (La Si♭ Do Ré Mi Fa Sol). Le Si♭ est la couleur : appuie dessus, puis laisse-le tomber sur le La.",
 [(n,v,K,7,r,bas(*q)) for (n,v,r,q,m1,m2) in L],[list(zip('ssggssgggs',[P(x[4]) for x in L])),list(zip('ggssggsssg',[P(x[5]) for x in L]))])
i=s.index('{id:"metal-echelle-phrygien"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'\nescalier5:{label:','''
metalSept:{label:"🤘 Metal 7/8 (3 + 2 + 2)", kit:"metal", mesure:3.5,   // v1948
drum:{kick:[[0,1],[1.5,.85],[2,.6]],snare:[[2.5,1]],hihat:[[0,.5],[.5,.3],[1,.3],[1.5,.5],[2,.3],[2.5,.5],[3,.3]]},
drumB:{kick:[[0,1],[1,.6],[1.5,.85]],snare:[[2.5,1],[3.25,.3]],hihat:[[0,.5],[.5,.3],[1,.3],[1.5,.5],[2,.3],[2.5,.5]],hihatO:[[3,.35]]},
guitar:{mode:"strum",hits:[[0,.9],[1.5,.9],[2.5,.9]]}},
escalier5:{label:''')
s=rep(s,'["metal","metal gallop doom','["metal","metal metalSept gallop doom'); s=rep(s,'\nmetal:"guitar", gallop:"guitar",','\nmetal:"guitar", metalSept:"guitar", gallop:"guitar",')
s=rep(s,'["blast","Black","blast"]]]','["blast","Black","blast"],["metalSept","Metal 7/8","3 + 2 + 2"]]]')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["metal-echelle-phrygien","v1948 : La phrygien réécrite — le serpent à sept temps, clarinette et guitare saturée (Metal)"],   // v1948\n')
s,n=re.subn(r'\n\["metal-echelle-phrygien","v(?!1948)\d+[^\n]*\],[^\n]*','',s); print('anciennes nouveautés retirées :',n)
s,n=re.subn(r'\n"metal-echelle-phrygien":[\d.]+,','',s); print('volumes automatiques retirés :',n)
s=rep(s,'metal-djent-locrien metal-echelle-phrygien metal-echelle-locrien','metal-djent-locrien metal-echelle-locrien')
s=rep(s,'>v1947 · 29/12</div>','>v1948 · 29/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
