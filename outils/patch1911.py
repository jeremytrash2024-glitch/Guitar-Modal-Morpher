# python3 outils/patch1911.py [base v1910] — v1911 : « La ultralocrien » (cin-echharm-ultralocrien, Cinéma) : mélodie et basse écrites. Jérémy : « elle est bien mais pas écrite ».
# Accords, doigtés, arpèges, tempo et volume de la rythmique inchangés. Ses choix : shakuhachi et guitare claire, contrebasse.
# L'idée : la gamme a trois demi-tons, Sib → La, Réb → Do, Solb → Fa. Le motif est un soupir qui retombe d'un demi-ton sur une note de l'accord ; sur Mib m7 il se retourne et remonte (La → Sib, Do → Réb).
import sys; sys.path.insert(0,'outils')
from recette import *
NIV='basseSortieDb:7, soloDb:8, phraseDb:5.5'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+(['vib'] if len(a)>3 else []))
    return o
T1=['2 A#4 .5|2.5 A4 1.5 v|4 C#5 .5|4.5 C5 .5|5 D#5 2.5 v',
    '1 F#5 .5|1.5 F5 2 v|4 D#5 .5|4.5 C#5 .5|5 A#4 2.5 v',
    '1 F#5 .5|1.5 F5 1.5 v|3 D#5 .5|3.5 C#5 .5|4 C5 3 v',
    '1 A4 .5|1.5 A#4 1.5 v|3.5 C5 .5|4 C#5 1|5 D#5 .5|5.5 F#5 2 v']
T2=['0 A4 .5|.5 C5 .5|1 D#5 .5|1.5 F#5 1.5 v|3.5 A5 .5|4 A#5 .5|4.5 A5 .5|5 F#5 .5|5.5 D#5 2 v',
    '1 C#5 .5|1.5 F5 .5|2 A#5 1.5 v|3.5 F#5 .5|4 F5 3 v',
    '.5 C5 .5|1 D#5 .5|1.5 F5 .5|2 A5 .5|2.5 C6 1.5 v|4 C#6 .5|4.5 C6 .5|5 A#5 .5|5.5 A5 2 v',
    '1 A5 .5|1.5 A#5 1.5 v|3 F#5 .5|3.5 F5 .5|4 D#5 1|5 C5 .5|5.5 C#5 2 v']
def B(t): return [[(lambda v:int(v) if v==int(v) else v)(float(y)) for y in x.split(',')] for x in t.split()]
# hauteurs : La2 Solb2 Fa2 Mib2, une vraie descente ; au 2e tour, l'octave grave au premier temps
BA=[('0,12,2 2.5,6,1 4,12,1.5 5.5,9,.5 6,6,1 7,8,1',          '0,0,1 1,12,.5 1.5,15,.5 2.5,12,1 3.5,9,.5 4,6,1 5,9,.5 5.5,12,.5 6,0,.5 6.5,6,.5 7,8,1'),
    ('0,12,2 2.5,7,1 4,12,1.5 5.5,16,.5 6,7,1 7,12,1',         '0,0,1 1,12,.5 1.5,16,.5 2.5,12,1 3.5,11,.5 4,7,1 5,12,.5 5.5,16,.5 6,0,.5 6.5,7,.5 7,12,1'),
    ('0,12,2 2.5,7,1 4,12,1.5 5.5,16,.5 6,7,1 7,12,.5 7.5,9,.5','0,0,1 1,12,.5 1.5,16,.5 2.5,12,1 3.5,10,.5 4,7,1 5,10,.5 5.5,12,.5 6,0,.5 6.5,7,.5 7,12,.5 7.5,9,.5'),
    ('0,0,2 2.5,-5,1 4,0,1.5 5.5,3,.5 6,7,1 7,7,1',            '0,0,1 1,7,.5 1.5,10,.5 2.5,7,1 3.5,3,.5 4,0,1 5,-5,.5 5.5,-2,.5 6,0,.5 6.5,3,.5 7,7,1')]   # Sib → La : la basse soupire aussi
SC="A:harmonicMinor:6"; ACC=[("Adim7","5-x-4-5-4-x"),("Gbmaj7","2-x-3-3-2-x"),("F7","x-x-3-5-4-5"),("Ebm7","x-6-8-6-7-x")]
ph=[list(zip('sgsg',map(P,T1))),list(zip('gsgs',map(P,T2)))]
O=grille("cin-echharm-ultralocrien",'rythmeDb:8, %s,   /* v1911 : écrite */ lecons:{harmonique:3, modal:2, voicings:1}, fondamentale:"nom", root:"A", scale:"%s", voix:"guitar", nappeAccord:true, phraseSon:"shakuhachi", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"uprightReel", basseHauteurReelle:true, basseHarmoniques:-12,'%(NIV,SC),
 "La ultralocrien — le soupir d'un demi-ton (Échelle harmonique 7/7)",64,"atmos",
 "Le geste : la basse descend La, Solb, Fa, Mib, et la main la suit. Le La dim7 est le centre, le plus sombre. Pour improviser : La ultralocrien partout (La Sib Do Réb Mib Fa Solb). Trois soupirs à placer : Sib tombe sur La, Réb sur Do, Solb sur Fa. Sur Mib m7, fais l'inverse : La remonte à Sib, Do à Réb.",
 [(n,v,SC,8,'',(B(x),B(y))) for (n,v),(x,y) in zip(ACC,BA)],ph)
i=s.index('{id:"cin-echharm-ultralocrien"'); s=s[:i]+O+s[fin_grille(s,i):]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["cin-echharm-ultralocrien","v1911 : La ultralocrien, mélodie et basse écrites — le soupir d\'un demi-ton (Cinéma)"],   // v1911\n')
s=rep(s,'\n["cin-echharm-ultralocrien","v1030"],','')
s=rep(s,'const REFAITES="cin-echharm-ultralocrien ','const REFAITES="')
s=rep(s,'>v1910 · 27/12</div>','>v1911 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
