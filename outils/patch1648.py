#!/usr/bin/env python3
"""v1648 — crédits visibles en bas de l'accueil (premortem point 5, choix de Jérémy : bas de l'accueil + son nom).
FluidR3 GM (Frank Wen), MP3 de midi-js-soundfonts (B. Gleitzman) : licence CC BY 3.0 = crédit visible obligatoire.
Corrige aussi deux bulles d'aide qui citaient encore slap, Rhodes et clavecin enregistrés (retirés en v1562)."""
import re, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1647 · 08/12</div>', '>v1648 · 09/12</div>')
i = s.find('<div class="home-cards" id="homeCards">'); d = 0
for m in re.finditer(r'<div\b|</div>', s[i:]):
    d += 1 if m.group(0) == '<div' else -1
    if d == 0: fin = i + m.end(); break
CRED = ('\n    <!-- v1648 — crédits (licence CC BY 3.0 des sons : crédit visible obligatoire) -->\n'
        '    <div id="homeCredits" class="home-credits">© 2026 Jérémy Montély — tous droits réservés.<br>'
        'Sons enregistrés : FluidR3 GM © Frank Wen, rendus en MP3 par Benjamin Gleitzman (midi-js-soundfonts), '
        'licence <a href="https://creativecommons.org/licenses/by/3.0/" target="_blank" rel="noopener">CC BY 3.0</a>.</div>')
s = s[:fin] + CRED + s[fin:]
rep('</style>\n</head>', '/* v1648 — crédits en bas de l\'accueil, cachés avec les cartes */\n'
    '.home-credits{width:100%;max-width:360px;margin:30px auto 10px;font-size:.74rem;line-height:1.5;color:#8a93a6;text-align:center;}\n'
    '.home-credits a{color:#9fb6e8;}\n#homeCards.hidden ~ #homeCredits{display:none;}\n</style>\n</head>')
rep('cinq basses enregistrées — médiator, doigts, fretless, contrebasse, slap (FluidR3 GM, Frank Wen, CC BY 3.0)',
    'quatre basses enregistrées — médiator, doigts, fretless, contrebasse (FluidR3 GM, Frank Wen, CC BY 3.0)')
rep('kb.title="Piano, Rhodes et clavecin : notes enregistrées (FluidR3 GM, Frank Wen, CC BY 3.0) ou anciens synthés."',
    'kb.title="Piano : notes enregistrées (FluidR3 GM, Frank Wen, CC BY 3.0) ou ancien synthé. Rhodes et clavecin : synthés."')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
