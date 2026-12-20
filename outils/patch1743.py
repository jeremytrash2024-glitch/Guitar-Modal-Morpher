import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1743 — fiche 📋 : « ne pas mettre deux fois la même note : choisir le chemin le plus confortable (ici case 18, corde de Sol) » (Jérémy).
#   Sur l'arpège et sur la gamme, chaque hauteur n'apparaît qu'une fois dans le cadre. On monte note par note ; quand une note a
#   deux places, on prend la plus proche de la note d'avant (cases d'abord, puis cordes), sans redescendre de corde ; à égalité,
#   on reste sur la même corde (Do# m7, cases 14-18 : Si → Do# reste sur la corde de Sol, case 16 → 18, au lieu de la corde de Si, case 14).
rep('>v1742 · 20/12</div>','>v1743 · 20/12</div>')
rep('''function _sfCelArp(g, cad, h){''','''function _sfChemin(N){   // v1743 : une seule place par hauteur, le chemin le plus confortable
const tun=_sfTun(); N.forEach(n=>{ n.midi=tun[n.s]+n.f; });
const H=[...new Set(N.map(n=>n.midi))].sort((a,b)=>a-b), out=[]; let prev=null;
H.forEach(m=>{ const C=N.filter(n=>n.midi===m); let best=C[0];
if(C.length>1){ const cout=n=>prev ? Math.abs(n.f-prev.f)+0.6*Math.abs(n.s-prev.s)+(n.s<prev.s?20:0) : n.s;
best=C.slice().sort((a,b)=>cout(a)-cout(b))[0]; }
out.push(best); prev=best; });
return out; }
function _sfCelArp(g, cad, h){''')
rep('''return _sfManche("L'arpège : "+_accFr(g.arp), "les mêmes cases que l'accord", cad, N, L.arp, h, "sf-arp"); }''',
    '''return _sfManche("L'arpège : "+_accFr(g.arp), "les mêmes cases que l'accord", cad, _sfChemin(N), L.arp, h, "sf-arp"); }''')
rep('''const GS=_sfGamme(g); return _sfManche("La gamme : "+(GS?GS.nom:_grNomGamme(g.sc)), "le mode de ces accords", cad, N, L.gam, h, "sf-gamme"); }''',
    '''const GS=_sfGamme(g); return _sfManche("La gamme : "+(GS?GS.nom:_grNomGamme(g.sc)), "le mode de ces accords", cad, _sfChemin(N), L.gam, h, "sf-gamme"); }''')
rep('''c.classList.add("sf-note"); c.dataset.s=String(n.s); c.dataset.f=String(n.f); c.dataset.pc=String(n.pc); c.dataset.lab=n.lab;''',
    '''c.classList.add("sf-note"); c.dataset.s=String(n.s); c.dataset.f=String(n.f); c.dataset.pc=String(n.pc); c.dataset.lab=n.lab; if(n.midi!=null) c.dataset.midi=String(n.midi);''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
