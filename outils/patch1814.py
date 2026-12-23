# python3 outils/patch1814.py [base v1813] — « Éclaircie lydienne » et « Funk serré en La mineur » : guitare encore un poil plus sèche (Jérémy) — entre le réglage courant et celui de « La basse qui file »
import sys,re; sys.path.insert(0,'outils')
from recette import fin_grille
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
R={"fus-bright-lydian":float(sys.argv[2]) if len(sys.argv)>2 else 0.8,"fk-paspalj-funk-lam":float(sys.argv[3]) if len(sys.argv)>3 else -2.9}
for id,db in R.items():
    a=s.index('{id:"%s"'%id); z=fin_grille(s,a); g=s[a:z]
    g,n=re.subn(r'coupsNets:\{[^}]*\}','coupsNets:{sec:0.09, rel:0.035, tient:2.25, temps:0.42}',g); assert n==1
    g,n=re.subn(r'rythmeDb:[-\d.]+','rythmeDb:%g'%db,g); assert n==1
    s=s[:a]+g+s[z:]
assert s.count('>v1813 · 23/12</div>')==1; s=s.replace('>v1813 · 23/12</div>','>v1814 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
