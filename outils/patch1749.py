import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1749 — Magic : à la fermeture du panneau, la carte garde toujours la position qu'il montre, touchée ou non
#   (Jérémy ne comprenait pas que le La 7 revienne à son doigté ; choix : « toujours garder », ↺ pour revenir).
rep('>v1748 · 20/12</div>','>v1749 · 20/12</div>')
rep('''card._mgGarder=()=>{ if(dropPanel._choisi && dropPanel._cur){ montrer(dropPanel._cur.voicing); } dropPanel._choisi=false; };''',
'''card._mgGarder=()=>{ if(dropPanel._cur){ montrer(dropPanel._cur.voicing); } };   // v1749 : toujours la position du panneau''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
