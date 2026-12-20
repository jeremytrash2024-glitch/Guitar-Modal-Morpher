import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1736 — fiche 📋 : le nom de la progression écrit en entier, en tête (Jérémy : « il ne faut pas oublier d'écrire le
#   nom de la progression ; du coup je ne sais même pas laquelle c'est »). Titre + sous-titre de la grille, famille et
#   tempo, et la suite des accords, à l'écran (en haut de la fiche) et sur chaque page du PDF.

rep('>v1735 · 20/12</div>','>v1736 · 20/12</div>')

rep('''function _sfPages(gr){''','''function _sfEntete(gr){   // v1736 : ce qui dit de quelle progression il s'agit
const fr=t=>{ try{ return typeof window._frTraduire==="function" ? window._frTraduire(t) : t; }catch(e){ return t; } };   // comme à l'écran : Am6 = D9 → La m6 = Ré 9
const [titre, ...sous]=String(gr.name||"").split(" — ").map(fr), fam=_grFamille(gr);
return {titre, sous:sous.join(" — "), info:[fam?fam.label:"", gr.tempo?("tempo "+gr.tempo):""].filter(Boolean).join("  ·  "),
grille:"La grille : "+gr.chords.map(c=>_accFr(c.name)).join(" · ")}; }
function _sfPages(gr){''')

rep('''_ficheTexte(svg, M, M+6, gr.name.split(" — ")[0], 6.5, {gras:true}).classList.add("sf-titre-page");
_ficheTexte(svg, M, M+12, "Accord · arpège · gamme, côte à côte — dans les mêmes cases", 3.4, {fill:"#5b6270"});
const lg=_ficheEl("g",{class:"sf-legende"}, svg); let xl=M;''',
'''const E=_sfEntete(gr), suite=pages.length>0; let yy=M+6;   // v1736 : nom complet, famille, tempo, suite des accords (pages suivantes : le nom seul)
_ficheLignes(E.titre+(suite?" (suite)":""), W-2*M, suite?5:6.5, true).forEach(l=>{ _ficheTexte(svg, M, yy, l, suite?5:6.5, {gras:true}).classList.add("sf-titre-page"); yy+=suite?6:7.5; });
if(!suite){
if(E.sous) _ficheLignes(E.sous, W-2*M, 4, false).forEach(l=>{ _ficheTexte(svg, M, yy-1.5, l, 4, {fill:"#3a404c"}).classList.add("sf-sous-page"); yy+=5.2; });
if(E.info){ _ficheTexte(svg, M, yy-1, E.info, 3.2, {fill:"#5b6270"}); yy+=4.6; }
_ficheLignes(E.grille, W-2*M, 3.3, false).forEach(l=>{ _ficheTexte(svg, M, yy, l, 3.3, {}).classList.add("sf-grille-page"); yy+=4.6; });
_ficheTexte(svg, M, yy+0.6, "Fiche : accord · arpège · gamme, côte à côte, dans les mêmes cases", 3, {fill:"#5b6270"}); yy+=4.4;
}
const Ly=yy-M-13;
const lg=_ficheEl("g",{class:"sf-legende"}, svg); let xl=M;''')
# la légende et la ligne descendent avec l'en-tête
rep('''[["1",FICHE_ROLES.un],["3",FICHE_ROLES.tierce],["5",FICHE_ROLES.quinte],["7",FICHE_ROLES.sept]].forEach(([t,c])=>{ _ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:c}, lg); _ficheTexte(lg, xl+3.8, M+18, t, 3, {fill:"#5b6270", gras:true}); xl+=9; });
_ficheTexte(lg, xl, M+18, "arpège", 3, {fill:"#5b6270"}); xl+=16;
_ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:FICHE_BLEU, stroke:FICHE_OR, "stroke-width":0.6}, lg); _ficheTexte(lg, xl+3.8, M+18, "tonique", 3, {fill:"#5b6270"}); xl+=18;
_ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:"#7a3fd9"}, lg); _ficheTexte(lg, xl+3.8, M+18, "la note du mode", 3, {fill:"#5b6270"});
_ficheEl("line",{x1:M, y1:M+21, x2:W-M, y2:M+21, stroke:"#d5d9df", "stroke-width":0.3}, svg);
y=M+28; pages.push(svg); };''',
'''lg.setAttribute("transform", `translate(0 ${Ly})`);
[["1",FICHE_ROLES.un],["3",FICHE_ROLES.tierce],["5",FICHE_ROLES.quinte],["7",FICHE_ROLES.sept]].forEach(([t,c])=>{ _ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:c}, lg); _ficheTexte(lg, xl+3.8, M+18, t, 3, {fill:"#5b6270", gras:true}); xl+=9; });
_ficheTexte(lg, xl, M+18, "arpège", 3, {fill:"#5b6270"}); xl+=16;
_ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:FICHE_BLEU, stroke:FICHE_OR, "stroke-width":0.6}, lg); _ficheTexte(lg, xl+3.8, M+18, "tonique", 3, {fill:"#5b6270"}); xl+=18;
_ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:"#7a3fd9"}, lg); _ficheTexte(lg, xl+3.8, M+18, "la note du mode", 3, {fill:"#5b6270"});
_ficheEl("line",{x1:M, y1:M+21+Ly, x2:W-M, y2:M+21+Ly, stroke:"#d5d9df", "stroke-width":0.3}, svg);
y=M+28+Ly; pages.push(svg); };''')

# l'écran : un en-tête avec le nom, avant les rangées
rep('''t.textContent="📋 "+gr.name.split(" — ")[0]+" · accord, arpège, gamme";''','''t.textContent="📋 Fiche · accord, arpège, gamme";''')
rep('''const aide=document.createElement("div"); aide.className="sf-aide"; aide.textContent="Tourne le téléphone : les trois côte à côte."; ov.appendChild(aide);''',
'''{ const E=_sfEntete(gr), en=document.createElement("div"); en.className="sf-entete";   // v1736 : de quelle progression il s'agit
const t1=document.createElement("div"); t1.className="sf-nom"; t1.textContent=E.titre; en.appendChild(t1);
if(E.sous){ const t2=document.createElement("div"); t2.className="sf-sous"; t2.textContent=E.sous; en.appendChild(t2); }
if(E.info){ const t3=document.createElement("div"); t3.className="sf-info"; t3.textContent=E.info; en.appendChild(t3); }
const t4=document.createElement("div"); t4.className="sf-grille"; t4.textContent=E.grille; en.appendChild(t4); ov.appendChild(en); }
const aide=document.createElement("div"); aide.className="sf-aide"; aide.textContent="Tourne le téléphone : les trois côte à côte."; ov.appendChild(aide);''')
rep('''#grilleFiche .sf-aide{font-size:.82rem;color:var(--text-dim);margin:2px 2px 0;}''',
'''#grilleFiche .sf-aide{font-size:.82rem;color:var(--text-dim);margin:2px 2px 0;}
#grilleFiche .sf-entete{margin:6px 2px 10px;padding:10px 12px;border-radius:8px;background:#1b1f27;border:1px solid #2c323d;}   /* v1736 */
#grilleFiche .sf-nom{font-size:1.25rem;font-weight:700;color:var(--text);line-height:1.25;}
#grilleFiche .sf-sous{font-size:.98rem;color:var(--text);opacity:.85;margin-top:3px;line-height:1.3;}
#grilleFiche .sf-info{font-size:.82rem;color:var(--text-dim);margin-top:4px;}
#grilleFiche .sf-grille{font-size:.9rem;color:var(--text);margin-top:6px;line-height:1.35;}''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
