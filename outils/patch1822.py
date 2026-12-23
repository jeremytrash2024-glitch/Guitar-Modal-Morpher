# python3 outils/patch1822.py [base v1821] — 🎤 À toi : les autres notes du mode restent bien lisibles (Jérémy : « presque effacées »)
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
for a,b in (('svg#board.at-pale g.note-hit{opacity:.32;}','svg#board.at-pale g.note-hit{opacity:.92;}'),('>v1821 · 23/12</div>','>v1822 · 23/12</div>')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
