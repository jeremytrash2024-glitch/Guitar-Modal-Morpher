# python3 outils/patch1930.py [base v1929] — v1930 : « La locrien bb7 — un doigt à la fois » supprimée (Jérémy : « à rerefaire ou à supprimer. Trop d'accords casse-doigts qui sonnent pas ») ; ses notes restent dans
# « La boîte à musique cassée » (« excellente, j'adore »), qui entre dans ❤️ Préférées.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1929 · 28/12</div>','>v1930 · 28/12</div>')
i=s.index('{id:"prog-echhmaj-locrien-bb7"'); z=fin_grille(s,i)
if s[z]==',':
    z+=1
    while s[z] in ' \n': z+=1
    s=s[:i]+s[z:]
else: s=s[:s.rindex(',',0,i)]+s[z:]
s=rep(s,'["prog-echhmaj-locrien-bb7","v1929 : La locrien ♭♭7 réécrite — un doigt à la fois (Progressif)"],   // v1929\n','')
s=rep(s,'const PREFEREES="cin-berceuse-chateau prog-echmel-mixo-b6 ','const PREFEREES="cin-berceuse-chateau prog-echmel-mixo-b6 cin-boite-musique-cassee ')
assert 'prog-echhmaj-locrien-bb7' not in s
open('essai/complet.html','w',encoding='utf-8').write(s)
