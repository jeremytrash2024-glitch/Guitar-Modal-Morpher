import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1750 — paysage : le titre « 🎹 La grille » (en-tête de la section des accords) passait sous « Gamme | Accords »
#   en haut de Magic (capture de Jérémy). En paysage, la section est toujours ouverte : son en-tête est caché ;
#   en vue Accords, l'en-tête « 📐 Réglages » aussi (le manche y est caché).
rep('>v1749 · 20/12</div>','>v1750 · 20/12</div>')
rep('''body.in-app.grid-mode.pv-accords #accChords{display:block !important;}''','''body.in-app.grid-mode.pv-accords #accChords{display:block !important;}
body.in-app.grid-mode #accChords > summary,body.in-app.grid-mode.pv-accords #accBoard > summary{display:none !important;}   /* v1750 : plus de « La grille » / « Réglages » sous la bascule */''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
