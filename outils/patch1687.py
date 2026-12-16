#!/usr/bin/env python3
"""v1687 — Note en tête en paysage (vue Accords, Par 6) : la forme jouée était minuscule (capture de Jérémy). Le diagramme de la carte
prend toute la hauteur du cadre (règles « .chord-diagram-wrap svg » de la vue paysage) ; celui de la forme, rangé dans un bloc
avec « b3 en tête » au-dessus, n'avait que sa taille naturelle. Correctif : en vue paysage, le bloc de la forme remplit le cadre
et « … en tête » passe en surimpression en haut ; le diagramme prend la même taille que les autres. Couché en Par 6 / Par 8
comme les autres cartes (choix v1261), debout en Par 4 et en portrait."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1686 · 16/12</div>', '>v1687 · 16/12</div>')
rep('.chord-diagram-wrap.nt-actif > svg{display:none !important;}   /* v1683 : la forme jouée remplace le diagramme de la carte */',
    '''.chord-diagram-wrap.nt-actif > svg{display:none !important;}   /* v1683 : la forme jouée remplace le diagramme de la carte */
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card .chord-diagram-wrap > .nt-forme{width:100%;height:100%;min-height:0;position:relative;justify-content:center;}   /* v1687 : même taille que les autres diagrammes */
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card .chord-diagram-wrap > .nt-forme > div{position:absolute;top:2px;left:0;right:0;text-align:center;z-index:1;pointer-events:none;}''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1687')
