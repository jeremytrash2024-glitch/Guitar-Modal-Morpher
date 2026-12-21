import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1753 — paysage, panneau 🎚 : les 4 boutons de nappe un peu plus petits (Jérémy : « si c'est possible les réduire un peu »),
#   à la taille des boutons de la 2e ligne (Rafales, Pédales…).
rep('>v1752 · 21/12</div>','>v1753 · 21/12</div>')
rep('#couchesPanel .nappe-rac-lb{flex:0 0 auto;margin:0 4px 0 0;font-size:.8rem;}',
    '#couchesPanel .nappe-rac-lb{flex:0 0 auto;margin:0 4px 0 0;font-size:.66rem;}')
rep('#couchesPanel .nappe-rac-b{flex:0 0 auto;padding:7px 14px !important;border-radius:999px;font-weight:700;}',
    '#couchesPanel .nappe-rac-b{flex:0 0 auto;padding:3px 12px !important;border-radius:999px;font-weight:700;font-size:.6rem !important;line-height:1.1;min-height:0 !important;}   /* v1753 : plus petits */')
open(p,'w',encoding='utf-8').write(s)
print("ok")
