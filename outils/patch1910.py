# python3 outils/patch1910.py [base v1909] — v1910 : « La mixolydien b2 » (rock-echhmaj-mixo-b2) réécrite. Jérémy : « maintenant que les accords ça va, tu peux me la réécrire parce que je trouve le rythme bateau. Solo et phrase aussi. Basse et batterie passables. Si tu ajoutes des accords c'est pas grave. »
# Son geste (« je m'amuse à passer du Mi grave à l'octave plus le reste ») devient le rythme : la corde grave seule, puis le reste, en 3 + 3 + 2. Choisi sur trois idées (planche et MP3) : « la A qui finit sur le Ré maj7 de la C ».
# Moteur : un riff peut être écrit par accord et par mesure, avec b = la corde grave, h = le reste de l'accord, n = une note (rang depuis la plus grave).
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:9.5, basseDb:-6.8, basseHarmoniques:-12, soloDb:-3.5, phraseDb:12.5'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const _rf=(typeof _activeGrid!=="undefined" && _activeGrid) ? ((gridChord && gridChord.riff) || _activeGrid.riff) : null;','const _rf0=(typeof _activeGrid!=="undefined" && _activeGrid) ? ((gridChord && gridChord.riff) || _activeGrid.riff) : null, _rf=(Array.isArray(_rf0) && Array.isArray(_rf0[0]) && Array.isArray(_rf0[0][0])) ? _rf0[_barDansAccord%_rf0.length] : _rf0;   /* v1910 : une liste par mesure de l\'accord */')
a='    if(typ==="m"){ const v=vel(0.52,beat); _asc.slice(0,2)'
s=rep(s,a,'''    if(typ==="b" || typ==="h" || typ==="n"){   /* v1910 — le grave, puis le reste : b = la corde grave seule, h = l'accord sans elle, n = une note (idx) */
      const v=vel(typ==="b"?0.66:typ==="h"?0.56:0.5,beat); (typ==="b" ? _asc.slice(0,1) : typ==="h" ? _asc.slice(1) : [_asc[Math.min(_asc.length-1, idx|0)]]).forEach((m,i)=>playGuitarMidi(m, Math.max(0.2,(dur||1)*beatSec), t0+i*0.011, v)); return; }
'''+a)
M={'v':'vib','g':'glissé','t':'tiré','h':'tiré½'}
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(M[c] for c in a[3])] if len(a)>3 else []))
    return o
def run(t,notes,d=.25): return '|'.join('%s %s %s'%(t+i*d,n,d) for i,n in enumerate(notes.split()))
# le motif : le geste de la main, une note grave brève puis son octave tenue ; transformé à chaque accord
T1=['0 A4 .5|.5 A5 2 v|2.5 G5 .5|3 E5 1',
    '0 A#4 .5|.5 A#5 1.5 v|2 A5 .5|2.5 G5 .5|3 F#5 1',
    '0 E5 .5 g|.5 F#5 .5|1 A5 1.5 v|2.5 F#5 .5|3 E5 .5|3.5 C#5 .5',
    '0 E4 .5|.5 E5 1.5 v|2 G5 .5|2.5 A#5 1.5 v',
    '0 A5 1|1 F#5 .5|1.5 G5 .5|2 A5 .5|2.5 C#6 1.5 v',
    '0 A#5 1.5 v|1.5 D6 .5|2 A#5 .5|2.5 A5 .5|3 A#5 1',
    '0 A4 .5|.5 A5 1|1.5 A#5 2 v|3.5 A5 .5|4 G5 .5|4.5 E5 .5|5 G5 .5|5.5 A#5 .5|6 C#6 2 v',
    '0 D6 .5|.5 C#6 .5|1 A5 2.5 v|3.5 F#5 .5|4 E5 1|5 F#5 2.5 v']
