# python3 outils/patch1833.py [base v1832] — accueil en tuiles, tout en un écran, ▶ Reprendre et ? (maquette B, choix de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('_selectedGrid=gr;                  // garde la sélection cohérente si on ressort','_selectedGrid=gr;                  // garde la sélection cohérente si on ressort\ntry{ if(window._accueil && window._accueil.noter) window._accueil.noter(gr); }catch(e){}   // v1833 : ▶ Reprendre')
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/accueil1833/ac.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/accueil1833/ac.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1832 · 23/12</div>','>v1833 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
