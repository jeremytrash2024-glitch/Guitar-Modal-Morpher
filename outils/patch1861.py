# python3 outils/patch1861.py [base v1860] — Palette d'émotions : tenir l'accord pour jouer par-dessus (demande de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# le module de v1859, remplacé par sa nouvelle version
a='<style>/* v1859 — PALETTE'; i=s.index(a); j=s.index('</style>',i); s=s[:i]+'<style>'+open('outils/emo1859/em.css',encoding='utf-8').read()+s[j:]
i=s.index('// v1859 — Palette d\'émotions'); j=s.index('</script>',i); s=s[:i]+open('outils/emo1859/em.js',encoding='utf-8').read()+s[j:]
r('>v1860 · 24/12</div>','>v1861 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
