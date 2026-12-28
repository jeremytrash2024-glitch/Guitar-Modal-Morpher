# python3 outils/patch1940.py [base v1939] — v1940 : sur un accord #11, la pastille s'appelle #11, plus b5 (Jérémy : « Oui »). Cartes et manche (_degSur12, par le nom de l'accord), fiches à imprimer (_ficheRole : quinte juste dans l'accord).
# Les m7b5, dim, 7alt et 7b5 gardent leur b5.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'return "#5";\nreturn SEMITONE_DEGREE_LABELS[d]; }','return "#5";\nif(d===6 && /#11/.test(n)) return "#11";   // v1940\nreturn SEMITONE_DEGREE_LABELS[d]; }')
s=rep(s,'5:(a3||a7)?"11":"4",6:"b5",7:"5",8:"#5",9:dim7?"bb7":(a7?"13":"6"),10:"b7",11:"7"}[iv];','5:(a3||a7)?"11":"4",6:onze?"#11":"b5",7:"5",8:"#5",9:dim7?"bb7":(a7?"13":"6"),10:"b7",11:"7"}[iv];')
s=rep(s,'const lab={0:"1",1:"b9",2:(a3||a7)?"9":"2"','const onze=S.includes(4)&&S.includes(7);   // v1940 : la quinte juste est là, donc c\'est une #11\nconst lab={0:"1",1:"b9",2:(a3||a7)?"9":"2"')
s=rep(s,': (iv===6||iv===7||iv===8) ? FICHE_ROLES.quinte',': ((iv===6&&!onze)||iv===7||iv===8) ? FICHE_ROLES.quinte')
s=rep(s,'"font-size":lblTxt.length>1?8:9','"font-size":lblTxt.length>2?7:lblTxt.length>1?8:9')
s=rep(s,'>v1939 · 28/12</div>','>v1940 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
