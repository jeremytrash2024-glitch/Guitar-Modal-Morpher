# python3 outils/patch1784.py <rythmeDb> — « La basse qui file » : guitare encore plus sèche, qui fait partie du rythme (Jérémy). Plus aucun coup qui sonne.
import sys; sys.path.insert(0,'outils')
from recette import *
r=sys.argv[1] if len(sys.argv)>1 else "-0.5"
s=lire(); s=rep(s,'>v1783 · 22/12</div>','>v1784 · 22/12</div>')
# coupsNets.rel : durée de l'extinction (0,06 s par défaut, ce qui empêchait un coup de durer moins de 0,1 s)
s=rep(s,'let _coupNet=false;','let _coupNet=false, _coupNetRel=0.06;')
s=rep(s,'dispo=(b.duration-deb)/src.playbackRate.value, rel=0.06, tenue=','dispo=(b.duration-deb)/src.playbackRate.value, rel=(typeof _coupNet!=="undefined" && _coupNet) ? _coupNetRel : 0.06, tenue=')
s=rep(s,'  _coupNet=true;\n','  const _rl=_cn.rel||0.06; _coupNet=true; _coupNetRel=_rl;\n')
s=rep(s,'Math.max(0.04, total-0.06-i*sw)','Math.max(0.04, total-_rl-i*sw)')
a=s.index('{id:"fk-jaco-basse-file"'); z=fin_grille(s,a); g=s[a:z]
g=rep(g,'coupsNets:{sec:0.13, tient:2.25, temps:0.64}','coupsNets:{sec:0.075, rel:0.025}'); g=rep(g,'rythmeDb:-4','rythmeDb:'+r)
s=s[:a]+g+s[z:]
s=rep(s,"la basse qui file — sa basse gardée, sax et Solo écrits autour du Fa#, nylon net (Funk)","la basse qui file — guitare très sèche qui fait partie du rythme ; sax et Solo écrits autour du Fa# (Funk)")
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
