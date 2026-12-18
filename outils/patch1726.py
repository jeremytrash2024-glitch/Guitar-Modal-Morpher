import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
rep('''    const fl=n.b?"#4d82e8":"#f08a24", moit=(n.b&&n.o) ? '<path class="arp-moitie" d="M'+cx+' '+(cy-17)+' A17 17 0 0 1 '+cx+' '+(cy+17)+' Z" fill="#f08a24"/>' : '';   // v1725
    h+='<g data-midi="'+n.midi+'" data-c="'+n.c+'" data-f="'+n.f+'" data-fill="'+fl+'"'+(n.o?' data-sup="1"':'')+(n.b?' data-base="1"':'')+(dp?' data-depart="1"':'')+'><circle cx="'+cx+'" cy="'+cy+'" r="17" fill="'+fl+'" stroke="'+(r?"#f5c518":dp?"#19e0ff":n.b?"#6f9cf0":"#f7b267")+'" stroke-width="'+((r||dp)?3.5:2)+'"/>'+moit+'<text x="'+cx+'" y="'+(cy+5)+'" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">'+lab(n.s)+'</text></g>'; });''','''    /* v1726 (Jérémy : « il faut que ça affiche un arpège ») : posé, l'arpège orange en pastilles pleines, notes communes comprises ;
       les notes de la base seule en petits cercles bleus pâles, comme repère */
    const pale=pose() && n.b && !n.o, fl=n.o?"#f08a24":"#4d82e8", op=pale?".18":"1", tc=pale?"#9fb6e8":"#fff";
    h+='<g data-midi="'+n.midi+'" data-c="'+n.c+'" data-f="'+n.f+'" data-fill="'+fl+'" data-op="'+op+'" data-tc="'+tc+'"'+(n.o?' data-sup="1"':'')+(n.b?' data-base="1"':'')+(pale?' data-pale="1"':'')+(dp?' data-depart="1"':'')+'><circle cx="'+cx+'" cy="'+cy+'" r="'+(pale?14:17)+'" fill="'+fl+'" fill-opacity="'+op+'" stroke="'+(r?"#f5c518":dp?"#19e0ff":n.o?"#f7b267":"#6f9cf0")+'" stroke-opacity="'+(pale?".55":"1")+'" stroke-width="'+((r||dp)?(pale?2.5:3.5):pale?1.5:2)+'"/><text x="'+cx+'" y="'+(cy+5)+'" text-anchor="middle" font-size="'+(pale?12:14)+'" font-weight="'+(pale?400:700)+'" fill="'+tc+'"'+(pale?' fill-opacity=".8"':'')+'>'+lab(n.s)+'</text></g>'; });''')
rep('''function arpPeint(g,on){ g.querySelector("circle").setAttribute("fill", on?"#ffd84d":(g.dataset.fill||"#4d82e8")); g.querySelector("text").setAttribute("fill", on?"#182234":"#fff");   // v1725 : chaque pastille retrouve sa couleur
  const m=g.querySelector(".arp-moitie"); if(m) m.style.opacity=on?"0":""; }''','''function arpPeint(g,on){ const c=g.querySelector("circle"), t=g.querySelector("text");   // v1725 : chaque pastille retrouve sa couleur ; v1726 : les pâles s'allument aussi
  c.setAttribute("fill", on?"#ffd84d":(g.dataset.fill||"#4d82e8")); c.setAttribute("fill-opacity", on?"1":(g.dataset.op||"1"));
  t.setAttribute("fill", on?"#182234":(g.dataset.tc||"#fff")); if(g.dataset.pale) t.setAttribute("fill-opacity", on?"1":".8"); }''')
rep('>v1725 · 18/12</div>','>v1726 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
