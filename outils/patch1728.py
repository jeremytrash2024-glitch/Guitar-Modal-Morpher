import sys, re
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# 1. nouveau rythme : la batterie du Funk « The One », le kit des grilles fusion, la guitare en coups courts dans les trous de la grosse caisse
i=s.find('funkJB:{label:"Funk (The One)", kit:"acoustic",\ndrum:{'); assert i>0
j=s.find('}},',i)+3
fj=s[i:j]
dr=fj[fj.find('drum:{'):fj.find(', guitar:') if ', guitar:' in fj else fj.find(',\nguitar:')]
new='funkFusion:{label:"Funk (The One) · kit fusion", kit:"rock",   // v1728 — Jérémy (So What en quartes) : la batterie du Funk The One, le kit des grilles fusion ; la guitare pique des coups courts entre les coups de grosse caisse (0, 1¾, 2½), avec la caisse sur 2 et 4, sans étouffés\n'+dr+', guitar:{mode:"strum",hits:[[0.75,0.22],[1,0.25],[1.5,0.22,"u"],[2.25,0.22],[3,0.25],[3.5,0.22,"u"]]}}, '
s=s[:j]+' '+new+s[j:]
rep('funk:"funk_jb", funkJB:"funk_jb",','funk:"funk_jb", funkJB:"funk_jb", funkFusion:"funk_jb",')
rep('["std","funk funkJB disco fusionDroit','["std","funk funkJB funkFusion disco fusionDroit')
rep('funk:"guitar", funkJB:"guitar",','funk:"guitar", funkJB:"guitar", funkFusion:"guitar",')
# 2. la grille : nylon, funk, basse sur la grosse caisse
i=s.find('{id:"fus-quartes-sowhat", root:"D"'); j=s.find(']}\n    ]},',i); assert i>0 and j>i
g=s[i:j]
g=g.replace('feel:"droit", fondamentale:"nom",','feel:"droit", fondamentale:"nom", voix:"nylon",',1)
g=g.replace('tempo:96, groove:"fusionDroit",','tempo:96, groove:"funkFusion",',1)
g=g.replace('/* v1698 — So What, l\'accord et son voisin, puis une quarte plus haut (Jérémy) */','/* v1698 — So What, l\'accord et son voisin, puis une quarte plus haut (Jérémy) ; v1728 : nylon, funk « The One » au kit fusion, basse sur la grosse caisse */',1)
L1='basseLigne:[[0,0,1.5],[1.5,7,0.5],[2,0,1],[3,7,1]]'
assert g.count(L1)==8
g=g.replace(L1,'basseLigne:[[0,0,0.75],[1.75,0,0.5],[2.5,7,1.25]]')
def b2(m):
    a=m.group(1)
    return 'basseLigne2:[[0,0,0.5],[0.75,12,0.25],[1.75,0,0.5],[2.5,7,0.5],[3,10,0.5],[3.5,'+a+',0.5]]'
g,n=re.subn(r'basseLigne2:\[\[0,0,1\],\[1,7,0\.5\],\[1\.5,10,0\.5\],\[2,12,1\],\[3,7,0\.5\],\[3\.5,(-?\d+),0\.5\]\]',b2,g); assert n==8, n
s=s[:i]+g+s[j:]
rep('>v1727 · 18/12</div>','>v1728 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
