# python3 outils/patch1906.py [base v1905] — v1906 : la double harmonique réécrite entièrement (Jérémy : « j'aime bien jouer cette gamme mais là ça va pas », tonalité à mon choix). Idée A choisie sur trois (planche et enregistrements) : « Trois doigts montent, le Mi reste », Mi double harmonique, Rock.
# L'ancienne (Échelle hongroise 4/7, en La : synthé sur deux notes, guitare en trémolo) est retirée. Le geste : Mi → Fa maj7, la main monte d'une case sauf le Mi (corde de Si, case 5) ; il ne descend sur Ré# qu'au dernier accord.
# Modèle Rock + ce que Jérémy a demandé sur « Le Sib chante en haut » : départ allégé, la batterie entre au 3e accord ; accord posé puis relances (groove rockPose) ; un tour de rythmique seule ; Solo présent.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:12, basseDb:-4.5, basseHarmoniques:-12, soloDb:-3, phraseDb:11.5'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
M={'v':'vib','g':'glissé','t':'tiré','h':'tiré½'}
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(M[c] for c in a[3])] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
# le motif : le demi-ton, puis le grand saut (Mi Fa Sol#), transformé à chaque accord
T1=['0 E5 .5|.5 F5 .5|1 G#5 2 v|3 A5 .5|3.5 G#5 .5|4 B5 2.5 v|6.5 A5 .5|7 G#5 1',
    '0 F5 .5|.5 G#5 .5|1 A5 2 v|3 B5 .5|3.5 A5 .5|4 C6 2.5 hv|6.5 B5 .5|7 A5 1',
    '0 G#5 .5|.5 A5 .5|1 C6 2 v|3 B5 .5|3.5 A5 .5|4 G#5 2.5 v|6.5 F5 .5|7 E5 1',
    '0 F5 .5|.5 G#5 .5|1 A5 1.5 g|2.5 G#5 .5|3 F5 1|4 D#5 3.5 v']
T2=['0 E5 1 g|1 F5 .5|1.5 G#5 .5|2 B5 1.5 v|'+run(3.5,'A5 G#5')+'|4 F5 .5|4.5 E5 .5|5 F5 .5|5.5 G#5 .5|6 B5 2 v',
    '0 C6 1.5 v|1.5 B5 .5|2 A5 .5|2.5 G#5 .5|'+run(3,'A5 B5 C6 B5')+'|4 A5 .5|4.5 G#5 .5|5 F5 .5|5.5 G#5 .5|'+run(6,'A5 B5 C6 B5')+'|7 C6 1 v',
    run(0,'E5 F5 G#5 A5 B5 A5 G#5 A5')+'|2 C6 1.5 hv|3.5 B5 .5|'+run(4,'C6 B5 A5 G#5 F5 G#5 A5 B5')+'|6 E6 2 hv',
    '0 D#6 1.5 v|1.5 C6 .5|2 B5 .5|2.5 A5 .5|3 G#5 .5|3.5 F5 .5|4 D#5 3.5 v']
def ln(t,*n): return [[a,b,d] for (a,d),b in zip(t,n)]
R1=[(0,2),(2.5,1.5),(4,2),(6.5,.5),(7,.5),(7.5,.5)]; R2=[(0,1),(1,.5),(1.5,.5),(2.5,.5),(3,.5),(3.5,.5),(4,1),(5,.5),(5.5,.5),(6.5,.5),(7,.5),(7.5,.5)]
B=[(ln(R1,0,7,0,7,4,0),ln(R2,0,0,7,7,8,7,0,12,7,7,4,0)),   # Mi, puis Fa : le demi-ton
   (ln(R1,0,7,0,4,7,3),ln(R2,0,0,7,7,6,4,0,12,7,4,7,3)),   # Sol# → La
   (ln(R1,0,7,0,7,3,3),ln(R2,0,0,7,7,8,7,0,12,7,7,3,3)),   # Do → Si
   (ln(R1,0,4,0,-2,-3,-6),ln(R2,0,0,4,4,6,4,0,10,4,-2,-3,-6))]   # La Sol# Fa → Mi
SC="E:hungarianMinor:4"
ACC=[("E","x-7-6-4-5-x"),("Fmaj7","x-8-7-5-5-x"),("Am(maj7)","5-x-6-5-5-x"),("B7b5","x-2-3-2-4-x")]
ph=[list(zip('sgsg',map(P,T1))),list(zip('gsgs',map(P,T2)))]
O=grille("rock-mi-double-harm",'lecons:{immobile:2, harmonique:2, melodique:3, voicings:1}, root:"E", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:2, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseSon:"rudess", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1906 : la double harmonique réécrite, idée A de Jérémy */'%(SC,NIV),
 "Trois doigts montent, le Mi reste — Mi double harmonique",92,"rockPose",
 "Le geste : de Mi à Fa maj7, toute la main monte d'une case, sauf le Mi, corde de Si, case 5. Il ne descend qu'au dernier accord, sur le Ré#, et il revient. Pour improviser : Mi double harmonique partout (Mi Fa Sol# La Si Do Ré#). Pars du Mi, frôle le Fa, saute au Sol#. Fa et Ré# tirent vers le Mi, Do tire vers le Si.",
 [(n,v,SC,8,'',b) for (n,v),b in zip(ACC,B)],ph)
# l'ancienne sort, la nouvelle entre après « Le Ré au soleil »
i=s.index('{id:"rock-echhong-double-harm"'); z=fin_grille(s,i); c=s.rindex('      // v1033 — Échelle hongroise 4/7',0,i); e=z
while s[e] in ', \n': e+=1
s=s[:c]+'      '+s[e:]
a=s.index('{id:"rock-re-soleil"'); z=fin_grille(s,a); assert s[z]==','; s=s[:z+1]+'\n'+O+','+s[z+1:]
s=re.sub(r'\["rock-echhong-double-harm","[^"]*"\],[^\n]*\n','',s); s=rep(s,' rock-echhong-double-harm ',' '); s=re.sub(r'\n"rock-echhong-double-harm":[\d.]+,','',s)
assert 'rock-echhong-double-harm' not in s
s=rep(s,'rock7: {label:','''rockPose:{label:"🎸 Rock, accords posés et relances", kit:"rock",   // v1906
drum:{kick:[[0,1],[2.5,.75]],snare:[[1,.85],[3,.9]],hihat:[[0,.5],[.5,.35],[1,.5],[1.5,.35],[2,.5],[2.5,.35],[3,.5],[3.5,.35]]},
guitar:{mode:"strum",hits:[[0,2.4],[2.5,.9],[3.5,.4,"u"]]}},
rock7: {label:''')
s=rep(s,'[["power","rock rock7 punk','[["power","rock rock7 rockPose punk'); s=rep(s,'rock:"guitar", rock7:"guitar",','rock:"guitar", rock7:"guitar", rockPose:"guitar",')
s=rep(s,'["Rock",[["rock","Rock","en croches"],','["Rock",[["rock","Rock","en croches"],["rockPose","Rock","accords posés"],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["rock-mi-double-harm","v1906 : la double harmonique réécrite — trois doigts montent, le Mi reste (Rock)"],   // v1906\n')
s=rep(s,'>v1905 · 26/12</div>','>v1906 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
