# python3 outils/patch1789.py — v1789 : basse de « Néo-soul chromatique en Fa » plus forte et rythmée (Jérémy : « ça serait nickel ») ; v1790-1791 : « Un demi-ton à la fois »
# et « Le soupir vers le mineur » sur le même modèle (nylon, accords posés et relances). Base : la v1788.
import sys; sys.path.insert(0,'outils')
from recette import *
B=basse_lente_rythmee
NIV={"neo":"-1,12.6,5,2.5,0.8","demi":"0.7,12.6,3.2,2.6,0.5","soupir":"0.5,12.6,3.5,4.3,0.8"}   # mesurés
COUPS='coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, '
def mel(n):
    ns={}
    for l in open(f'outils/patch{n}.py',encoding='utf-8').read().split('\n'):
        if l.startswith(('T1=','T2=')): exec(l,ns)
    return ns['T1'],ns['T2']
def faire(s,n,id,cle,fixe,nom,tempo,desc,acc,src,q1,q2,com,nouv):
    a,b=mel(src); g=grille(id,entete(fixe,NIV[cle].split(','),COUPS),nom,tempo,"lentPose",desc,acc,[list(zip(q1,map(L,a))),list(zip(q2,map(L,b)))])
    return poser(s,id,g,com,nouv,n)
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=re.sub(r'\["fus-neosoul-chroma","v1788[^\n]*\n','',s)
s=faire(s,1789,"fus-neosoul-chroma","neo",'lecons:{basses:2, diminue:3}, root:"F", scale:"F:0",',"Néo-soul chromatique en Fa",80,
 "Le geste : Fa maj9, Fa m9, Mi m9, Mib maj9, la même main entre les cases 5 et 9 ; la basse tient le Fa, puis descend par demi-tons. La mélodie se pose sur la note qui s'assombrit : Mi, puis Mib. Pour improviser : Fa ionien, Fa dorien, Mi dorien, Mib lydien.",
 [("Fmaj9","x-8-7-9-8-x","F:0",8,'',B(8,-1,h=9)),("Fm9","x-8-6-8-8-x","F:1",8,'',B(8,-2)),("Em9","x-7-5-7-7-x","E:1",8,'',B(8,-2)),("Ebmaj9","x-6-5-7-6-x","D#:3",8,'',B(8,1,h=9))],
 1786,"sgsg","gsgs","nylon, accords posés et relances (v1788) ; basse plus forte et rythmée","néo-soul chromatique en Fa — nylon, accords posés et relances, basse plus rythmée (Fusion)")
s=faire(s,1790,"fus-demiton-boucle","demi",'lecons:{immobile:4, voicings:2, couleurs:3}, root:"C", scale:"C:0",',"Un demi-ton à la fois — et ça revient",80,
 "Le geste : une seule forme sur les cordes La, Ré, Sol, Si ; à chaque accord, un seul doigt recule d'une case. Do maj7, Do 7, Do m7, Do m7b5, puis la basse descend et tout recommence en Si. La mélodie se pose sur la note que le doigt vient de changer. Pour improviser : ionien, mixolydien, dorien, locrien, sur Do puis sur Si.",
 [("Cmaj7","x-3-5-4-5-x","C:0",8,'',B(8,-1,h=9)),("C7","x-3-5-3-5-x","C:4",8,'',B(8,-1)),("Cm7","x-3-5-3-4-x","C:1",8,'',B(8,-1)),("Cm7b5","x-3-4-3-4-x","C:6",8,'',B(8,-2,q=6)),
  ("Bmaj7","x-2-4-3-4-x","B:0",8,'',B(8,-1,h=9)),("B7","x-2-4-2-4-x","B:4",8,'',B(8,-1)),("Bm7","x-2-4-2-3-x","B:1",8,'',B(8,-1)),("Bm7b5","x-2-3-2-3-x","B:6",8,'',B(8,2,q=6))],
 1785,"sgsgsgsg","gsgsgsgs","nylon, accords posés et relances, sur le modèle de la v1789","un demi-ton à la fois — nylon, accords posés et relances ; la mélodie suit le doigt qui recule (Fusion)")
s=faire(s,1791,"fus-asato-soupir-mineur","soupir",'lecons:{dominantes:2, harmonique:2, immobile:1}, root:"E", scale:"E:5",',"Le soupir vers le mineur — dans la langue de Mateus Asato",76,
 "Le geste : Mi m7, Do maj9, La m11, Si 13 ; puis un doigt recule d'une case sur la corde de Si : Si 7b13. La mélodie soupire avec lui, Sol# puis Sol, et ce Sol devient la tierce du Mi m7. Pour improviser : Mi éolien ; Si mixolydien sur le Si 13, Si phrygien dominant sur le Si 7b13. Tiens le Sol à travers le changement.",
 [("Em7","x-7-9-7-8-x","E:5",8,'',B(8,7)),("Cmaj9","x-3-2-4-3-x","C:3",8,'',B(8,-2,h=9)),("Am11","5-x-5-5-3-5","A:1",8,'',B(8,1)),("B13","7-x-7-8-9-x","B:4",4,'',B(4,-1)),("B7b13","7-x-7-8-8-x","B:harmonicMinor:4",4,'',B(4,4,q=0))],
 1787,"sgsgg","gsgss","nylon, accords posés et relances, sur le modèle de la v1789","le soupir vers le mineur — nylon, accords posés et relances ; le Sol# qui descend sur Sol (Fusion)")
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
