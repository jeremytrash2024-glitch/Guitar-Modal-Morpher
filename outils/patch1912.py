# python3 outils/patch1912.py [base v1911] — v1912 : « La lydien #2 » (cin-echharm-lydien-2, Cinéma) réécrite entièrement. Jérémy : « à réécrire » ; trois idées envoyées (planche et MP3) ; son choix : « B avec sax et nylon ».
# La main glisse : La à vide tenu, une triade fermée glisse d'une case au-dessus (La, Sol#). Valse à 3/4, ♩ 132, nylon. Une 2e moitié ajoutée : un seul doigt recule (La → La maj7), puis la même descente.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:11, basseDb:-5, basseHarmoniques:-12, soloDb:8.5, phraseDb:5'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
# Moteur : soloGuitare:"nylon" (nouveau) — le Solo d'une grille à rythmique nylon sortait en folk acier ; ici il joue vraiment la nylon enregistrée. Les autres grilles ne changent pas.
s=rep(s,"if(_guitEchJouer(_guitEchPour(elec), midi, t,","if(_guitEchJouer((_pedSource===\"solo\" && typeof _activeGrid!==\"undefined\" && _activeGrid && _activeGrid.soloGuitare===\"nylon\") ? \"nylon\" : _guitEchPour(elec) /* v1912 */, midi, t,")
s=rep(s,'(["saturee","claire","acier"].includes(id) && m>best','(["saturee","claire","acier","nylon"].includes(id) && m>best')
for v in ('_gb','_g0'): s=rep(s,'==="nylon")) %s.add("nylon");   // v1517'%v,'==="nylon") || gr.soloGuitare==="nylon") %s.add("nylon");   // v1517'%v)
s=rep(s,'_rhythmVoiceForFamily(f.id)==="nylon")) G.add("nylon"); else','_rhythmVoiceForFamily(f.id)==="nylon") || t.soloGuitare==="nylon") G.add("nylon"); else')
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
T1=['0 E5 1|1 C#5 .5|1.5 D#5 .5|2 E5 1|3 C#5 .5|3.5 C5 .5|4 C#5 2 v',
    '0 D#5 1|1 C5 .5|1.5 C#5 .5|2 D#5 1|3 F#5 .5|3.5 D#5 .5|4 C5 2 v',
    '0 A5 1.5 v|1.5 G#5 .5|2 F#5 1|3 E5 .5|3.5 F#5 .5|4 C#5 2 v',
    '0 C5 1|1 D#5 .5|1.5 F#5 .5|2 G#5 1|3 F#5 .5|3.5 D#5 .5|4 C5 1.5 v',
    '0 A4 1|1 C#5 .5|1.5 E5 .5|2 A5 1|3 G#5 .5|3.5 F#5 .5|4 E5 2 v',
    '0 G#5 1.5 v|1.5 F#5 .5|2 E5 1|3 D#5 .5|3.5 E5 .5|4 C#5 2 v',
    '0 F#5 .5|.5 A5 .5|1 C#6 2 v|3 A5 .5|3.5 G#5 .5|4 F#5 2 v',
    '0 D#5 .5|.5 F#5 .5|1 G#5 1|2 F#5 .5|2.5 D#5 .5|3 C5 2.5 v']
T2=['0 C#5 .5|.5 E5 .5|1 A5 1|2 G#5 .5|2.5 A5 .5|3 C6 .5|3.5 C#6 2.5 v',
    '0 C6 1|1 A5 .5|1.5 G#5 .5|2 F#5 .5|2.5 D#5 .5|3 C#5 .5|3.5 D#5 .5|4 C5 2 v',
    '0 C#5 .5|.5 F#5 .5|1 A5 1.5 v|2.5 G#5 .5|3 F#5 .5|3.5 E5 .5|4 F#5 2 v',
    '0 D#5 .5|.5 C5 .5|1 D#5 .5|1.5 F#5 .5|2 G#5 2 v|4 F#5 .5|4.5 D#5 .5|5 C5 1',
    '0 A4 .5|.5 C5 .5|1 C#5 .5|1.5 E5 .5|2 A5 .5|2.5 C6 .5|3 C#6 1|4 E6 2 v',
    '0 D#6 .5|.5 C#6 .5|1 C6 .5|1.5 A5 .5|2 G#5 1.5 v|3.5 F#5 .5|4 E5 2 v',
    '0 F#5 1|1 C#5 .5|1.5 F#5 .5|2 A5 1.5 v|3.5 G#5 .5|4 F#5 .5|4.5 E5 .5|5 C#5 1',
    '0 C5 .5|.5 D#5 .5|1 F#5 .5|1.5 G#5 .5|2 F#5 .5|2.5 D#5 .5|3 C5 .5|3.5 C#5 .5|4 C5 1.5 v']
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
# le La en pédale sur chaque premier temps, la basse chante l'accord au-dessus ; elle ne quitte le La que pour y revenir
BA=[('0,0,1.5 1.5,7,.5 2,12,1 3,0,1.5 4.5,7,.5 5,4,1',  '0,0,1 1,7,.5 1.5,12,.5 2,7,1 3,0,.5 3.5,4,.5 4,7,.5 4.5,12,.5 5,4,1'),
    ('0,0,1.5 1.5,6,.5 2,11,1 3,0,1.5 4.5,6,.5 5,3,1',  '0,0,1 1,6,.5 1.5,11,.5 2,6,1 3,0,.5 3.5,3,.5 4,6,.5 4.5,11,.5 5,3,1'),
    ('0,0,1.5 1.5,4,.5 2,9,1 3,0,1.5 4.5,9,.5 5,4,1',   '0,0,1 1,4,.5 1.5,9,.5 2,4,1 3,0,.5 3.5,4,.5 4,9,.5 4.5,12,.5 5,4,1'),
    ('0,0,1.5 1.5,6,.5 2,11,1 3,0,1.5 4.5,3,.5 5,-1,1', '0,0,1 1,6,.5 1.5,11,.5 2,6,1 3,0,.5 3.5,11,.5 4,6,.5 4.5,3,.5 5,-1,1'),
    ('0,0,1.5 1.5,4,.5 2,7,1 3,12,1.5 4.5,7,.5 5,4,1',  '0,0,1 1,12,.5 1.5,7,.5 2,4,1 3,0,.5 3.5,7,.5 4,12,.5 4.5,7,.5 5,4,1'),
    ('0,0,1.5 1.5,7,.5 2,11,1 3,0,1.5 4.5,4,.5 5,7,1',  '0,0,1 1,7,.5 1.5,11,.5 2,7,1 3,0,.5 3.5,4,.5 4,7,.5 4.5,11,.5 5,7,1'),
    ('0,0,1.5 1.5,9,.5 2,4,1 3,0,1.5 4.5,4,.5 5,9,1',   '0,0,1 1,9,.5 1.5,12,.5 2,9,1 3,0,.5 3.5,4,.5 4,9,.5 4.5,4,.5 5,9,1'),
    ('0,0,1.5 1.5,11,.5 2,6,1 3,0,1.5 4.5,3,.5 5,-1,1', '0,0,1 1,11,.5 1.5,6,.5 2,3,1 3,0,.5 3.5,3,.5 4,6,.5 4.5,11,.5 5,-1,1')]
