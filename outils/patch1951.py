# python3 outils/patch1951.py [base v1950] — v1951 : le surnom des grilles dans la liste « Choisir une grille » (Jérémy, deux fois : « Je ne la trouve pas » ; proposé, « Oui »).
# Avant : seulement ce qui précède le tiret (« La ionien #5 #2 ») ; le surnom ne s'affichait qu'une fois la ligne touchée. Maintenant : sous le nom, sur une ligne, sans la parenthèse finale ; ligne ouverte : inchangée.
import sys; sys.path.insert(0,'outils')
from recette import lire, rep
s=lire(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html')
s=rep(s,'if(o&&s) b.append(X("p","cg-s",fr(s)));','if(s) b.append(X("p","cg-s",fr(o?s:s.replace(/\\s*\\([^()]*\\)$/,""))));   // v1951 : le surnom toujours visible\n')
s=rep(s,'.cg-r.ouvert>button p.cg-s{color:#b9a4ea;white-space:normal;}','.cg-r>button p.cg-s{color:#b9a4ea;} .cg-r.ouvert>button p.cg-s{white-space:normal;}')
s=rep(s,'>v1950 · 30/12</div>','>v1951 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
