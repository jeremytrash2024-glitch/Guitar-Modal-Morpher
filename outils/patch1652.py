#!/usr/bin/env python3
"""v1652 — plus de synthé « électronique » pour les notes seules : ▶ Gamme, Étude modale, quiz et le mode « note tenue »
du grand manche jouent la guitare du Solo (demande de Jérémy, 09/12). playPluck reste comme secours (_pluckSynthe).
K = facteur de niveau, mesuré (outils/niveau1652.js) pour que ▶ Gamme garde le niveau qu'il avait avec le synthé."""
import sys
F = sys.argv[1] if len(sys.argv) > 2 else 'essai/complet.html'
K = sys.argv[-1] if len(sys.argv) > 1 and sys.argv[-1].replace('.','',1).isdigit() else '1'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1651 · 09/12</div>', '>v1652 · 09/12</div>')
rep('function playPluck(midi, startTime, durArg, vel){\ninitAudio();\n',
 '// v1652 — les notes seules (▶ Gamme, Étude modale, quiz…) jouent la guitare du Solo ; K mesuré : même niveau que l\'ancien synthé\n'
 'let _pluckSynthe=false; const PLUCK_GUITARE_K=' + K + ';\n'
 'function playPluck(midi, startTime, durArg, vel){\ninitAudio();\n'
 'if(!_pluckSynthe && typeof playSoloTouche==="function"){ playSoloTouche(midi, audioCtx.currentTime+(startTime||0), durArg||1.0, (vel||1)*PLUCK_GUITARE_K); return; }   // v1652\n')
rep('function startSustainedNote(midi){\ninitAudio();\n',
 'function startSustainedNote(midi){\ninitAudio();\n'
 'if(!_pluckSynthe){ playSoloTouche(midi, audioCtx.currentTime, 6); sustainedNotes.set(midi,{guitare:true}); return; }   // v1652 : la guitare sonne et s\'éteint comme une vraie corde\n')
rep('function stopSustainedNote(midi){\nconst n=sustainedNotes.get(midi);\nif(!n) return;\n',
 'function stopSustainedNote(midi){\nconst n=sustainedNotes.get(midi);\nif(!n) return;\nif(n.guitare){ sustainedNotes.delete(midi); return; }   // v1652\n')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F, 'K =', K)
