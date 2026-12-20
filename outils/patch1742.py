import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1742 — fiche 📋 : un accord par rangée (Jérémy : « pourquoi deux accords côte à côte au lieu d'un par ligne, ce qui conserve
#   la taille et la lecture aussi puisque encadré »). Le diagramme garde sa grande taille ; un accord déjà montré reste une seule fois.
rep('>v1741 · 20/12</div>','>v1742 · 20/12</div>')
rep('if(!g || g.cle!==cle || g.accords.length>=2 || _sfCadre(g.accords.concat([c])).n>5){','if(!g || g.cle!==cle || g.accords.length>=1){')
open(p,'w',encoding='utf-8').write(s)
print("ok")
