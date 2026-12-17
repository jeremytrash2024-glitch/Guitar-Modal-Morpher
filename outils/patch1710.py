#!/usr/bin/env python3
"""v1710 — manche cadré du portrait : la taille des pastilles de l'outil Arpèges (Jérémy : « pourquoi cette différence de taille avec
l'autre ? » — ses pastilles sont plus grosses pour le même écart entre cordes) et numéros de case / nom de l'arpège toujours sous la
dernière corde (chez Jérémy ils tombaient sur la corde de Mi grave)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1709 · 17/12</div>', '>v1710 · 17/12</div>')
rep(''' const H0=nomT ? H-44 : H, NS="http://www.w3.org/2000/svg";''',
    ''' const NS="http://www.w3.org/2000/svg";
 // v1710 : on se règle sur la dernière corde dessinée (et non sur la hauteur du dessin)
 let yb=0; svg.querySelectorAll("line").forEach(l=>{ const y1=+l.getAttribute("y1"), y2=+l.getAttribute("y2"), lg=Math.abs((+l.getAttribute("x2"))-(+l.getAttribute("x1"))); if(y1===y2 && lg>150 && y1>yb) yb=y1; });
 if(!yb) yb=(nomT ? H-44 : H)-26;
 const H0=yb+14;''')
rep('''t.setAttribute("y", H0+12);''', '''t.setAttribute("y", H0+16);''')
rep('''nomT.setAttribute("y", H0+44);''', '''nomT.setAttribute("y", H0+44);   /* v1710 : sous les numéros */''')
rep('''svg.setAttribute("viewBox", `${x0} 0 ${x1-x0} ${H+(nomT?24:22)}`); svg.classList.add("board-zoom");''',
    '''svg.setAttribute("viewBox", `${x0} 0 ${x1-x0} ${H0+(nomT?54:26)}`); svg.classList.add("board-zoom");''')
rep('svg#board.board-zoom{min-width:0 !important;', '''svg#board.board-zoom g.note-hit circle{r:19px;}   /* v1710 : la taille des pastilles de l'outil Arpèges */
svg#board.board-zoom g.note-hit text{font-size:15px;font-weight:800;}
svg#board.board-zoom{min-width:0 !important;''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1710')
