# python3 outils/patch1896.py [base v1895] — v1896 : nouvelle grille « Le Sib chante en haut » (Progressif, Ré mixolydien b6), l'idée C de Jérémy, avec quatre accords de plus.
# Mécanisme : sept croches tant que le Sib (Mi aigu, case 6) est en haut ; le doigt recule sur le La (case 5), la mesure s'ouvre à quatre temps. Les quatre accords ajoutés sont les mêmes formes, ce doigt-là en moins.
# Nouveau groove rock7 : le groove rock, amputé d'une croche. Un tour de rythmique seule ; 1er tour en noires et croches ; 2e tour en doubles, sommet Fa#6 sur le Ré.
import sys; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:14.5, basseDb:-4.5, basseHarmoniques:-12, soloDb:-8.5, phraseDb:7.5'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
M={'v':'vib','g':'glissé','t':'tiré','h':'tiré½'}
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(M[c] for c in a[3])] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
T1=['0 D5 1|1 F#5 1|2 A#5 1.5 v|3.5 A5 .5|4 G5 .5|4.5 F#5 1|5.5 D5 1.5 v','0 D5 1|1 G5 1|2 A#5 1.5 hv|3.5 A5 .5|4 G5 .5|4.5 E5 1|5.5 D5 1.5 v',
    '0 D5 1|1 F#5 1|2 D6 1.5 v|3.5 C6 .5|4 A#5 .5|4.5 F#5 1|5.5 D5 1.5 v','0 E5 1 g|1 G5 1|2 A#5 1.5 hv|3.5 C6 .5|4 A#5 .5|4.5 G5 .5|5 A5 .5|5.5 A#5 1.5 v',
    '0 A5 4 v|4 G5 1|5 E5 1|6 C5 2 v','0 D5 1|1 E5 .5|1.5 G5 .5|2 A5 3 tv|5 G5 .5|5.5 E5 .5|6 D5 2 gv',
    '0 A5 1.5|1.5 F#5 .5|2 D6 2 v|4 C6 .5|4.5 A5 .5|5 F#5 1|6 E5 2 v','0 F#5 1|1 E5 .5|1.5 D5 .5|2 C5 1|3 D5 .5|3.5 E5 .5|4 A5 3 tv']
T2=['0 F#5 1 g|1 D5 .5|1.5 F#5 .5|2 A#5 1.5 hv|'+run(3.5,'A5 G5 F#5 E5')+'|4.5 F#5 .5|5 G5 .5|5.5 F#5 1.5 v',
    '0 G5 .5|.5 A5 .5|1 A#5 .5|1.5 G5 .5|2 D6 1.5 v|'+run(3.5,'C6 A#5 A5 G5')+'|4.5 A5 .5|5 A#5 .5|5.5 G5 1.5 v',
    run(0,'D5 E5 F#5 A5')+'|1 D6 1|'+run(2,'C6 A#5 A5 F#5')+'|3 E5 .5|'+run(3.5,'F#5 A5 A#5 C6')+'|4.5 D6 2.5 tv',
    run(0,'C6 A#5 A5 G5')+'|1 E5 .5|1.5 G5 .5|2 C6 1.5 v|'+run(3.5,'A#5 A5 G5 A5')+'|4.5 G5 .5|5 E5 .5|5.5 A#5 1.5 v',
    '0 A5 2 v|'+run(2,'G5 A5 C6 A5 G5 E5 D5 E5')+'|4 G5 1 g|'+run(5,'E5 G5 A5 C6')+'|6 D6 2 tv',
    '0 E6 1.5 v|1.5 D6 .5|'+run(2,'C6 A5 G5 A5 C6 D6 C6 A5')+'|4 G5 1|5 A5 .5|5.5 C6 .5|6 D6 2 v',
    run(0,'D5 F#5 A5 D6 C6 A5 F#5 A5 D6 E6 D6 C6 A5 C6 D6 E6')+'|4 F#6 4 tv','0 A5 1.5 v|1.5 F#5 .5|2 E5 .5|2.5 D5 .5|3 C5 1|4 D5 4 v']
