# python3 outils/patch1860.py [base v1859] — Palette d'émotions : le pad revient, les grilles entrent en fondu, du plus doux au plus tendu (demandes de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# le module de v1859, remplacé par sa nouvelle version
a='<style>/* v1859 — PALETTE'; i=s.index(a); j=s.index('</style>',i); s=s[:i]+'<style>'+open('outils/emo1859/em.css',encoding='utf-8').read()+s[j:]
i=s.index('// v1859 — Palette d\'émotions'); j=s.index('</script>',i); s=s[:i]+open('outils/emo1859/em.js',encoding='utf-8').read()+s[j:]
r('const db=fort?-23:-31;','const db=typeof fort==="number"?fort:fort?-23:-31;')
# Choisir une grille, rangé par émotion : le même ordre
r('return _EMO_FICHES.map(f=>{ const famDe={}, grids=[];','const ordre=["lydienAug","lydien","add9","ionien","lydienDom","mixolydien","majeurHarmo","sus4","dorien","eolien","locrien2","harmoMineur","phrygienDom","phrygien","locrien","altere"];   // v1860 : du plus doux au plus tendu, comme la Palette\nreturn [..._EMO_FICHES].sort((a,b)=>ordre.indexOf(a.id)-ordre.indexOf(b.id)).map(f=>{ const famDe={}, grids=[];')
r('>v1859 · 24/12</div>','>v1860 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
