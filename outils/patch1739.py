import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1739 — fiche 📋 : sur les 14 grilles à arpège fixé, l'en-tête le dit (Jérémy : « j'avais choisi avec la sixte » sur Le doigt
#   qui descend ; choix : garder l'arpège de la grille, mais l'écrire en tête).
rep('>v1738 · 20/12</div>','>v1739 · 20/12</div>')
rep('''if(!_sfArpFixe(gr)){ const d=[0,2,4,5,6].includes''',
'''if(_sfArpFixe(gr)){ _ficheTexte(svg, M, yy+0.6, "Arpèges choisis par la grille (le réglage « Arpège depuis » du manche ne s'applique pas ici)", 3, {fill:"#5b6270"}).classList.add("sf-depuis"); yy+=4.4; }   // v1739
if(!_sfArpFixe(gr)){ const d=[0,2,4,5,6].includes''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
