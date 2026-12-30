# python3 outils/patch1958.py [base v1957] — v1958 : La phrygien dominant, des cordes écrites sous la nylon (Jérémy : « Il faudrait un piano ou des cordes pour pas avoir la guitare trop sèche, surtout au début »).
# Cordes enregistrées (NAPP_ECH_CORDES), allumées d'office par nappe:"cordesE" ; notes écrites par accord (nappeNotes), une ou deux voix bougent à la fois, comme la main. Plus présentes avant la mélodie, en retrait ensuite.
# Moteur : nappeDb (niveau de la nappe de la grille) et nappeDebutDb (en plus, au lancement, tant que la mélodie n'est pas entrée).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
CO=['A3 E4 C#5','A#3 F4 D5','A#3 G4 D5','A#3 G4 C#5','A3 F4 D5','A#3 E4 G4 D5','A#3 F4 A4 D5','A3 E4 A4 C#5',
    'A3 F4 A4 D5','A#3 E4 G4 C#5','A#3 D4 G4 D5','A3 E4 G4 C#5','A3 F4 A4 D5','A#3 F4 A4 D5','A#3 E4 G4 D5','A3 E4 A4 C#5']
i=s.index('{id:"metal-echharm-phrygien-dom"'); k=fin_grille(s,i); g=s[i:k]
g=rep(g,'voix:"nylon", echo:true,','voix:"nylon", nappe:"cordesE", nappeDb:NDB, nappeDebutDb:NDD, echo:true,'.replace('NDB','2.5').replace('NDD','3'))
m=g.split(',soloEcrit:'); assert len(m)==17
for q,n in enumerate(CO): m[q]+=',nappeNotes:'+j(n.split())
g=',soloEcrit:'.join(m); g=rep(g,'/* v1957 : réécrite */','/* v1957 : réécrite ; v1958 : cordes écrites */')
s=s[:i]+g+s[k:]
s=rep(s,'function _nappEchMesure(id, notes, t, dur, mesure){\n  const cle=id+":"+notes.join(",");','function _nappEchMesure(id, notes, t, dur, mesure, force){   /* v1958 : force = nappeDb / nappeDebutDb de la grille */\n  const cle=id+":"+notes.join(",")+(force && force!==1 ? "*"+force.toFixed(3) : "");')
s=rep(s,'const v=_nappEchVoix(id, m, t+i*0.004, dur); if(v) voix.push(v); }); } finally{ _routeNappe=false; }\n  _nappEchTenue=','const v=_nappEchVoix(id, m, t+i*0.004, dur, force); if(v) voix.push(v); }); } finally{ _routeNappe=false; }\n  _nappEchTenue=')
s=rep(s,'if(_nappEchMesure(id, notes, t, dur, barBeats*beatSec)) return; }','if(_nappEchMesure(id, notes, t, dur, barBeats*beatSec, _nappeForce(gr))) return; }')
s=rep(s,'function _scheduleNappeBar(barStart,','let _nappeAccordIdx=-1;   // v1958 : rang de l\'accord depuis le lancement\nfunction _nappeForce(gr){ if(!gr || (typeof gr.nappeDb!=="number" && typeof gr.nappeDebutDb!=="number")) return 1; const db=(gr.nappeDb||0)+((_nappeAccordIdx>=0 && _nappeAccordIdx<(gr.melodieDes|0))?(gr.nappeDebutDb||0):0); return Math.pow(10,db/20); }\nfunction _scheduleNappeBar(barStart,')
A1='_scheduleNappeBar(barStart, chord, voicingMidi, barBeats, beatSec,'; s=rep(s,A1,'_nappeAccordIdx=chordIdx; '+A1)
s=rep(s,'const NOUVEAUTES=[\n["metal-echharm-phrygien-dom","v1957 : La phrygien dominant réécrite — le La tient, puis lâche, 6/8 puis quatre temps, nylon, clarinette et guitare (Metal)"],   // v1957\n','const NOUVEAUTES=[\n["metal-echharm-phrygien-dom","v1958 : La phrygien dominant réécrite — le La tient, puis lâche, 6/8 puis quatre temps, nylon, cordes, clarinette et guitare (Metal)"],   // v1958\n')
s=rep(s,'>v1957 · 30/12</div>','>v1958 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
