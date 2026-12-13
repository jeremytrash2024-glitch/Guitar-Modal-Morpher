#!/usr/bin/env python3
"""v1669 — « Deux notes changent de pays » : Jérémy ne distingue pas la guitare rythmique (nylon) sous le koto, la flûte et le shamisen.
Mesurée seule : −26,3 dB RMS, au niveau du koto et sous la flûte (−23,9). rythmeDb +5 : elle passe devant le koto, à côté de la flûte."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1668 · 13/12</div>', '>v1669 · 13/12</div>')
rep('basseDb:-21, phraseDb:4, soloDb:3.5, kotoDb:4,', 'basseDb:-21, phraseDb:4, soloDb:3.5, kotoDb:4, rythmeDb:5,   /* v1669 — Jérémy : la rythmique ne se distinguait pas */')
open(F, 'w', encoding='utf-8').write(s); print('v1669 appliquée')
