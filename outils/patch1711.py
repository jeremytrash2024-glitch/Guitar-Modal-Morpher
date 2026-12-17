#!/usr/bin/env python3
"""v1711 — le manche cadré du portrait dessiné comme l'outil Arpèges (Jérémy : « trop de cases et pastilles trop grosses ; regarde
l'outil, il est clean à côté ») : 5 cases, cases larges (80 au lieu de 50, comme l'outil), pastilles r 17 et chiffres 14 (comme l'outil),
pleine largeur, hauteur automatique. La largeur de case _FW (50 ou 80) est partagée par tout ce qui se dessine sur le manche
(arpège, Solo/sax en direct, leçons, Note en tête, rafale)."""
import sys, re
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1710 · 17/12</div>', '>v1711 · 17/12</div>')
# la largeur de case, partagée
rep('const openW=38, fretW=50, rowH=54, padTop=26, padBottom=26;', 'const openW=38, fretW=(window._FW||50), rowH=54, padTop=26, padBottom=26;')
rep('''const openW=38;              // zone des cordes à vide, hors manche
const fretW=50;''', '''const openW=38;              // zone des cordes à vide, hors manche
const fretW=(window._FW||50);   // v1711 : 80 quand le portrait est cadré (comme l'outil Arpèges)''')
n0 = s.count('openW=38,fretW=50,'); s = s.replace('openW=38,fretW=50,', 'openW=38,fretW=(window._FW||50),')
n1 = s.count('openW=38, fretW=50,'); s = s.replace('openW=38, fretW=50,', 'openW=38, fretW=(window._FW||50),')
if n0 != 3 or n1 != 3: sys.exit('ERREUR : %d / %d constantes fretW' % (n0, n1))
rep('''function renderFretboard(){
try{ _iiviApercuMaj(); }catch(x){}''', '''var _FW=50;   // v1711 : largeur d'une case du manche (80 quand le portrait est cadré)
function renderFretboard(){
try{ let p=false; try{ p=window.matchMedia("(orientation: landscape)").matches; }catch(e){} window._FW=(!p && typeof _activeGrid!=="undefined" && _activeGrid && Array.isArray(_activeGrid.chords) && _activeGrid.chords.length) ? 80 : 50; }catch(e){ window._FW=50; }
try{ _iiviApercuMaj(); }catch(x){}''')
# le cadrage : 5 cases, largeur _FW
rep('const caseDe=cx=>Math.max(0, Math.round((cx-46)/50+0.5)), N=7,', 'const caseDe=cx=>Math.max(0, Math.round((cx-46)/(window._FW||50)+0.5)), N=5,')
rep(' const [,,W,H]=full.split(/\\s+/).map(Number), boardX=46, fretW=50;', ' const [,,W,H]=full.split(/\\s+/).map(Number), boardX=46, fretW=(window._FW||50);')
rep('svg#board.board-zoom g.note-hit circle{r:19px;}', 'svg#board.board-zoom g.note-hit circle{r:17px;}')
rep('svg#board.board-zoom g.note-hit text{font-size:15px;font-weight:800;}', 'svg#board.board-zoom g.note-hit text{font-size:14px;font-weight:700;}')
rep('svg#board.board-zoom{min-width:0 !important;width:auto !important;max-width:100%;height:270px !important;max-height:270px;margin:0 auto;}',
    'svg#board.board-zoom{min-width:0 !important;width:100% !important;max-width:380px;height:auto !important;max-height:none;margin:0 auto;}')
open(F, 'w', encoding='utf-8').write(s); print('OK v1711')
