# python3 outils/patch1830.py [base v1829] — un écran : à la première ouverture, l'accord était écrasé (capture de Jérémy) : la place des accords se mesurait avant que les boutons soient rangés sur deux lignes
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r(open('outils/ue1829/ue.js',encoding='utf-8').read(),open('outils/ue1830/ue.js',encoding='utf-8').read())
r('>v1829 · 23/12</div>','>v1830 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
