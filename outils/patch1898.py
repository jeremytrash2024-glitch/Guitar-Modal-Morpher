# python3 outils/patch1898.py [base v1897] — v1898 : « Le Sib chante en haut », d'après Jérémy : « trop chargé au lancement, on a l'impression de rattraper le train en courant », « rythmique trop insistante : passer en arpèges », « basse très bien, volumes synthé et solo à ajuster ».
# Rythmique en arpèges liés, le Sib (puis le La) tombe sur le 3 avec la caisse ; batterie aérée (une caisse par mesure), qui n'entre qu'à la bascule du 1er passage. Accords, basse et mélodie ne bougent pas.
import sys; sys.path.insert(0,'outils')
from recette import *
R,S,PH=(sys.argv[2:5] if len(sys.argv)>4 else ('5','-8.5','9.5'))
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
# moteur : arpOrdre2 = l'ordre des mesures paires de l'accord ; arpTient = tenue de chaque note en temps, jusqu'à la fin de la mesure au plus ; batterieDes = nombre d'accords, au lancement, avant que la batterie entre
s=rep(s,'const m=voicingMidi[(Array.isArray(g.arpOrdre) ? g.arpOrdre[hi2 % g.arpOrdre.length] : hi2) % voicingMidi.length];','const _ao=(Array.isArray(g.arpOrdre2) && _barDansAccord%2===1) ? g.arpOrdre2 : g.arpOrdre, m=voicingMidi[(Array.isArray(_ao) ? _ao[hi2 % _ao.length] : hi2) % voicingMidi.length];')
s=rep(s,'playGuitarMidi(m, 1.0, rel(beat), vel(g.vel||0.5,beat));','playGuitarMidi(m, g.arpTient ? Math.min(g.arpTient, _barBeats-beat)*beatSec/_tenueGuitare() : 1.0, rel(beat), vel(g.vel||0.5,beat));')
s=rep(s,'if(_gridDrumsOn){\n_scheduleDrumBar(barStart','if(_gridDrumsOn && !(gr && gr.batterieDes>chordIdx)){   // v1898\n_scheduleDrumBar(barStart')
G='''progArp7:{label:"🌀 Prog 7/8 aéré (arpèges liés)", kit:"rock", mesure:3.5,   // v1898
drum:{kick:[[0,1]],snare:[[2,.8]],hihat:[[0,.42],[1,.32],[2,.42],[3,.32]]},
guitar:{mode:"arp",garderArp:true,arpTient:3,vel:0.6,arpOrdre:[0,2,1,2,3,2,1],arpOrdre2:[0,1,2,1,3,1,2],hits:[[0],[.5],[1],[1.5],[2],[2.5],[3]]}},
progArp4:{label:"🌀 Prog 4/4 aéré (arpèges liés)", kit:"rock",   // v1898 : la même mesure, une croche retrouvée
drum:{kick:[[0,1],[2.5,.65]],snare:[[2,.8]],hihat:[[0,.42],[1,.32],[2,.42],[3,.32]]},
guitar:{mode:"arp",garderArp:true,arpTient:3,vel:0.6,arpOrdre:[0,2,1,2,3,2,1,2],arpOrdre2:[0,1,2,1,3,1,2,1],hits:[[0],[.5],[1],[1.5],[2],[2.5],[3],[3.5]]}},
'''
s=rep(s,'prog7: {label:"🌀 Prog 7/8 (arpèges)"',G+'prog7: {label:"🌀 Prog 7/8 (arpèges)"')
s=rep(s,'atmos3 prog7 prog5','atmos3 prog7 progArp7 progArp4 prog5'); s=rep(s,'rock7:"guitar", none:','rock7:"guitar", progArp7:"guitar", progArp4:"guitar", none:')
s=rep(s,'["rock7","Rock 7/8","une croche en moins"],','["rock7","Rock 7/8","une croche en moins"],["progArp7","Prog 7/8","arpèges liés"],["progArp4","Prog 4/4","arpèges liés"],')
a=s.index('{id:"prog-sib-en-haut"'); z=fin_grille(s,a); g=s[a:z]
g=rep(g,'groove:"rock7"','groove:"progArp7"'); g=rep(g,'sig:4,groove:"rock"','sig:4,groove:"progArp4"',4); g=rep(g,'intro:1,','intro:1, batterieDes:4,')
g=rep(g,'rythmeDb:14.5, basseDb:-4.5, basseHarmoniques:-12, soloDb:-8.5, phraseDb:7.5','rythmeDb:%s, basseDb:-4.5, basseHarmoniques:-12, soloDb:%s, phraseDb:%s'%(R,S,PH))
s=s[:a]+g+s[z:]
s=rep(s,'>v1897 · 26/12</div>','>v1898 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