T2=['0 A4 .5|.5 A5 1 g|1.5 A#5 .25|1.75 A5 .25|2 G5 .5|2.5 E5 .5|'+run(3,'C#5 E5 G5 A5'),
    '0 A#5 1.5 hv|'+run(1.5,'A5 G5')+'|2 F#5 .5|2.5 D5 .5|'+run(3,'F#5 G5 A5 A#5'),
    '0 C#6 1.5 v|1.5 A5 .5|'+run(2,'F#5 G5 A5 F#5 E5 F#5 A5 C#6'),
    '0 E5 .5|.5 E6 1.5 v|2 D6 .5|2.5 A#5 .5|3 G5 1',
    run(0,'F#5 A5 C#6 A5 E5 A5 C#6 A5')+'|2 E6 2 v',
    '0 D6 .5|.5 A#5 .5|'+run(1,'A5 A#5 D6 A#5')+'|2 D6 .5|2.5 F#6 1.5 hv',
    '0 E6 1.5 v|1.5 C#6 .5|'+run(2,'A#5 A5 G5 A5 A#5 A5 G5 E5')+'|4 C#5 .5|4.5 E5 .5|5 G5 .5|5.5 A#5 .5|6 A5 .5|6.5 A#5 .5|7 C#6 1 v',
    '0 D6 .5 g|.5 C#6 .5|1 A5 1.5 v|2.5 F#5 .5|3 A5 .5|3.5 C#6 .5|4 D5 .5|4.5 E5 .5|5 F#5 2.5 v']
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
BA=[('0,0,1 1.5,0,1 3,7,.5 3.5,-1,.5',               '0,0,.5 .75,12,.25 1.5,0,.5 2,7,.5 2.5,10,.5 3,7,.5 3.5,-1,.5'),   # La, puis le demi-ton vers Sol
    ('0,0,1 1.5,0,1 3,7,.5 3.5,0,.5',                '0,0,.5 .75,12,.25 1.5,0,.5 2,7,.5 2.5,11,.5 3,7,.5 3.5,0,.5'),
    ('0,0,1 1.5,0,1 3,3,.5 3.5,-1,.5',               '0,0,.5 .75,12,.25 1.5,0,.5 2,7,.5 2.5,10,.5 3,3,.5 3.5,-1,.5'),
    ('0,0,1 1.5,12,1 3,10,.5 3.5,3,.5',              '0,0,.5 .5,12,.75 1.5,0,.5 2,12,.5 2.5,10,.5 3,6,.5 3.5,3,.5'),   # la basse fait le geste elle aussi
    ('0,0,1 1.5,0,1 3,3,.5 3.5,0,.5',                '0,0,.5 .75,12,.25 1.5,0,.5 2,7,.5 2.5,10,.5 3,3,.5 3.5,0,.5'),
    ('0,0,1 1.5,0,1 3,7,.5 3.5,1,.5',                '0,0,.5 .75,12,.25 1.5,0,.5 2,7,.5 2.5,11,.5 3,7,.5 3.5,1,.5'),
    ('0,0,1 1.5,0,1 3,7,.5 3.5,1,.5 4,0,2.5 7,1,.5 7.5,4,.5','0,0,.5 .75,12,.25 1.5,0,.5 2,7,.5 2.5,10,.5 3,7,.5 3.5,1,.5 4,0,1 5.5,0,.5 6,4,.5 6.5,7,.5 7,10,.5 7.5,4,.5'),
    ('0,0,1 1.5,0,1 3,-5,.5 3.5,-1,.5 4,0,2.5 7,0,.5 7.5,-4,.5','0,0,.5 .75,12,.25 1.5,0,.5 2,7,.5 2.5,4,.5 3,-5,.5 3.5,-1,.5 4,0,1.5 5.5,7,.5 6,4,.5 6.5,2,.5 7,0,.5 7.5,-4,.5')]   # le Sib retombe sur le La
