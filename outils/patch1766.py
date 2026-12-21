import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1766 — La maj7#5#11 (Lydien augmenté) : doigté choisi par Jérémy, 5-x-6-6-6-x (La Sol# Do# Fa : R 7 3 #5 — sa forme maj7
# R x 7 3 5, la quinte montée d'une case) ; la #11 (Ré#) reste à la nappe et au 2e accord (Si/La).
rep('>v1765 · 21/12</div>','>v1766 · 21/12</div>')
rep('''  "0,3,7,9,11":{f:[5,null,4,5,5,4], root:9}};   // La m6(maj7) : 5-x-4-5-5-4 (21/12)''','''  "0,3,7,9,11":{f:[5,null,4,5,5,4], root:9},   // La m6(maj7) : 5-x-4-5-5-4 (21/12)
  "0,4,6,8,11":{f:[5,null,6,6,6,null], root:9}};   // La maj7#5#11 : 5-x-6-6-6-x, sans la #11 (21/12)''')
open(p,'w',encoding='utf-8').write(s); print("ok")
