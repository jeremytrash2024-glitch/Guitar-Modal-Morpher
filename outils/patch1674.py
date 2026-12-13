#!/usr/bin/env python3
"""v1674 — kit Balais (bossa, manouche, valse, ballade aux balais) baissé de 3 dB (Jérémy : « c'est vrai que Bossa est fort » ; a choisi tout le kit balais)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1673 · 13/12</div>', '>v1674 · 13/12</div>')
rep('let BATT_GAIN_MAX=6;', 'let BATT_GAIN_MAX=6;\nconst BATT_KIT_DB={brush:-3};   // v1674 — réglage à l\'oreille par kit (dB) : les balais sortaient trop fort en bossa')
rep('st.gains[key]=Math.max(0.05, Math.min(BATT_GAIN_MAX, g)); }',
    'st.gains[key]=Math.max(0.05, Math.min(BATT_GAIN_MAX, g))*Math.pow(10,(BATT_KIT_DB[_battKitPour(kitName, grooveName)]||0)/20); }')
open(F, 'w', encoding='utf-8').write(s)
print('OK v1674')
