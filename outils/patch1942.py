# python3 outils/patch1942.py [base v1941] — v1942 : les pastilles des accords portent le nom des jazzmen (Jérémy : « Oui, corrige-les »).
# Avec une tierce dans l'accord : 9 (plus 2), b9 (plus b2), #9 (plus b3 à côté de la 3), 11 (plus 4) ; b13 sur les 7alt et b13 (plus b6) ; 13 sur les 13 (plus 6) ; bb7 sur les dim7 (plus 6). Les sus gardent 2 et 4, les m6 leur 6.
# La pastille dorée est la fondamentale, où qu'elle soit (avant : la note la plus grave, même quand c'était une autre) ; pas de doré quand le doigté n'a pas la fondamentale (Ré m9 x-8-7-5-5-x).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'if(d===6 && /#11/.test(n)) return "#11";   // v1940\n','''if(d===6 && /#11/.test(n)) return "#11";   // v1940
if(d===8 && /alt|b13/.test(n)) return "b13";   // v1942
if(d===9 && /13/.test(n)) return "13";
if(d===9 && /dim7/.test(n)) return "bb7";
if(!/sus/.test(n) && (S && (S.has(3)||S.has(4)) || /9|11|13/.test(n))){ if(d===1) return "b9"; if(d===2) return "9"; if(d===5) return "11"; if(d===3 && S && S.has(4) && !/^[A-G][#b]?m(?!aj)/.test(n)) return "#9"; }
if(d===2 && /sus/.test(n) && /9/.test(n)) return "9";
''')
s=rep(s,'const isRoot = (opts.nomAccord && colorTuning &&','const isRoot = (colorTuning &&')
s=rep(s,'>v1941 · 28/12</div>','>v1942 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
