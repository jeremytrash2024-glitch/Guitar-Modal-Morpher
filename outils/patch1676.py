#!/usr/bin/env python3
"""v1676 — la flèche ← reste affichée en portrait, comme avant v1592 (Jérémy : « ça fonctionnait très bien avant »).
Depuis v1592, en portrait, le ← rond était caché en haut de page et en descendant ; il n'apparaissait qu'en remontant,
et jamais sur une page trop courte pour défiler (ex. Étude modale → onglet, où « ← Accueil » est remplacé par ce ←).
On revient à la règle v1081 : il ne se cache qu'en descendant dans Paires."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1675 · 13/12</div>', '>v1676 · 14/12</div>')
rep('''const portrait = document.body.classList.contains("in-app") && innerHeight>innerWidth;   // v1592 : partout en portrait
if(!dansPaires && !portrait){ document.body.classList.remove("fab-cache"); dernier=y; return; }
if(y<40){ document.body.classList.toggle("fab-cache", portrait && !dansPaires); dernier=y; return; }   /* en haut, le bouton maison suffit */
''', '''if(!dansPaires){ document.body.classList.remove("fab-cache"); dernier=y; return; }   // v1676 : comme avant v1592, le ← reste affiché (sauf en descendant dans Paires)
''')
i = s.index('setInterval(()=>{ if(scrollY>=40) return; const B=document.body, port=')
j = s.index('}, 600);\n', i) + len('}, 600);\n')
if 'v1592 : tout en haut, en portrait' not in s[i:j]: sys.exit('ERREUR intervalle')
s = s[:i] + '/* v1676 : plus de ← caché tout en haut en portrait (v1592 retiré) */\n' + s[j:]
open(F, 'w', encoding='utf-8').write(s); print('OK v1676')
