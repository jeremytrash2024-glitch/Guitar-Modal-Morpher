#!/usr/bin/env python3
"""v1703 — en paysage, les pastilles de la rafale en cyan vif (Jérémy : en paysage, quand la rafale joue, on ne la distingue pas
des pastilles bleues de la gamme) ; l'arrivée reste jaune."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1702 · 17/12</div>', '>v1703 · 17/12</div>')
rep('''c.setAttribute("data-m",x.midi); c.setAttribute("data-arr",x.arr?"1":"0"); c.setAttribute("fill",x.arr?"#f5c518":"#2f7df6");''',
    '''c.setAttribute("data-m",x.midi); c.setAttribute("data-arr",x.arr?"1":"0"); c.setAttribute("fill",x.arr?"#f5c518":"#19e0ff"); /* v1703 : cyan, pas le bleu de la gamme */''')
rep('''t.setAttribute("fill",x.arr?"#2a1d00":"#fff"); t.textContent=x.lab; L.appendChild(t); });''',
    '''t.setAttribute("fill",x.arr?"#2a1d00":"#002a33"); t.textContent=x.lab; L.appendChild(t); });''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1703')
