# python3 outils/patch2008.py [base v2007] — v2008 : la basse écrite est lue au bon endroit quand la dernière mesure d'un accord est plus courte (accord de 6 temps, ou accord suivant en avance).
# Avant : le début de la mesure était calculé « numéro × longueur de CETTE mesure » (2 au lieu de 4). Champ de grille basseLue:true ; d'abord « Vamp funk en La — le lit de Greg Howe » seule, à écouter par Jérémy (« Oui, allons-y »). Sept autres attendent : voir docs/ETAT.md.
import sys; sys.path.insert(0,'outils')
from recette import *
from patch1971 import nouveaute
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const longue=chord.basseLigne.some(x=>x[0]>=beats), off=longue ? (o.barIdx||0)*beats : 0;','const lue=(typeof o.barStart==="number"), pleine=(lue && o.barIdx>0) ? o.barStart/o.barIdx : beats;   // v2008 : la vraie place de la mesure dans l\'accord, même si elle est plus courte\nconst longue=chord.basseLigne.some(x=>x[0]>=pleine), off=longue ? (lue ? o.barStart : (o.barIdx||0)*beats) : 0;')
s=rep(s,'{tour:tour|0, barIdx:bar, barBeats:p.beats})','{tour:tour|0, barIdx:bar, barBeats:p.beats, barStart:gr.basseLue ? p.start : undefined})')
s=rep(s,'barIdx:g.bar, barBeats:g.beats, fifthUp:fifthUp,','barIdx:g.bar, barBeats:g.beats, barStart:(gr && gr.basseLue) ? plan[g.bar].start : undefined, fifthUp:fifthUp,')
s=rep(s,'barIdx:bar, barBeats:barBeats, fifthUp:fifthUp,','barIdx:bar, barBeats:barBeats, barStart:(gr && gr.basseLue) ? plan[bar].start : undefined, fifthUp:fifthUp,')
s=rep(s,'{id:"fus-howe-vamp-lam", ','{id:"fus-howe-vamp-lam", basseLue:true, ')
s=nouveaute(s,"fus-howe-vamp-lam","v2008 : Vamp funk en La, le lit de Greg Howe — la basse slap jouée comme elle est écrite (Fusion)",2008)
s=rep(s,'>v2007 · 01/01</div>','>v2008 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
