# python3 outils/patch1815.py [base v1814] — « Éclaircie lydienne » et « Funk serré en La mineur » : basse plus forte (Jérémy)
import sys,re; sys.path.insert(0,'outils')
from recette import fin_grille
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
for id,db in {"fus-bright-lydian":13.2,"fk-paspalj-funk-lam":12.8}.items():
    a=s.index('{id:"%s"'%id); z=fin_grille(s,a); g=s[a:z]
    g,n=re.subn(r'basseSortieDb:[-\d.]+','basseSortieDb:%g'%db,g); assert n==1; s=s[:a]+g+s[z:]
assert s.count('>v1814 · 23/12</div>')==1; s=s.replace('>v1814 · 23/12</div>','>v1815 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
