# python3 outils/patch1849.py [base v1848] — Nouveautés : les 30 dernières (268 sur 369, le mot ne disait plus rien ; accord de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('return grids.length ? {label:"🆕 Nouveautés", nouveautes:true, id:null, groove:null, grids, famDe, versions} : null;','grids.length=Math.min(grids.length,30);   // v1849 : les 30 dernières ; les autres restent dans leur style\nreturn grids.length ? {label:"🆕 Nouveautés", nouveautes:true, id:null, groove:null, grids, famDe, versions} : null;')
r('({g,f,n:N(fr(g.name)),','({g,f,n:N(fr(g.name)+" "+g.name),')   # la recherche trouve aussi le nom d'origine (Cmaj7 comme Do maj7)
r('>v1848 · 24/12</div>','>v1849 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
