# python3 outils/patch1902.py [base v1901] — v1902 : le Solo aussi présent en Rock et Metal qu'ailleurs (Jérémy, sur « Un seul doigt bouge » : « même en fort le solo n'est pas assez fort » ; « pour toutes les grilles concernées, si c'est juste un réglage l'appliquer »).
# Mesuré sur 81 grilles (300-3000 Hz, Solo pendant ses notes, réglage Moyen) : Fusion, Funk, Cinéma à −3…+1 dB de la rythmique ; Rock −3 à −16, Metal −3 à −6. Référence : « Le Sib chante en haut », validée, ≈ −1.
# Cibles : Rock, rythmique ramenée vers −17 (elle montait à −12), Solo ≈ −18, synthé ≈ −20,5 ; Metal, seul le Solo bouge, 1,5 dB sous la rythmique. Que des réglages : rythmeDb, soloDb, phraseDb.
import sys,re; sys.path.insert(0,'outils')
from recette import *
#      grille : (rythmeDb, soloDb, phraseDb), None = inchangé
N={'rock-cinq-boites-la':(-2,-3.5,11.5),'rock-sans-quinte-la':(-2.5,9,10.5),'rock-tierce-hesite-la':(2.5,-4,11.5),'rock-trois-boites-la':(-7,9.5,11),'rock-timmons-lumiere-la':(-1.5,9.5,10),
 'rock-re-ombre':(10,-4,9.5),'rock-re-soleil':(10,-4,9.5),'rock-timmons-mi-pedale':(-1,9.5,11),'rock-thammarat-soulevement':(-3,9.5,10.5),'rock-loureiro-tierce-qui-bouge':(-2.5,9.5,11),'rock-carlton-ii-v-devie':(4.5,3,11.5),
 'rock-un-doigt-re':(-1,-4,10),'rock-fadiese-en-haut':(None,7,11.5),'rock-timmons-triade-glisse':(3,9.5,10.5),'rock-thammarat-dernier-refrain':(None,8,9),'rock-echhong-double-harm':(None,1.5,10.5),'prog-echhong-ionien-5-2':(None,-2.5,10.5),
 'metal-heavy-phrygien':(None,-5.5,None),'metal-djent-poly':(None,9,None),'metal-djent-locrien':(None,-7.5,None),'metal-black-blast':(None,-2.5,None),'metal-croche-volee':(None,-6.5,None),'metal-malmsteen-sensible':(None,8,None),'metal-haendel-ballade':(None,11,None),
 'metal-malmsteen-bach':(None,8.5,None),'metal-megadeth-mi':(None,9.5,None),'metal-becker-sweep':(None,10,None),'metal-becker-si-reste':(None,11,None),'metal-megadeth-kiko':(None,10.5,None),'metal-grieg-roi':(None,-7,None),'metal-echelle-phrygien':(None,11.5,None),
 'metal-echelle-locrien':(None,11.5,None),'metal-echmel-dorien-b2':(None,11,None),'metal-echmel-locrien-2':(None,11,None),'metal-echharm-phrygien-dom':(None,11,None),'metal-echhmaj-phrygien-b4':(None,11,None)}
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
for id,v in N.items():
    m=re.search(r'\{\s*id:"%s"'%re.escape(id),s); a=m.start(); z=fin_grille(s,a); g=s[a:z]; h=g.index('chords:'); t=g[:h]
    for k,x in zip(('rythmeDb','soloDb','phraseDb'),v):
        if x is None: continue
        t,n=re.subn(r'\b'+k+r':-?[\d.]+',k+':%s'%x,t)
        if n!=1: raise SystemExit('%s %s x%d'%(id,k,n))
    s=s[:a]+t+g[h:]+s[z:]
s=rep(s,'>v1901 · 26/12</div>','>v1902 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(N))
