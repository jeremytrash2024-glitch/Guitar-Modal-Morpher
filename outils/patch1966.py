# python3 outils/patch1966.py [base v1965] — v1966 : nouvelle grille Fusion « La basse mène la danse », Mi phrygien (Jérémy, sur les maquettes : « Cette fois les deux sont carrément superbes »).
# 24 mesures, ♩ 104 : la basse pose son motif seule, la batterie et la nylon (coups nets) la rejoignent, sax et guitare claire se répondent, elle a le dernier mot ; refrain clair ; la basse chante seule ; tout le monde joue son motif ; refrain à deux voix. 1er tour = la maquette ; 2e : la guitare demande, le sax répond, un autre chant de basse ; 3e : ils se partagent chaque mesure, encore un autre.
import sys; sys.path.insert(0,'outils')
from patch1965 import *
K="E:2"
V={"Em7":"x-7-9-7-8-x","Fmaj7#11":"x-8-9-9-10-x","Fmaj7":"x-8-10-9-10-x","G6":"3-x-2-4-3-x","Am7":"5-x-5-5-5-x","Dm9":"x-5-3-5-5-x","Cmaj7":"x-3-5-4-5-x"}
H1="0,0,.4 .75,0,.2 1.5,10,.2 1.75,12,.4 2.5,7,.2 2.75,10,.2 3,7,.4 3.75,5,.2"; H2="0,2,.4 .75,2,.2 1.5,4,.2 1.75,2,.4 2.5,0,.8 3.5,0,.2 3.75,0,.2"
h1=(H1,)*3; h2=(H2,)*3
# le motif des couplets change de fin au 2e et au 3e tour
v1=(H1,"0,0,.4 .75,0,.2 1.5,10,.2 1.75,12,.4 2.5,7,.2 2.75,10,.2 3,12,.4 3.5,10,.2 3.75,7,.2","0,0,.4 .75,0,.2 1.5,10,.2 1.75,12,.4 2.5,15,.2 2.75,12,.2 3,10,.4 3.75,7,.2"); v2=(H2,"0,2,.4 .75,2,.2 1.5,4,.2 1.75,7,.4 2.5,4,.4 3,2,.4 3.5,0,.2 3.75,0,.2","0,2,.4 .75,2,.2 1.5,4,.2 1.75,2,.4 2.5,0,.4 3,7,.4 3.5,4,.2 3.75,0,.2")
def g3(q,h,x,o=12): return (f"0,0,.7 .75,0,.2 1.75,{q},.4 2.5,{h},.4 3,{o},.4 3.5,{x},.4",f"0,0,.4 .5,{o},.2 .75,0,.2 1.75,{h},.4 2.5,{q},.4 3,0,.4 3.5,{x},.4",f"0,0,.7 .75,0,.2 1.5,{q},.2 1.75,{o},.4 2.5,{h},.2 2.75,{q},.2 3,0,.4 3.5,{x},.4")
bA=g3(7,10,3); bD=g3(-5,-2,-5,0); bG=g3(7,9,4); bC=g3(-5,-1,-8,0); bF=g3(7,4,0,7)
up=lambda t:re.sub(r'([A-G]#?)(\d)',lambda m:m[1]+str(int(m[2])+1),t)
T1="0 E4 .4|.75 E4 .2|1.5 D5 .2|1.75 E5 .6|2.5 B4 .2|2.75 D5 .2|3 B4 .6|3.75 A4 .2"; T2="0 G4 .6|.75 G4 .2|1.5 A4 .2|1.75 G4 .6|2.5 F4 .9 v|3.5 F4 .2|3.75 F4 .2"
R0=(('',''),)*3
def k(n,b,nap,*T,gr=''): return (n,4,gr,nap,None,[B(x) for x in b],T or R0)
a_="0 E5 1.5 v|1.5 D5 .5|2 C5 .5|2.5 E5 1.4 v"; a2="0 C6 1.5 v|1.5 B5 .5|2 A5 .5|2.5 C6 1.4 v"; d_="0 F5 1.5 v|1.5 E5 .5|2 D5 .5|2.5 A5 1.4 v"; d2="0 A5 1.5 v|1.5 G5 .5|2 F5 .5|2.5 C6 1.4 v"; g_="0 G5 2.3 v|2.5 D5 .5|3 E5 .5|3.5 G5 .5"; g2="0 B5 2.3 v|2.5 G5 .5|3 B5 .5|3.5 D6 .5"; f_="0 A5 1.4 v|1.5 G5 .5|2 A5 1.8 v"; f2="0 C6 1.4 v|1.5 B5 .5|2 C6 1.8 v"
SE='fusBasseSeule'; BA='fusBasseChante'; ST='fusStop'
L=[k("Em7",h1,-60,gr=SE),k("Fmaj7#11",h2,-60,gr=SE),k("Em7",h1,-6),k("Fmaj7#11",h2,-6),
 k("Em7",v1,-3,("1 B4 .25|1.25 D5 .25|1.5 E5 .5|2 G5 .5|2.5 F5 1.2 v",""),("","1 E5 .25|1.25 G5 .25|1.5 A5 .5|2 B5 .5|2.5 C6 1.2 v"),("0 E5 .5|.5 G5 .25|.75 A5 .25|1 B5 .75 v","2 B5 .5|2.5 A5 .25|2.75 G5 .25|3 F5 .8 v")),
 k("Fmaj7#11",v2,-3,("",".5 F5 .25|.75 G5 .25|1 A5 .5|1.5 G5 .5|2 E5 1.8 v"),(".5 C6 .25|.75 B5 .25|1 A5 .5|1.5 F5 .5|2 G5 1.8 v",""),("0 F5 .5|.5 A5 .25|.75 B5 .25|1 C6 .75 v","2 C6 .5|2.5 B5 .25|2.75 A5 .25|3 E5 .8 v")),
 k("Em7",v1,-3,("1 B4 .25|1.25 D5 .25|1.5 E5 .5|2 A5 .5|2.5 F5 .9 v|3.5 G5 .4",""),("","1 E5 .25|1.25 G5 .25|1.5 A5 .5|2 D6 .5|2.5 C6 1.3 v"),("0 E5 .25|.25 G5 .25|.5 D6 .4|2 F5 1.8 v","1 D6 .25|1.25 B5 .25|1.5 G5 .4|2 A5 1.8 v")),
 k("Fmaj7#11",("0,0,1.2 1.75,16,.2 2,14,.2 2.25,12,.2 2.5,11,.4 3,7,.4 3.5,4,.4","0,0,1.2 1.75,7,.2 2,11,.2 2.25,12,.2 2.5,14,.4 3,12,.2 3.25,11,.2 3.5,7,.4","0,0,1.2 1.75,12,.2 2,16,.4 2.5,14,.2 2.75,12,.2 3,11,.2 3.25,9,.2 3.5,4,.4"),-3,("",".25 G5 .25|.5 A5 .25|.75 C6 .25|1 B5 .6 v"),("0 C6 .5|.5 B5 .25|.75 A5 .25|1 E5 .6 v",""),("0 A5 .5|.5 G5 1 v","0 C6 .5|.5 B5 1 v")),
 k("Am7",bA,0,(a_,""),("",a2),("0 E5 3.6 v","1 A5 .5|1.5 B5 .5|2 C6 1.8 v")),
 k("Dm9",bD,0,(d_,""),("","0 F5 .5|.5 A5 .5|1 D6 2.8 v"),("0 F5 3.6 v","1 A5 .5|1.5 C6 .5|2 D6 1.8 v")),
 k("G6",bG,0,(g_,""),("","0 B5 2.3 v|2.5 A5 .5|3 G5 .5|3.5 D5 .5"),("0 D5 .5|.5 G5 3 v","1 B5 .5|1.5 D6 .5|2 B5 1.8 v")),
 k("Cmaj7",bC,0,("0 E5 2.3 v","2.5 G5 .25|2.75 B5 .25|3 C6 .25|3.25 B5 .25|3.5 G5 .4"),("2.5 E5 .25|2.75 G5 .25|3 B5 .25|3.25 C6 .25|3.5 B5 .4","0 E5 2.3 v"),("0 E5 1.5 v|1.5 D5 .5|2 C5 1.8 v","2 E5 .5|2.5 G5 .5|3 B5 .9 v")),
 k("Fmaj7",bF,0,("","0 A5 1.4 v|1.5 B5 .5|2 C6 .5|2.5 B5 1.4 v"),("0 A5 2.3 v|2.5 G5 .5|3 F5 .9 v",""),("0 A5 1.5 v|1.5 G5 .5|2 F5 1.8 v","0 C6 3.6 v")),
 k("Em7",("0,0,.7 .75,0,.2 1.75,7,.4 2.5,10,.4 3,12,.9",)*3,0,("0 B4 .5|.5 D5 .5|1 E5 2.4 v",""),("","0 G5 .5|.5 F5 .5|1 E5 2.4 v"),("0 E5 3 v","0 B5 .5|.5 D6 .5|1 B5 2.4 v")),
 k("Em7",("0,12,.9 1,15,.4 1.5,17,.4 2,19,1.4 3.5,17,.4","0,0,.4 .5,3,.4 1,5,.4 1.5,7,.9 2.5,10,.4 3,12,.9","0,19,1.4 1.5,17,.4 2,15,.4 2.5,12,1.4"),-60,gr=BA),
 k("Fmaj7#11",("0,16,.4 .5,14,.4 1,12,.9 2,11,.4 2.5,7,.4 3,4,.4 3.5,0,.4","0,19,.9 1,18,.4 1.5,16,.4 2,14,.4 2.5,11,.9 3.5,7,.4","0,11,.4 .5,12,.4 1,14,.9 2,16,.4 2.5,14,.4 3,11,.4 3.5,7,.4"),-60,gr=BA),
 k("Em7",h1,0,(T1,up(T1)),(up(T1),T1),(T1,up(T1))),k("Fmaj7#11",h2,0,(T2,up(T2)),(up(T2),T2),(T2,up(T2))),
 k("Am7",bA,2,(a_,a2),(a2,a_),("0 C6 1.5 v|1.5 D6 .5|2 C6 1.8 v","0 A5 1.5 v|1.5 B5 .5|2 E6 1.8 v")),
 k("Dm9",bD,2,(d_,d2),(d2,d_),("0 D6 1.5 v|1.5 C6 .5|2 A5 1.8 v","0 F6 1.5 v|1.5 E6 .5|2 D6 1.8 v")),
 k("G6",bG,2,(g_,g2),(g2,g_),("0 B5 2.3 v|2.5 C6 .5|3 D6 .9 v","0 D6 2.3 v|2.5 E6 .5|3 F6 .9 v")),
 k("Cmaj7",bC,2,("0 E5 3.6 v","0 G5 .25|.25 B5 .25|.5 C6 .25|.75 E6 2.6 v"),("0 G5 .25|.25 B5 .25|.5 D6 .25|.75 C6 2.6 v","0 E5 3.6 v"),("0 C6 3.6 v","0 E6 .25|.25 D6 .25|.5 C6 .25|.75 G5 2.6 v")),
 k("Fmaj7",bF,2,(f_,f2),(f2,f_),("0 C6 1.4 v|1.5 B5 .5|2 A5 1.8 v","0 A5 1.4 v|1.5 G5 .5|2 F5 1.8 v")),
 k("Em7",("0,0,.7 .75,0,.2 1.5,10,.2 1.75,12,2",)*3,2,("0 B4 .4|.5 D5 .4|1 E5 .4|1.75 E5 2 v","0 G5 .4|.5 B5 .4|1 D6 .4|1.75 B5 2 v"),("0 G5 .4|.5 B5 .4|1 D6 .4|1.75 B5 2 v","0 B4 .4|.5 D5 .4|1 E5 .4|1.75 E5 2 v"),("0 B4 .4|.5 D5 .4|1 E5 .4|1.75 B5 2 v","0 G5 .4|.5 B5 .4|1 D6 .4|1.75 E6 2 v"),gr=ST)]
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="fus-basse-mene"; ph,ch,t0=ecrire(L,K,V); assert t0==96 and '"%s"'%ID not in s
OG='''{id:"%s", coupsNets:{sec:0.09, rel:0.035, tient:2.25, temps:0.42}, lecons:{basses:3, modal:2}, root:"E", scale:"%s", fondamentale:"nom", feel:"droit", voix:"nylon", nappeAccord:true, nappe:"rhodes", phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, rythmeDb:11, basseDb:-0.5, basseHarmoniques:-8, soloDb:4, phraseDb:3, nappeDb:-1, jeuVivant:true,   /* v1966 */
name:"La basse mène la danse — Mi phrygien", tempo:104, groove:"funkFusion",
desc:"Le geste : des coups secs sur Mi m7 (case 7), puis l'index monte d'une case : Fa maj7#11. Le thème, c'est la basse : deux mesures, apprends-les. Au refrain, La m7, Ré m9, Sol 6, Do maj7. Pour improviser : Mi phrygien partout (Mi Fa Sol La Si Do Ré). Laisse la basse parler et réponds dans ses silences.",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,K,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
i=s.index('{id:"fus-bright-lydian"'); s=s[:i]+OG+',\n'+s[i:]
s=rep(s,'\nprogVole:{label:','''
fusBasseSeule:{label:"Fusion, la basse seule", hidden:true, kit:"rock", drum:{kick:[],snare:[],hihat:[[1,.3],[3,.3]]}, guitar:{mode:"strum",hits:[]}},   // v1966
fusBasseChante:{label:"Fusion, la basse chante", hidden:true, kit:"rock", drum:{kick:[[0,.9],[1.75,.6],[2.5,.7]],snare:[[1,.6],[3,.7]],hihat:[[0,.45],[.5,.3],[1,.45],[1.5,.3],[2,.45],[2.5,.3],[3,.45],[3.5,.3]]}, guitar:{mode:"strum",hits:[]}},
fusStop:{label:"Fusion, un coup", hidden:true, kit:"rock", drum:{kick:[[0,1]],snare:[[0,.7]],hihat:[]}, guitar:{mode:"strum",hits:[[0.02,.4]]}},
progVole:{label:''')
s=rep(s,'["std","funk funkJB funkFusion ','["std","funk funkJB funkFusion fusBasseSeule fusBasseChante fusStop '); s=rep(s,'funkFusion:"guitar", funkrock:','funkFusion:"guitar", fusBasseSeule:"guitar", fusBasseChante:"guitar", fusStop:"guitar", funkrock:')
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1966 : nouvelle grille, La basse mène la danse — Mi phrygien, la basse a le thème, sax et guitare lui répondent (Fusion)"],   // v1966\n'%ID)
s=rep(s,'>v1965 · 30/12</div>','>v1966 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
