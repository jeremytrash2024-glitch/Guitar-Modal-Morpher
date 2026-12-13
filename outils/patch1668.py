#!/usr/bin/env python3
"""v1668 — « Deux notes changent de pays » : niveaux (Jérémy : la basse prend toute la place, la flûte et les cordes trop faibles).
Mesuré seul, en RMS : basse −11,3 dB, rythmique −26,6, Phrase (shakuhachi) −27,9, koto −29,9, Solo (shamisen) −31,4.
basseDb −21, phraseDb +4, soloDb +3,5, et un nouveau réglage de grille kotoDb (+4)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1667 · 13/12</div>', '>v1668 · 13/12</div>')
rep('const g=audioCtx.createGain(); g.gain.value=KOTO_GRILLE_GAIN*(vel||0.7);',
    'const g=audioCtx.createGain(), kdb=(typeof _activeGrid!=="undefined" && _activeGrid && typeof _activeGrid.kotoDb==="number") ? _activeGrid.kotoDb : 0; g.gain.value=KOTO_GRILLE_GAIN*(vel||0.7)*Math.pow(10,kdb/20);   // v1668 : kotoDb, réglage par grille')
rep('voix:"nylon", basseSon:"fretlessReel", basseHarmoniques:-16, nappe:"sho", soloAuto:true, phraseAuto:true, phraseSon:"shakuhachi",',
    'voix:"nylon", basseSon:"fretlessReel", basseHarmoniques:-16, nappe:"sho", soloAuto:true, phraseAuto:true, phraseSon:"shakuhachi",\n       basseDb:-21, phraseDb:4, soloDb:3.5, kotoDb:4,   /* v1668 — Jérémy : la basse prenait toute la place (−11,3 dB RMS seule, contre −26,6 pour la rythmique ; −26,5 après), flûte et cordes trop faibles */')
open(F, 'w', encoding='utf-8').write(s); print('v1668 appliquée')
