# python3 outils/patch2016.py [base v2015] — v2016 : dans « Une seule fois, le Ré# », Ré 6 prend le doigté de Jérémy, x-x-0-4-3-2 (à la place de x-5-7-4-7-x) ; « Le soulèvement » entre dans les Préférées (« Les deux grilles dans les préférées » ; Le Japon y était déjà), et les deux sortent de la liste « À écouter ».
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
i=s.index('{id:"fus-mi-mixob6-harmonique"'); k=fin_grille(s,i); s=s[:i]+rep(s[i:k],'voicing:"x-5-7-4-7-x"','voicing:"x-x-0-4-3-2"')+s[k:]
s=rep(s,'const PREFEREES="cin-berceuse-chateau fus-stern-sans-tierce-mi ','const PREFEREES="cin-berceuse-chateau rock-thammarat-soulevement fus-stern-sans-tierce-mi ')
s=rep(s,'const REFAITES="rock-thammarat-soulevement cin-japon-cinq-gammes ','const REFAITES="')
s=rep(s,'>v2015 · 01/01</div>','>v2016 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
