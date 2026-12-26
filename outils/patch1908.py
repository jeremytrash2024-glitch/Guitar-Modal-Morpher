# python3 outils/patch1908.py [base v1907] — v1908 : « Échelle majeure harm. 4/7 · La mixolydien b2 » (Rock), trois doigtés choisis par Jérémy à la guitare, trouvés avec les autres positions (v1907).
# A7 x-0-x-0-2-x (« plus simple à écouter et jouer »), Gm(maj7) 3-5-4-3-3-3 (« plus complet, sonne mieux et est plus naturel »), F#m7 x-0-2-2-2-2 (« le son est vraiment mieux »). Em7b5 ne bouge pas.
# La description parlait des anciennes cases : refaite, courte.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
a=s.index('{id:"rock-echhmaj-mixo-b2"'); z=fin_grille(s,a); g=s[a:z]
for n,x,y in (('A7','5-x-5-6-5-x','x-0-x-0-2-x'),('Gm(maj7)','3-x-4-3-3-x','3-5-4-3-3-3'),('F#m7','2-x-2-2-2-x','x-0-2-2-2-2')): g=rep(g,'{name:"%s",beats:8,voicing:"%s"'%(n,x),'{name:"%s",beats:8,voicing:"%s"'%(n,y))
i=g.index('desc:"')+6; j=g.index('",',i)
g=g[:i]+"Le geste : la basse descend, La, Sol, Fa#, Mi. Deux accords s'ouvrent sur le La à vide, La 7 et Fa# m7 ; entre les deux, Sol m(maj7) fait entendre le Sib. Pour improviser : La mixolydien b2 partout (La Sib Do# Ré Mi Fa# Sol). Pose le Sib et laisse-le retomber sur le La."+g[j:]
s=s[:a]+g+s[z:]
s=rep(s,'"v1904 : Solo, Phrase et basse plus forts"','"v1908 : trois doigtés de Jérémy"')
s=rep(s,'>v1907 · 26/12</div>','>v1908 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