def c7(*n): return [[i*.5,x,.5] for i,x in enumerate(n)]   # 2e tour des sept croches : une note par croche
B=[([[0,0,1.5],[1.5,7,.5],[2,0,1],[3,7,.5],[3.5,0,1.5],[5,7,.5],[5.5,10,1],[6.5,-5,.5]],c7(0,0,7,0,10,7,8,0,0,7,0,10,7,-5)),
   ([[0,0,1.5],[1.5,7,.5],[2,0,1],[3,7,.5],[3.5,0,1.5],[5,7,.5],[5.5,3,1],[6.5,2,.5]],c7(0,0,7,0,9,7,3,0,0,7,0,9,7,2)),
   ([[0,0,1.5],[1.5,8,.5],[2,0,1],[3,8,.5],[3.5,0,1.5],[5,4,.5],[5.5,8,1],[6.5,0,.5]],c7(0,0,8,0,11,8,4,0,0,8,0,4,8,0)),
   ([[0,0,1.5],[1.5,7,.5],[2,0,1],[3,7,.5],[3.5,0,1.5],[5,4,.5],[5.5,7,1],[6.5,-2,.5]],c7(0,0,7,0,10,7,4,0,0,7,0,4,7,-2)),
   ([[0,0,2],[2,7,1],[3,9,1],[4,0,2],[6,7,1],[7,-5,1]],[[0,0,1],[1,7,.5],[1.5,9,.5],[2,12,1],[3,9,.5],[3.5,7,.5],[4,0,1],[5,4,.5],[5.5,7,.5],[6,9,.5],[6.5,7,.5],[7,-5,.5],[7.5,-5,.5]]),
   ([[0,0,2],[2,7,1],[3,10,1],[4,0,2],[6,7,1],[7,3,1]],[[0,0,1],[1,7,.5],[1.5,10,.5],[2,12,1],[3,10,.5],[3.5,7,.5],[4,0,1],[5,5,.5],[5.5,7,.5],[6,10,.5],[6.5,7,.5],[7,3,.5],[7.5,3,.5]]),
   ([[0,0,2],[2,7,1],[3,4,1],[4,0,2],[6,7,1],[7,4,1]],[[0,0,1],[1,7,.5],[1.5,4,.5],[2,7,1],[3,4,.5],[3.5,2,.5],[4,0,1],[5,4,.5],[5.5,7,.5],[6,10,.5],[6.5,7,.5],[7,4,.5],[7.5,2,.5]]),
   ([[0,0,2],[2,-2,2],[4,-5,2],[6,-8,1],[7,-2,1]],[[0,0,1],[1,0,.5],[1.5,7,.5],[2,-2,1],[3,-2,.5],[3.5,0,.5],[4,-5,1],[5,-5,.5],[5.5,-2,.5],[6,-8,.5],[6.5,-5,.5],[7,-2,.5],[7.5,-2,.5]])]
SC="D:melodicMinor:4"; Q='sig:4,groove:"rock",'
ACC=[("D7b13","x-x-4-5-3-6",7,''),("Gm6","x-x-5-7-5-6",7,''),("Bbmaj7#5","x-x-7-7-7-6",7,''),("C7","x-x-5-5-5-6",7,''),
     ("C6","x-x-5-5-5-5",8,Q),("A7sus4","x-x-5-7-5-5",8,Q),("D","x-x-7-7-7-5",8,Q),("D7","x-x-4-5-3-5",8,Q)]
ph=[list(zip('sgsgsgsg',map(P,T1))),list(zip('gsgsgsgs',map(P,T2)))]
O=grille("prog-sib-en-haut",'lecons:{immobile:2, metrique:2, melodique:3, voicings:1}, root:"D", sig:3.5, scale:"%s", fondamentale:"nom", feel:"droit", intro:1, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"saturee", phraseSon:"rudess", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1896 : idée C de Jérémy, quatre accords ajoutés */'%(SC,NIV),
 "Le Sib chante en haut — sept croches, puis il tombe sur le La",108,"rock7",
 "Le geste : quatre cordes, et le Sib, case 6 sur le Mi aigu, reste en haut pendant quatre accords, en sept croches. Puis il recule d'une case, sur le La, et la mesure s'ouvre à quatre temps : les mêmes formes, une seule note descendue. Pour improviser : Ré mixolydien b6 partout. Pose-toi sur le Sib dans les sept croches, sur le La dans les quatre temps.",
 [(n,v,SC,b,q,l) for (n,v,b,q),l in zip(ACC,B)],ph)
i=s.index('{ id:"prog", label:"🌀 Progressif"'); a=s.index('grids:[\n',i)+len('grids:[\n'); s=s[:a]+O+',\n'+s[a:]
s=rep(s,'prog7: {label:"🌀 Prog 7/8 (arpèges)"','''rock7: {label:"🌀 Rock 7/8 (une croche en moins)", kit:"rock", mesure:3.5,   // v1896 : le groove rock, sans sa dernière croche
drum:{kick:[[0,1],[2,.9]],snare:[[1,1],[3,1]],hihat:[[0,.6],[.5,.45],[1,.6],[1.5,.45],[2,.6],[2.5,.45],[3,.6]]},
guitar:{mode:"strum",hits:[[0,.9],[1,.5],[1.5,.5],[2,.9],[3,.5]]}},
prog7: {label:"🌀 Prog 7/8 (arpèges)"''')
s=rep(s,'[["power","rock punk','[["power","rock rock7 punk'); s=rep(s,'\nrock:"guitar", none:','\nrock:"guitar", rock7:"guitar", none:')   # même batterie que le rock des quatre temps
s=rep(s,'["prog7","Prog 7/8","arpèges"],','["prog7","Prog 7/8","arpèges"],["rock7","Rock 7/8","une croche en moins"],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["prog-sib-en-haut","v1896 : nouvelle : le Sib chante en haut — Ré mixolydien b6, sept croches puis quatre temps (Progressif)"],   // v1896\n')
s=rep(s,'>v1895 · 25/12</div>','>v1896 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
