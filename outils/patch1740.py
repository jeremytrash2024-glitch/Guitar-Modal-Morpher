import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1740 — fiche 📋 : « les accords sont tout petits » (Jérémy, capture de Le Mi ne bouge pas : 5 accords sur une rangée, cases 7 à 16).
#   Une rangée a au plus 2 accords, et ils tiennent dans 5 cases ; sinon l'accord suivant ouvre une nouvelle rangée.
rep('>v1739 · 20/12</div>','>v1740 · 20/12</div>')
rep('''if(!g || g.cle!==cle){ g={cle, arp, sc, accords:[]}; G.push(g); }
if(!g.accords.some(a=>a.name===c.name && a.voicing===c.voicing)) g.accords.push(c); });''',
'''if(g && g.accords.some(a=>a.name===c.name && a.voicing===c.voicing) && g.cle===cle) return;
if(!g || g.cle!==cle || g.accords.length>=2 || _sfCadre(g.accords.concat([c])).n>5){ g={cle, arp, sc, accords:[]}; G.push(g); }   // v1740 : 2 accords au plus, dans 5 cases
g.accords.push(c); });''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
