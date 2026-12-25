# python3 outils/patch1893.py [base v1892] — v1893 : « La ukrainien » et « La dorien », une mélodie à elles (oui de Jérémy), dans le son des quatre jumelles en La. Accords, doigtés, tempo inchangés.
# 1er tour : la note tenue suit le doigt de la corde de Sol, Do Ré# Mi Do (en dorien Do Ré Mi Do) ; 2e tour : le La qui ne bouge pas. Le saut Do → Ré# s'entend à la mélodie et à la basse.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:2.4, basseSortieDb:3.5, soloDb:3.5, phraseDb:0.8'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
T1=['0 E5 1.5|1.5 D#5 .5|2 E5 .5|2.5 B4 .5|3 C5 3.5 v','1 B4 .5|1.5 C5 .5|2 D#5 1|3 F#5 1|4 D#5 3 v','.5 D#5 .5|1 E5 1|2 G5 1|3 F#5 .5|3.5 E5 3 v','1 F#5 1|2 A5 1|3 F#5 .5|3.5 D#5 .5|4 C5 3 v']
T2=['0 C5 1|1 E5 1.5|2.5 D#5 .5|3 C5 .5|3.5 B4 .5|4 A4 3 v','1 D#5 1|2 F#5 .5|2.5 G5 .5|3 F#5 .5|3.5 A5 3 v','.5 G5 .5|1 A5 1|2 C6 1.5|3.5 B5 .5|4 A5 3 v','1 C5 .5|1.5 D#5 .5|2 F#5 1.5|3.5 D#5 .5|4 C5 .5|4.5 A4 3 v']
B=[([[0,0,1.5],[1.5,7,.5],[2.5,12,1],[3.5,7,.5],[4,0,1.5],[5.5,3,.5],[6,7,1],[7,0,.5],[7.5,3,.5]],
    [[0,0,1],[1,7,.5],[1.5,12,.5],[2.5,10,.5],[3,7,.5],[3.5,3,.5],[4,0,1],[5,3,.5],[5.5,7,.5],[6,12,.5],[6.5,7,.5],[7,0,.5],[7.5,3,.5]]),
   ([[0,0,1.5],[1.5,7,.5],[2.5,4,1],[3.5,7,.5],[4,0,1.5],[5.5,-2,.5],[6,7,1],[7,0,1]],
    [[0,0,1],[1.5,4,.5],[2,7,.5],[2.5,10,1],[3.5,7,.5],[4,4,1],[5,0,.5],[5.5,-2,.5],[6,0,.5],[6.5,4,.5],[7,0,1]]),
   ([[0,0,1.5],[1.5,7,.5],[2.5,9,1],[3.5,7,.5],[4,0,1],[5,4,.5],[5.5,7,.5],[6,4,1],[7,0,1]],
    [[0,0,1],[1,7,.5],[1.5,9,.5],[2.5,12,1],[3.5,9,.5],[4,7,1],[5.5,4,.5],[6,0,1],[7,0,.5],[7.5,4,.5]]),
   ([[0,0,1.5],[1.5,3,.5],[2.5,9,1],[3.5,3,.5],[4,0,1.5],[5.5,-3,.5],[6,0,1],[7,0,.5],[7.5,1,.5]],
    [[0,0,1],[1.5,3,.5],[2,9,.5],[2.5,3,1],[3.5,0,.5],[4,-3,1],[5,0,.5],[5.5,3,.5],[6,9,.5],[6.5,3,.5],[7,0,.5],[7.5,1,.5]])]
def chg(L,m): return [[n[0],m.get(n[1],n[1])]+n[2:] for n in L]
Bd=[B[0],tuple(chg(l,{4:3}) for l in B[1]),B[2],tuple(chg(l,{3:4,9:10,-3:-2,1:2}) for l in B[3])]
def ent(lecons,sc): return 'coupsNets:{sec:0.15, balai:0.016, frappes:[[[0,2.35],[2.75,0],[3.5,0,"u"]],[[0,1.5],[1.75,0.85],[3,0],[3.5,0,"u"]]]}, basseHarmoniques:-12, lecons:{%s}, basseSon:"fingerReel", basseHauteurReelle:true, feel:"droit", fondamentale:"nom", root:"A", scale:"%s", voix:"nylon", nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", %s,'%(lecons,sc,NIV)
def poser_(id,lecons,sc,nom,desc,acc,bas,ph,com,nouv):
    global s; a=s.index('{id:"%s"'%id); z=fin_grille(s,a)
    g=grille(id,ent(lecons,sc),nom,72,'atmosPose',desc,[(n,v,sc,8,p,b) for (n,v,p),b in zip(acc,bas)],ph).replace('\nname:','   /* v1893 : %s */\nname:'%com,1)
    s=s[:a]+g+s[z:]; s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1893 : %s"],   // v1893\n'%(id,nouv))
P=[list(zip('sgsg',map(L,T1))),list(zip('gsgs',map(L,T2)))]
Pd=[[(q,[[n[0],n[1].replace('D#','D')]+n[2:] for n in N]) for q,N in t] for t in P]
poser_("cin-la-dorien",'modal:3, immobile:2, basses:2, cadences:1',"A:1","La dorien — la jumelle de l'ukrainien, le Ré# redevient Ré",
 "Le geste : quatre formes entre les cases 5 et 9, et le La, case 7 sur la corde de Ré, ne bouge jamais. La basse monte La, Si, Do, Ré, sans saut. La mélodie est celle de La ukrainien avec Ré : le parfum de l'Est s'en va, il reste le dorien. Pour improviser : La dorien partout. Sur Ré 7, joue Do et Fa# : c'est l'accord qui signe le mode.",
 [("Am7","5-7-7-5-8-x",""),("Bm7","7-x-7-7-7-x",""),("C6","8-x-7-9-8-x",""),("D7","x-5-7-5-7-x","")],Bd,Pd,"la jumelle de cin-la-ukrainien, Ré# → Ré","La dorien — la même mélodie que La ukrainien, le Ré# redevient Ré (Cinéma)")
poser_("cin-la-ukrainien",'exotiques:2, harmonique:2, immobile:2, basses:2',"A:harmonicMinor:3","La ukrainien (dorien #4) — la basse monte et saute la seconde augmentée",
 "Le geste : quatre formes entre les cases 5 et 9, et le La, case 7 sur la corde de Ré, ne bouge jamais. La basse monte La, Si, Do, puis saute à Ré#. Au premier tour, la mélodie suit le doigt de la corde de Sol : Do, Ré#, Mi, Do ; au deuxième, elle revient toujours au La. Pour improviser : La ukrainien partout. Joue Do puis Ré# : tout le caractère de la gamme est dans ce saut.",
 [("Am7","5-7-7-5-8-x",'pays:"🇺🇦 Ukraine",'),("B7","7-x-7-8-7-x",""),("C6","8-x-7-9-8-x",""),("D#dim7","x-6-7-5-7-x","")],B,P,"Phrase, Solo et basse écrits","La ukrainien — sax et guitare claire ; la mélodie suit le doigt, Do, Ré#, Mi, Do (Cinéma)")
s=rep(s,'>v1892 · 25/12</div>','>v1893 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
