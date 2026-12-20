import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1737 — fiche 📋 : l'écran montre les pages du PDF (Jérémy : « la deuxième page c'est bien, l'autre c'est un brouillon ? » ;
#   choix : « la page comme le PDF »). Toucher une page l'agrandit (défilement de côté), toucher encore la remet.
rep('>v1736 · 20/12</div>','>v1737 · 20/12</div>')
rep('if(E.info){ _ficheTexte(svg, M, yy-1, E.info, 3.2, {fill:"#5b6270"}); yy+=4.6; }',
    'if(E.info){ _ficheTexte(svg, M, yy-1, E.info, 3.2, {fill:"#5b6270"}).classList.add("sf-info-page"); yy+=4.6; }')
rep('const blk=_ficheEl("g",{class:"sf-bloc-pdf"}, svg);\n_ficheTexte(blk, M, y+3, b.titre, 4, {gras:true});',
    'const blk=_ficheEl("g",{class:"sf-bloc-pdf sf-bloc"}, svg);\n_ficheTexte(blk, M, y+3, b.titre, 4, {gras:true}).classList.add("sf-titre-bloc");')
rep('let x=M; b.cels.forEach((c,i)=>{ const w=i===0?SF_W_ACC:SF_W_MAN;',
    'let x=M; b.cels.forEach((c,i)=>{ const w=i===0?SF_W_ACC:SF_W_MAN; c.classList.add("sf-cel", ["sf-cel-acc","sf-cel-arp","sf-cel-gam"][i]);')
a=s[s.find('{ const E=_sfEntete(gr), en=document.createElement("div"); en.className="sf-entete";'):]
a=a[:a.find('d.appendChild(cols); ov.appendChild(d); });')+len('d.appendChild(cols); ov.appendChild(d); });')]
rep(a,'''const aide=document.createElement("div"); aide.className="sf-aide"; aide.textContent="Touche une page pour l'agrandir, encore une fois pour la remettre."; ov.appendChild(aide);   // v1737
_sfPages(gr).forEach(svg=>{ const ap=document.createElement("div"); ap.className="fiche-apercu sf-apercu"; ap.appendChild(svg);
ap.addEventListener("click",()=>{ ap.classList.toggle("zoom"); }); ov.appendChild(ap); });''')
rep('''#grilleFiche .sf-aide{font-size:.82rem;color:var(--text-dim);margin:2px 2px 0;}''',
'''#grilleFiche .sf-aide{font-size:.82rem;color:var(--text-dim);margin:2px 2px 0;}
#grilleFiche .sf-apercu{overflow-x:auto;-webkit-overflow-scrolling:touch;}   /* v1737 : la page du PDF à l'écran */
#grilleFiche .fiche-apercu.sf-apercu.zoom svg{width:220%;max-width:none;}''')
rep('''@media (orientation:landscape){ #grilleFiche .sf-cols{grid-template-columns:52fr 64fr 64fr;align-items:start;} #grilleFiche .sf-cel-acc{width:auto;justify-self:stretch;} #grilleFiche .sf-aide{display:none;} }''',
    '''@media (orientation:landscape){ #grilleFiche .sf-cols{grid-template-columns:52fr 64fr 64fr;align-items:start;} #grilleFiche .sf-cel-acc{width:auto;justify-self:stretch;} }''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