R1='[[0,"b",.5],[.5,"h",1],[1.5,"b",.5],[2,"h",1],[3,"b",.5],[3.5,"h",.5]]'; R2='[[0,"b",.5],[.5,"h",1],[1.5,"b",.5],[2,"h",1],[3,"n",1,1],[3.5,"n",.5,2]]'; R3='[[0,"b",.5],[.5,"h",3.4]]'
SC="A:harmonicMajor:4"
ACC=[("A7","x-0-2-0-2-x",4,R1),("Gm(maj7)","3-5-4-3-3-3",4,R2),("F#m7","x-0-2-2-2-2",4,R1),("Em7b5","0-7-8-7-8-x",4,R2),("F#m7","x-0-2-2-2-2",4,R1),("Gm(maj7)","3-5-4-3-3-3",4,R2),("A7b9","x-0-2-3-2-3",8,R1+','+R3),("Dmaj7","x-5-7-6-7-x",8,R1+','+R3)]
ph=[list(zip('ssggssgs',map(P,T1))),list(zip('ggssggsg',map(P,T2)))]
O=grille("rock-echhmaj-mixo-b2",'lecons:{harmonique:3, modal:2, metrique:2, voicings:1}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:4, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseSon:"rudess", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1910 : réécrite, le geste de Jérémy */'%(SC,NIV),
 "Le grave, puis le reste — La mixolydien b2 (Échelle majeure harm. 4/7)",100,"rockGrave",
 "Le geste : la corde grave seule, puis le reste de l'accord, en décalé. Sur Mi m7b5, le Mi grave sonne à vide, puis l'octave en case 7. La basse descend La, Sol, Fa#, Mi, remonte, et tout se pose sur Ré maj7. Pour improviser : La mixolydien b2 partout (La Sib Do# Ré Mi Fa# Sol). Une note grave, puis son octave ; le Sib retombe sur le La.",
 [(n,v,SC,b,'riff:[%s],'%r,(B(x),B(y))) for (n,v,b,r),(x,y) in zip(ACC,BA)],ph)
i=s.index('{id:"rock-echhmaj-mixo-b2"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'rock7: {label:','''rockGrave:{label:"🎸 Rock, le grave puis le reste (3 + 3 + 2)", kit:"rock",   // v1910 : caisse claire au milieu, grosse caisse avec la corde grave, deux mesures différentes
drum:{kick:[[0,1],[1.5,.85],[3,.7]],snare:[[2,1]],hihat:[[0,.5],[.5,.34],[1,.5],[1.5,.34],[2,.5],[2.5,.34],[3,.5],[3.5,.34]]},
drumB:{kick:[[0,1],[1.5,.85],[2.75,.6]],snare:[[2,1],[3.75,.3]],hihat:[[0,.5],[.5,.34],[1,.5],[1.5,.34],[2,.5],[2.5,.34],[3,.5]],hihatO:[[3.5,.35]]},
guitar:{mode:"strum",hits:[[0,1.4],[1.5,1.4],[3,.9]]}},
rock7: {label:''')
s=rep(s,'[["power","rock rock7 rockPose punk','[["power","rock rock7 rockPose rockGrave punk'); s=rep(s,'rockPose:"guitar",','rockPose:"guitar", rockGrave:"guitar",')
s=rep(s,'["rockPose","Rock","accords posés"],','["rockPose","Rock","accords posés"],["rockGrave","Rock","3 + 3 + 2"],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["rock-echhmaj-mixo-b2","v1910 : La mixolydien b2 réécrite — le grave, puis le reste (Rock)"],   // v1910\n')
s=rep(s,'\n["rock-echhmaj-mixo-b2","v1032"],','')
s,n=re.subn(r'\n"rock-echhmaj-mixo-b2":[\d.]+,','',s); assert n==2   # anciens volumes automatiques : ils s'ajoutaient aux nouveaux
s=rep(s,'const REFAITES="rock-echhmaj-mixo-b2 ','const REFAITES="'); s=rep(s,'id==="rock-echhmaj-mixo-b2"?"v1908 : trois doigtés de Jérémy":','')
s=rep(s,'>v1909 · 26/12</div>','>v1910 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
