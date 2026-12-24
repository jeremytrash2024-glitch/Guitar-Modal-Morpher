# python3 outils/patch1846.py [base v1845] — couché, « Travailler dans l'Étude » : le manche se redessine sur la gamme choisie
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('if(typeof renderChain==="function") renderChain();   // v1844 : la chaîne gardait les modes d\'avant\n','if(typeof renderChain==="function") renderChain();   // v1844 : la chaîne gardait les modes d\'avant\nappState.morphProgress=0; if(typeof renderFretboard==="function") renderFretboard();   // v1846 : couché, le manche restait sur l\'ancienne gamme\n')
r('>v1845 · 24/12</div>','>v1846 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
