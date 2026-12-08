#!/usr/bin/env python3
"""v1647 — Arpèges : ‹ Position › sur une ligne, flèches collées à la position ; ▶ Jouer en dessous (demande de Jérémy)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
import re
m = re.search(r'>v1646 · 08/12</div>', s)
if not m: sys.exit('ERREUR badge')
s = s.replace(m.group(0), '>v1647 · 08/12</div>', 1)
rep('''            <div class="ctrl-row" style="gap:8px;flex-wrap:wrap;margin-top:10px;">
                <button class="pill-btn" id="arpVue" type="button" style="flex:1 1 auto;">Tout le manche</button>
                <button class="pill-btn" id="arpPrec" type="button" aria-label="Position précédente" style="flex:0 0 auto;">‹</button>
                <button class="pill-btn" id="arpSuiv" type="button" aria-label="Position suivante" style="flex:0 0 auto;">›</button>
                <button class="pill-btn primary" id="arpJouer" type="button" style="flex:1 1 auto;">▶ Jouer</button>
            </div>''',
'''            <!-- v1647 : ‹ Position › sur une ligne (Jérémy : « les flèches collées à position »), ▶ Jouer en dessous -->
            <div class="ctrl-row" style="gap:6px;flex-wrap:nowrap;margin-top:10px;align-items:stretch;">
                <button class="pill-btn" id="arpPrec" type="button" aria-label="Position précédente" style="flex:0 0 52px;padding-left:0;padding-right:0;">‹</button>
                <button class="pill-btn" id="arpVue" type="button" style="flex:1 1 0;min-width:0;padding-left:6px;padding-right:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">Tout le manche</button>
                <button class="pill-btn" id="arpSuiv" type="button" aria-label="Position suivante" style="flex:0 0 52px;padding-left:0;padding-right:0;">›</button>
            </div>
            <div class="ctrl-row" style="margin-top:8px;">
                <button class="pill-btn primary" id="arpJouer" type="button" style="flex:1 1 auto;">▶ Jouer</button>
            </div>''')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
