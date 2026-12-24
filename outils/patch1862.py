# python3 outils/patch1862.py [base v1861] — Triades & quartes sur le manche (maquette de Jérémy, version A)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/tq1862/qt.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/tq1862/qt.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1861 · 24/12</div>','>v1862 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
