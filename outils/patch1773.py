import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1773 — les six grilles dont la guitare coupe net, en tête des Nouveautés (demande de Jérémy)
rep('>v1772 · 21/12</div>','>v1773 · 21/12</div>')
rep('const NOUVEAUTES=[\n','''const NOUVEAUTES=[
["fus-quartes-sowhat","v1771 : la guitare coupe net, un seul coup par mesure sonne (Fusion)"],   // v1773
["fus-sixte-doigt","v1772 : la guitare coupe net, un seul coup par mesure sonne (Fusion)"],
["fus-just-two-of-us","v1772 : la guitare coupe net, seul le premier temps sonne (Fusion)"],
["fus-quartes-basse","v1772 : la guitare coupe net et s'entend mieux, seul le premier temps sonne (Fusion)"],
["jz-so-what-deplace","v1772 : la guitare coupe net, seul le premier temps sonne (Jazz)"],
["jz-basse-marche","v1772 : la guitare coupe net, seul le premier temps sonne (Jazz)"],
''')
open(p,'w',encoding='utf-8').write(s); print("ok")
