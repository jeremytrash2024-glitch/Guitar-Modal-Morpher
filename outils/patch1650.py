#!/usr/bin/env python3
"""v1650 — les notes touchées sur un manche sonnent comme le Solo de la grille (choix de Jérémy : « 1 »).
Avant : petit piano calculé (fretboardVoice="piano", son « électronique »). Maintenant : voix "solo" = la même guitare
enregistrée que le Solo (électrique claire, folk, saturée selon la grille ; sans grille, la guitare de la rythmique),
au niveau du Solo, comme « Apprendre le Solo » (_leconSon)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
if '>v1650 · 09/12</div>' not in s:
  rep('>v1649 · 09/12</div>', '>v1650 · 09/12</div>')
if 'v1650 : le son du Solo' not in s:
  rep('let fretboardVoice="piano";', 'let fretboardVoice="solo";   // v1650 : le son du Solo (avant : "piano" calculé)')
if 'function playSoloTouche' not in s:
  rep('function voiceFn(voice){',
 '// v1650 — une note touchée sur le manche, au son du Solo de la grille en cours (même réglage que _leconSon)\n'
 'function playSoloTouche(midi, when, durArg, vel){\n'
 '  initAudio(); const rel=Math.max(0,(when||audioCtx.currentTime)-audioCtx.currentTime);\n'
 '  const gr=(typeof _activeGrid!=="undefined")?_activeGrid:null; const _tonR=_gridGuitarTone, _crR=_gridCrunch;\n'
 '  try{ _gridGuitarTone=_soloTon(); if(gr && gr.soloSon) _gridCrunch=(gr.soloSon==="saturee"); _pedSource="solo"; playGuitarMidi(midi, durArg||1.6, rel, (vel||1)*0.55*_soloGain()); }\n'
 '  catch(e){} finally{ _gridGuitarTone=_tonR; _gridCrunch=_crR; _pedSource="rythme"; }\n'
 '}\n'
 'function voiceFn(voice){\nif(voice==="solo") return playSoloTouche;   // v1650')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)

# v1650b — le grand manche (renderFretboard) avait son propre son au toucher : playPluck (synthé triangle). C'était
# celui que Jérémy entendait (« j'ai toujours le même son »). Le toucher passe au son du Solo ; le mode « tenu »
# (sustain) et les ▶ Gamme / quiz gardent playPluck.
s = open(F, encoding='utf-8').read()
if 'playSoloTouche(midi);   // v1650b' not in s:
    rep('} else {\nplayPluck(midi);\nif(_estCarac){', '} else {\nplaySoloTouche(midi);   // v1650b (avant : playPluck)\nif(_estCarac){')
    rep('if(d){ playPluck(midi+d, 0.45);', 'if(d){ playSoloTouche(midi+d, audioCtx.currentTime+0.45);   /* v1650b */')
    open(F, 'w', encoding='utf-8', newline='').write(s)
    print('OK v1650b', F)
