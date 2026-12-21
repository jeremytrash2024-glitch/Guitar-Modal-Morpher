import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1765 — La m6(maj7) (Mineur mélodique) : doigté choisi par Jérémy parmi des doigtés vérifiés, 5-x-4-5-5-4
# (La Fa# Do Mi Sol# : R 6 b3 5 7 — sa forme m6 R x 6 b3 5, l'index couché prend la 7 sur le Mi aigu).
rep('>v1764 · 21/12</div>','>v1765 · 21/12</div>')
rep('''const EB_DOIGTES_ECRITS={"0,1,4,6,10":{f:[null,6,7,6,8,6], root:9}};   // La 7(♭9,#11) : x-6-7-6-8-6 (21/12)''',
'''const EB_DOIGTES_ECRITS={"0,1,4,6,10":{f:[null,6,7,6,8,6], root:9},   // La 7(♭9,#11) : x-6-7-6-8-6 (21/12)
  "0,3,7,9,11":{f:[5,null,4,5,5,4], root:9}};   // La m6(maj7) : 5-x-4-5-5-4 (21/12)''')
open(p,'w',encoding='utf-8').write(s); print("ok")
