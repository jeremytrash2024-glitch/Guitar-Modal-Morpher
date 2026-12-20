import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1733 — fiche « accord · arpège · gamme » côte à côte (Jérémy : « des fiches imparables, par exemple So What avec
#   accords, arpèges et gammes correspondantes côte à côte »). Choix : écran + PDF ; So What d'abord (champ de grille
#   ficheArp) ; un même cadre de 5 cases pour les trois ; les accords qui partagent arpège et gamme sur une seule rangée.

rep('>v1732 · 20/12</div>','>v1733 · 20/12</div>')

# la grille So What porte le champ ficheArp
rep('{id:"fus-quartes-sowhat", root:"D", scale:"D:1", feel:"droit",',
    '{id:"fus-quartes-sowhat", ficheArp:true, root:"D", scale:"D:1", feel:"droit",')

# le bouton 📋 à côté du 🖨️
rep('''rangee.appendChild(playBtn); rangee.appendChild(stopBtn); rangee.appendChild(ficheBtn);''',
'''rangee.appendChild(playBtn); rangee.appendChild(stopBtn); rangee.appendChild(ficheBtn);
if(gr.ficheArp){ const sfBtn=document.createElement("button");   // v1733 : fiche accord · arpège · gamme
sfBtn.className="pill-btn"; sfBtn.id="gridFicheArpBtn"; sfBtn.style.cssText="flex:0 0 auto;padding-left:12px;padding-right:12px;font-size:1rem;";
sfBtn.innerHTML="📋 Fiche"; sfBtn.title="Accord, arpège et gamme côte à côte"; sfBtn.addEventListener("click",()=>_sfOuvrir(gr));
rangee.appendChild(sfBtn); }''')

# styles de l'écran
rep('''#grilleFiche .fiche-apercu svg{display:block;width:100%;height:auto;}''',
'''#grilleFiche .fiche-apercu svg{display:block;width:100%;height:auto;}
#grilleFiche .sf-bloc{margin-top:16px;}   /* v1733 : fiche accord · arpège · gamme */
#grilleFiche .sf-titre{font-weight:700;color:var(--text);font-size:1.02rem;margin:2px 2px 8px;line-height:1.3;}
#grilleFiche .sf-cols{display:grid;grid-template-columns:1fr;gap:8px;}
#grilleFiche .sf-cel{background:#fff;border-radius:6px;overflow:hidden;box-shadow:0 2px 10px #0008;}
#grilleFiche .sf-cel svg{display:block;width:100%;height:auto;}
#grilleFiche .sf-cel-acc{justify-self:center;width:64%;}
#grilleFiche .sf-aide{font-size:.82rem;color:var(--text-dim);margin:2px 2px 0;}
@media (orientation:landscape){ #grilleFiche .sf-cols{grid-template-columns:52fr 64fr 64fr;align-items:start;} #grilleFiche .sf-cel-acc{width:auto;justify-self:stretch;} #grilleFiche .sf-aide{display:none;} }''')

JS = r'''
/* v1733 — Fiche « accord · arpège · gamme » côte à côte (Jérémy), sur les grilles qui ont ficheArp (So What d'abord).
   Une rangée par groupe d'accords qui partagent arpège (arpJoue) et gamme ; les trois dans le même cadre de cases.
   Écran : en portrait l'arpège au-dessus de la gamme, cases alignées ; en paysage et sur le PDF, les trois côte à côte. */
const SF_W_ACC=52, SF_W_MAN=64, SF_GAP=3, SF_H_ACC=60;
function _sfTun(){ return [...INSTRUMENTS[appState.instrument].tunings].reverse(); }   // grave → aigu, comme les voicings
function _sfGroupes(gr){
const G=[];
gr.chords.forEach(c=>{ const sc=c.scale||gr.scale, arp=c.arpJoue||c.name, cle=arp+"|"+(sc?sc.root+":"+sc.family+":"+sc.idx:"");
let g=G.length ? G[G.length-1] : null;
if(!g || g.cle!==cle){ g={cle, arp, sc, accords:[]}; G.push(g); }
if(!g.accords.some(a=>a.name===c.name && a.voicing===c.voicing)) g.accords.push(c); });
const vus=new Set();   // un groupe qui revient (2e passage) n'est montré qu'une fois
return G.filter(g=>{ const k=g.cle+"#"+g.accords.map(a=>a.name+"="+a.voicing).join(","); if(vus.has(k)) return false; vus.add(k); return true; }); }
function _sfCadre(accords){
const F=[]; accords.forEach(a=>_grVoicing(a.voicing).forEach(v=>{ if(v.fret>0) F.push(v.fret); }));
if(!F.length) return {f0:1, n:5};
const f0=Math.min(...F), f1=Math.max(...F); return {f0, n:Math.max(5, f1-f0+1)}; }
function _sfDegSur(semi, iv){   // le degré d'une note de l'arpège, lu sur l'accord joué (b7, 9, 11, 13…)
const S=new Set((iv||[]).map(x=>((x%12)+12)%12)), a7=S.has(10)||S.has(11), a5=S.has(7), maj3=S.has(4)&&!S.has(3);
return {0:"R",1:"b9",2:"9",3:maj3?"#9":"b3",4:"3",5:"11",6:a5?"#11":"b5",7:"5",8:a5?"b13":"#5",9:a7?"13":"6",10:"b7",11:"7"}[((semi%12)+12)%12]; }
function _sfMode(sc){ try{ return SCALES[sc.family].modes[sc.idx]; }catch(e){ return null; } }
function _sfLignes(g){   // les légendes sous l'arpège et sous la gamme (pour connaître la hauteur avant de dessiner)
const p=kvParseChord(g.arp)||{root:0, iv:[0,4,7]}, rn=NOTES[p.root], ivA=p.iv.map(x=>((x%12)+12)%12);
const arp=[ivA.map(x=>_paireNom(p.root+x, rn, null)).join(" · ")];
g.accords.forEach(a=>{ const q=kvParseChord(a.name); if(!q) return;
arp.push("sur "+_accFr(a.name)+" : "+ivA.map(x=>_sfDegSur(p.root+x-q.root, q.iv)).join(" · ")); });
const m=_sfMode(g.sc), gam=[];
if(m){ gam.push(m.formula.map(x=>_paireNom(NOTES.indexOf(g.sc.root)+x, g.sc.root, m.formula)).join(" · "));
const car=_caracSemis(m.formula)||[];
if(car.length) gam.push("la note du mode : "+car.map(x=>_degLabelFromScale(x,m)+" ("+_paireNom(NOTES.indexOf(g.sc.root)+x, g.sc.root, m.formula)+")").join(", ")+", en violet"); }
return {arp, gam, p, m}; }
function _sfHauteur(g){ const L=_sfLignes(g); return 56+Math.max(L.arp.length, L.gam.length, 1)*4.4; }
function _sfSvg(w, h, cls){ const v=_ficheEl("svg",{xmlns:"http://www.w3.org/2000/svg", viewBox:`0 0 ${w} ${h}`, class:cls}); _ficheEl("rect",{x:0,y:0,width:w,height:h,fill:"#ffffff"}, v); return v; }
/* Un manche de n cases (cordes horizontales, Mi aigu en haut), pastilles = notes. */
function _sfManche(titre, sous, cad, notes, lignes, h, cls){
const W=SF_W_MAN, svg=_sfSvg(W, h, "sf-manche "+(cls||"")), tun=_sfTun(), nS=tun.length, rh=6.2, x0=7.5, fw=(W-x0-2)/cad.n, yH=13;
const cy=s=>yH+(nS-1-s)*rh, cx=f=>x0+(f-cad.f0+0.5)*fw;
_ficheTexte(svg, 3, 5.2, titre, 3.6, {gras:true}).classList.add("sf-titre-cel");
if(sous) _ficheTexte(svg, 3, 9.4, sous, 2.7, {fill:"#5b6270"});
for(let i=0;i<=cad.n;i++) _ficheEl("line",{x1:x0+i*fw, y1:yH-rh/2, x2:x0+i*fw, y2:cy(0)+rh/2, stroke:(i===0&&cad.f0===1)?FICHE_ENCRE:"#c9cdd4", "stroke-width":(i===0&&cad.f0===1)?0.9:0.3}, svg);
for(let st=0;st<nS;st++){ _ficheEl("line",{x1:x0, y1:cy(st), x2:x0+cad.n*fw, y2:cy(st), stroke:"#8b919c", "stroke-width":0.2+(nS-1-st)*0.05}, svg);
_ficheTexte(svg, 3.6, cy(st)+0.9, _paireFr(NOTES[((tun[st]%12)+12)%12]), 2.4, {ancre:"middle", fill:"#5b6270"}); }
for(let i=0;i<cad.n;i++) _ficheTexte(svg, x0+(i+0.5)*fw, cy(0)+rh/2+3.6, String(cad.f0+i), 2.5, {ancre:"middle", fill:"#5b6270"}).classList.add("sf-case");
notes.forEach(n=>{ const c=_ficheEl("circle",{cx:cx(n.f), cy:cy(n.s), r:2.55, fill:n.fill, stroke:n.stroke||"none", "stroke-width":n.stroke?0.9:0}, svg);
c.classList.add("sf-note"); c.dataset.s=String(n.s); c.dataset.f=String(n.f); c.dataset.pc=String(n.pc); c.dataset.lab=n.lab;
_ficheTexte(svg, cx(n.f), cy(n.s)+0.9, n.lab, n.lab.length>1?2.1:2.5, {ancre:"middle", fill:n.txt||"#ffffff", gras:true}); });
lignes.forEach((t,i)=>_ficheTexte(svg, 3, 58+i*4.4, t, i===0?3:2.8, {fill:i===0?FICHE_ENCRE:"#5b6270", gras:i===0}).classList.add("sf-ligne"));
return svg; }
function _sfCelArp(g, cad, h){
const L=_sfLignes(g), p=L.p, tun=_sfTun(), ivA=p.iv.map(x=>((x%12)+12)%12), N=[];
for(let st=0;st<tun.length;st++) for(let f=cad.f0;f<cad.f0+cad.n;f++){ const pc=((tun[st]+f)%12+12)%12, iv=(pc-p.root+12)%12; if(!ivA.includes(iv)) continue;
const r=_ficheRole(iv, ivA); N.push({s:st, f, pc, lab:r.lab, fill:r.coul}); }
return _sfManche("L'arpège : "+_accFr(g.arp), "les mêmes cases que l'accord", cad, N, L.arp, h, "sf-arp"); }
function _sfCelGamme(g, cad, h){
const L=_sfLignes(g), m=L.m, tun=_sfTun(), N=[]; if(!m) return _sfManche("La gamme", "", cad, [], [], h, "sf-gamme");
const ton=NOTES.indexOf(g.sc.root), F=new Set(m.formula), car=new Set(_caracSemis(m.formula)||[]);
for(let st=0;st<tun.length;st++) for(let f=cad.f0;f<cad.f0+cad.n;f++){ const pc=((tun[st]+f)%12+12)%12, semi=(pc-ton+12)%12; if(!F.has(semi)) continue;
N.push({s:st, f, pc, lab:semi===0?"1":_degLabelFromScale(semi, m), fill:car.has(semi)?"#7a3fd9":FICHE_BLEU, stroke:semi===0?FICHE_OR:null}); }
return _sfManche("La gamme : "+_grNomGamme(g.sc), "le mode de ces accords", cad, N, L.gam, h, "sf-gamme"); }
function _sfCelAccords(g, cad, h){
const W=SF_W_ACC, svg=_sfSvg(W, SF_H_ACC, "sf-accords"), tun=_sfTun(), k=g.accords.length, cw=(W-2)/k, dw=Math.min(24, cw-1);
_ficheTexte(svg, 3, 5.2, k>1?"Les accords":"L'accord", 3.6, {gras:true}).classList.add("sf-titre-cel");
_ficheTexte(svg, 3, 9.4, "cases "+cad.f0+" à "+(cad.f0+cad.n-1), 2.7, {fill:"#5b6270"});
g.accords.forEach((a,i)=>{ const x=1+i*cw, q=kvParseChord(a.name)||{root:0, iv:[0]}, nom=_accFr(a.name);
const ca=_ficheEl("g",{class:"sf-accord"}, svg); ca.dataset.nom=a.name; ca.dataset.voicing=a.voicing||"";
_ficheTexte(ca, x+cw/2, 15.5, nom, Math.min(3.4, (cw-1)/(nom.length*0.6)), {ancre:"middle", gras:true});
const V=a.voicing ? _grVoicing(a.voicing) : null, I=V ? V.map((v,i)=>v.fret!=null ? i : -1).filter(i=>i>=0) : [], i0=I.length ? I[0] : 0, i1=I.length ? I[I.length-1] : tun.length-1;   // seulement les cordes jouées : des pastilles plus grosses
_ficheDiag(ca, x+(cw-dw)/2, 17, dw, 41, V ? V.slice(i0, i1+1) : null, q.root, tun.slice(i0, i1+1), {semis:q.iv, chiffres:true, gros:true, taille:3, fond:"#f7f2e6", gauche:0.22}); });
return svg; }
function _sfBloc(g){   // les trois cellules d'un groupe, même hauteur, même cadre
const cad=_sfCadre(g.accords), h=_sfHauteur(g);
return {titre:g.accords.map(a=>_accFr(a.name)).join(" · ")+"  →  "+_accFr(g.arp)+"  →  "+_grNomGamme(g.sc), cad, h,
cels:[_sfCelAccords(g, cad, h), _sfCelArp(g, cad, h), _sfCelGamme(g, cad, h)]}; }
/* Le PDF : A4 portrait, une rangée par groupe, les trois côte à côte. */
function _sfPages(gr){
const W=210, H=297, M=12, pages=[]; let svg=null, y=0;
const nouvelle=()=>{ svg=_ficheEl("svg",{xmlns:"http://www.w3.org/2000/svg", viewBox:`0 0 ${W} ${H}`, width:W+"mm", height:H+"mm", class:"fiche-page sfiche-page", "data-orient":"portrait"});
_ficheEl("rect",{x:0,y:0,width:W,height:H,fill:"#ffffff"}, svg);
_ficheTexte(svg, M, M+6, gr.name.split(" — ")[0], 6.5, {gras:true}).classList.add("sf-titre-page");
_ficheTexte(svg, M, M+12, "Accord · arpège · gamme, côte à côte — dans les mêmes cases", 3.4, {fill:"#5b6270"});
const lg=_ficheEl("g",{class:"sf-legende"}, svg); let xl=M;
[["1",FICHE_ROLES.un],["3",FICHE_ROLES.tierce],["5",FICHE_ROLES.quinte],["7",FICHE_ROLES.sept]].forEach(([t,c])=>{ _ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:c}, lg); _ficheTexte(lg, xl+3.8, M+18, t, 3, {fill:"#5b6270", gras:true}); xl+=9; });
_ficheTexte(lg, xl, M+18, "arpège", 3, {fill:"#5b6270"}); xl+=16;
_ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:FICHE_BLEU, stroke:FICHE_OR, "stroke-width":0.6}, lg); _ficheTexte(lg, xl+3.8, M+18, "tonique", 3, {fill:"#5b6270"}); xl+=18;
_ficheEl("circle",{cx:xl+1.5, cy:M+17, r:1.5, fill:"#7a3fd9"}, lg); _ficheTexte(lg, xl+3.8, M+18, "la note du mode", 3, {fill:"#5b6270"});
_ficheEl("line",{x1:M, y1:M+21, x2:W-M, y2:M+21, stroke:"#d5d9df", "stroke-width":0.3}, svg);
y=M+28; pages.push(svg); };
nouvelle();
_sfGroupes(gr).forEach(g=>{ const b=_sfBloc(g);
if(y+8+b.h>H-M) nouvelle();
const blk=_ficheEl("g",{class:"sf-bloc-pdf"}, svg);
_ficheTexte(blk, M, y+3, b.titre, 4, {gras:true});
let x=M; b.cels.forEach((c,i)=>{ const w=i===0?SF_W_ACC:SF_W_MAN; c.setAttribute("x",x); c.setAttribute("y",y+6); c.setAttribute("width",w); c.setAttribute("height",i===0?SF_H_ACC:b.h); blk.appendChild(c);
_ficheEl("rect",{x, y:y+6, width:w, height:b.h, rx:1.5, fill:"none", stroke:"#d5d9df", "stroke-width":0.3}, blk); x+=w+SF_GAP; });
y+=6+b.h+9; });
return pages; }
function _sfNomFichier(gr){ return ("fiche arpeges "+gr.name.split(" — ")[0]).normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/#/g,"diese").replace(/[^A-Za-z0-9]+/g,"-").replace(/^-|-$/g,"").toLowerCase()+".pdf"; }
/* L'écran. */
function _sfOuvrir(gr){
let ov=document.getElementById("grilleFiche");
if(!ov){ ov=document.createElement("div"); ov.id="grilleFiche"; document.body.appendChild(ov); }
ov.innerHTML=""; ov.style.display="block"; ov.scrollTop=0; ov.dataset.vue="sf";
const bar=document.createElement("div"); bar.className="gfiche-barre";
const t=document.createElement("span"); t.className="gfiche-titre-barre"; t.textContent="📋 "+gr.name.split(" — ")[0]+" · accord, arpège, gamme";
const x=document.createElement("button"); x.className="pill-btn gfiche-fermer"; x.textContent="✕ Fermer"; x.addEventListener("click",()=>{ ov.style.display="none"; });
const pdf=document.createElement("button"); pdf.className="grid-toggle sf-pdf"; pdf.textContent="📄 PDF";
const info=document.createElement("div"); info.className="gfiche-info-pdf";
pdf.addEventListener("click",()=>_ficheEnregistrerPdf(pdf, info, ()=>_pdfDePages(_sfPages(gr)), _sfNomFichier(gr)));
bar.appendChild(t); bar.appendChild(x); bar.appendChild(pdf); bar.appendChild(info); ov.appendChild(bar);
const aide=document.createElement("div"); aide.className="sf-aide"; aide.textContent="Tourne le téléphone : les trois côte à côte."; ov.appendChild(aide);
_sfGroupes(gr).forEach(g=>{ const b=_sfBloc(g), d=document.createElement("div"); d.className="sf-bloc";
const h=document.createElement("div"); h.className="sf-titre"; h.textContent=b.titre; d.appendChild(h);
const cols=document.createElement("div"); cols.className="sf-cols";
b.cels.forEach((c,i)=>{ const cel=document.createElement("div"); cel.className="sf-cel "+["sf-cel-acc","sf-cel-arp","sf-cel-gam"][i]; cel.appendChild(c); cols.appendChild(cel); });
d.appendChild(cols); ov.appendChild(d); });
}
'''
rep('''function _ficheRendre(){
let box=document.getElementById("magicFiche");''', JS.strip('\n')+'''

function _ficheRendre(){
let box=document.getElementById("magicFiche");''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
