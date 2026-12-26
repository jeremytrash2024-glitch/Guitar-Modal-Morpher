# python3 outils/patch1901.py [base v1900] — v1901 : les quatre grilles aux aigus réparés (v1900) en tête des Nouveautés (demande de Jérémy)
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
N=[("rock-un-doigt-re","Un seul doigt bouge : les notes hautes du Solo tiennent (Rock)"),("metal-grieg-roi","Grieg en galop : les aigus de la reprise à deux guitares (Metal)"),("metal-malmsteen-sensible","Malmsteen, le diminué qui grimpe : le haut des montées (Metal)"),("metal-haendel-ballade","Haendel en ballade : le haut des arpèges (Metal)")]
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n'+''.join('["%s","v1900 : aigus réparés — %s"],   // v1901\n'%x for x in N))
s=rep(s,'>v1900 · 26/12</div>','>v1901 · 26/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