V1='[[0,"b",2.9],[1,"h",.5],[1.5,"h",.9],[2.5,"h",.45]]'; V2='[[0,"b",2.9],[.5,"n",2.4,1],[1,"n",1.9,2],[1.5,"n",1.4,3],[2,"h",.9]]'; V3='[[0,"b",2.9],[1,"h",1.9]]'
SC="A:harmonicMinor:5"
ACC=[("A","x-0-7-6-5-x"),("G#/A","x-0-6-5-4-x"),("F#m/A","x-0-4-2-2-x"),("G#/A","x-0-6-5-4-x"),("A","x-0-7-6-5-x"),("Amaj7","x-0-6-6-5-x"),("F#m/A","x-0-4-2-2-x"),("G#/A","x-0-6-5-4-x")]
ph=[list(zip('ssggssgg',map(P,T1))),list(zip('ggssggss',map(P,T2)))]
O=grille("cin-echharm-lydien-2",'lecons:{harmonique:3, immobile:2, modal:2, voicings:1}, root:"A", scale:"%s", fondamentale:"nom", sig:3, feel:"droit", intro:1, batterieDes:4, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"nylon", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1912 : réécrite */'%(SC,NIV),
 "La lydien #2 — la main glisse (Échelle harmonique 1/7)",132,"valseNylon",
 "Le geste : le La à vide tient tout, et la même triade glisse d'une case au-dessus, La puis Sol#. À la 5e case, un seul doigt recule et La devient La maj7. Pour improviser : La lydien #2 partout (La Do Do# Ré# Mi Fa# Sol#). Sur La, vise le Do# ; sur Sol#, le Do (écrit Si# sur le manche). Passe de l'un à l'autre : c'est toute la couleur.",
 [(n,v,SC,6,'riff:[%s,%s],'%((V1,V3) if i==7 else (V1,V2)),(B(x),B(y))) for i,((n,v),(x,y)) in enumerate(zip(ACC,BA))],ph)
i=s.index('{id:"cin-echharm-lydien-2"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'atmos3: {label:','''valseNylon:{label:"💃 Valse nylon (le grave tient, l'accord répond)", kit:"jazz", mesure:3,   // v1912 : balayée, deux mesures différentes
drum:{kick:[[0,.7]],snare:[[2,.22]],hihat:[[0,.3],[1,.3],[1.5,.22],[2,.32]]},
drumB:{kick:[[0,.7],[1.5,.5]],snare:[[2.5,.25]],hihat:[[0,.3],[.5,.2],[1.5,.3],[2,.22]]},
guitar:{mode:"strum",hits:[[0,1],[1,.5],[1.5,.9],[2.5,.45]]}},
atmos3: {label:''')
s=rep(s,'cinemaOst atmos atmosPose atmos3 prog7','cinemaOst atmos atmosPose atmos3 valseNylon prog7'); s=rep(s,'atmosPose:"guitar",','atmosPose:"guitar", valseNylon:"guitar",')
s=rep(s,'["atmos3","Atmosphérique 3/4",""],','["atmos3","Atmosphérique 3/4",""],["valseNylon","Valse nylon","3/4"],')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cin-echharm-lydien-2","v1912 : La lydien #2 réécrite — la main glisse, valse nylon et sax (Cinéma)"],   // v1912\n')
s=rep(s,'\n["cin-echharm-lydien-2","v1030"],','')
s,n=re.subn(r'\n"cin-echharm-lydien-2":[\d.]+,','',s); assert n==1
s=rep(s,'const REFAITES="cin-echharm-lydien-2 ','const REFAITES="')
s=rep(s,'>v1911 · 27/12</div>','>v1912 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
