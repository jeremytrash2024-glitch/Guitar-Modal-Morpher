#!/usr/bin/env python3
"""v1657 — « Montée jazz » : Do m(maj7) en 8-x-9-8-8-x (forme de fiche R x 7 b3 5), sur les mêmes cordes que Do m6 8-x-7-8-8-x :
seule la corde de Ré bouge (Si case 9 → La case 7). Avant : barré 8-10-9-8-8-8, la main changeait de forme et le son s'amincissait."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1656 · 13/12</div>', '>v1657 · 13/12</div>')
i = s.rfind('{', 0, s.find('id:"jz-montee-jazz"')); d = 0; j = i
while True:
    d += {'{': 1, '}': -1}.get(s[j], 0); j += 1
    if d == 0: break
g = s[i:j]
a = '{name:"CmMaj7",beats:4,voicing:"8-10-9-8-8-8"'
if g.count(a) != 2: sys.exit('ERREUR : CmMaj7 ×%d' % g.count(a))
g = g.replace(a, '{name:"CmMaj7",beats:4,voicing:"8-x-9-8-8-x"')
s = s[:i] + g + s[j:]
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
