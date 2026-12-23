# python3 outils/patch1839.py [base v1838] — onglet Chercher : manche noir de 5 cases, la 1re note touchée = la tonique (maquette A, choix de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/chercher1839/ch.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/chercher1839/ch.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1838 · 24/12</div>','>v1839 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
