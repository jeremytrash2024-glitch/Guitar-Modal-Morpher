# python3 outils/patch1888.py [base v1887] — v1888 : la fiche 📋 a deux vues, « Arpège et gamme » et « ⚡ Rafales » (maquette acceptée par Jérémy : « cette fois c'est bien »)
# Une rangée par accord : son diagramme, la rafale de ses réglages sur un manche aux vraies proportions, la suite et l'arrivée à droite.
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# 1. la matière : la rafale de l'accord i, sans toucher à celle qui est affichée
rep("window._rafG={repere,","""/* fiche ⚡ : toutes les rafales de la grille, dans l'ordre, avec les réglages du moment ; rien ne bouge à l'écran */
function toutes(gr){ const f=fenPrec, R=[]; fenPrec=5; try{ gr.chords.forEach((c,i)=>{ let x=null; try{ x=construire(gr,i); }catch(e){} R.push(x); }); }finally{ fenPrec=f; } return R; }
window._rafG={toutes, repere,""")
# 2. les pages
rep("function _sfNomFichier(gr){","""/* v1888 — Fiche ⚡ Rafales : une rangée par accord — son diagramme (une seule fois), sa rafale sur le manche, et le nom de l'accord où elle tombe. */
const SF_VERT="#1f9d55", SF_JAUNE="#ffd23f";
function _sfRafReglages(){ const R=(window._raf && _raf.etat)||{}, d=x=>(!x || x==="auto") ? null : x, m=R.matiere;
const A=[m==="gamme"?"gamme":m==="triade"?"arpège triade":"arpège 7e", ([3,5,7][(+R.palier||1)-1]||3)+" notes", R.sens===-1?"elle descend":"elle monte"];
if(d(R.depart)) A.push("part de "+(R.depart==="R"?"la fondamentale":"la "+R.depart)); if(d(R.bati) && R.bati!=="R") A.push("bâtie sur la "+R.bati); return A.join("  ·  "); }
function _sfRafRangees(gr){ const vus=new Set(), L=gr.chords.length; if(!window._rafG) return [];
return _rafG.toutes(gr).map((r,i)=>r?{r, a:gr.chords[i], b:gr.chords[(i+1)%L]}:null).filter(x=>{ if(!x) return false; const k=[x.a.name,x.a.voicing,x.b.name,x.b.voicing,x.r.midis].join("|"); if(vus.has(k)) return false; vus.add(k); return true; }); }
function _sfRafDiag(par, c, x, y, w, h){ const q=_sfAcc(c)||{root:0,iv:[0]}, nom=_accFr(c.name), g=_ficheEl("g",{class:"sf-accord"},par); g.dataset.nom=c.name;
_ficheTexte(g, x+w/2, y, nom, Math.min(4, w/(nom.length*0.58)), {ancre:"middle", gras:true}); _ficheDiag(g, x, y+1.5, w, h, c.voicing?_grVoicing(c.voicing):null, q.root, _sfTun(), {semis:q.iv, chiffres:true, gros:true, taille:2.8, fond:"#f7f2e6", gauche:0.2}); }
/* Proportions d'un vrai manche vers la case 10 : une case = 2,2 écarts de cordes, et les cases rétrécissent en montant (2^(-1/12)). Jamais étiré pour remplir la page. */
function _sfRafManche(par, r, x, y, w){
const tun=_sfTun(), N=r.notes, F=N.map(n=>n.fret); let f0=Math.min(...F), n=Math.max(...F)-f0+1; while(n<5){ if(f0>1 && n%2===1) f0--; n++; }
const rh=Math.min(6.4,(w-7)/(n*2.2)), q=Math.pow(2,-1/12), L=[0]; for(let i=0;i<n;i++) L.push(L[i]+Math.pow(q,i)); const ech=n*2.2*rh/L[n];
const x0=x+7, bx=i=>x0+L[i]*ech, larg=L[n]*ech, mil=i=>(bx(i)+bx(i+1))/2, cx=o=>mil(o.fret-f0), cy=c=>y+(5-c)*rh, g=_ficheEl("g",{class:"sf-raf"},par);
_ficheEl("rect",{x:x0,y:y-rh*0.45,width:larg,height:rh*5.9,fill:"#f7f2e6"},g);
for(let i=0;i<=n;i++) _ficheEl("line",{x1:bx(i),y1:y-rh*0.45,x2:bx(i),y2:y+5.45*rh,stroke:(i===0&&f0===1)?FICHE_ENCRE:"#a7adb8","stroke-width":(i===0&&f0===1)?1.2:0.6},g).classList.add("sf-frette");
for(let c=0;c<6;c++){ _ficheEl("line",{x1:x0,y1:cy(c),x2:x0+larg,y2:cy(c),stroke:"#5f6673","stroke-width":0.6-c*0.08},g).classList.add("sf-corde"); _ficheTexte(g,x+3,cy(c)+1,_paireFr(NOTES[((tun[c]%12)+12)%12]),2.6,{ancre:"middle",fill:"#5b6270"}); }
for(let i=0;i<n;i++) _ficheTexte(g,mil(i),y+5*rh+6.7,String(f0+i),3,[3,5,7,9,12,15].includes(f0+i)?{ancre:"middle",gras:true}:{ancre:"middle",fill:"#8b919c"}).classList.add("sf-case");
_ficheEl("polyline",{points:N.map(o=>cx(o)+","+cy(o.corde)).join(" "),fill:"none",stroke:"#8fb2ee","stroke-width":0.9,"stroke-linejoin":"round",class:"sf-raf-chemin"},g);
N.forEach((o,i)=>{ const p=_ficheEl("circle",{cx:cx(o),cy:cy(o.corde),r:2.85,fill:o.arr?SF_JAUNE:FICHE_BLEU,stroke:o.arr?"#8a6a00":o.dep?SF_VERT:"#ffffff","stroke-width":o.arr?0.4:o.dep?1.1:0.4},g); p.classList.add("sf-note"); p.dataset.midi=String(o.midi); p.dataset.lab=o.lab; p.dataset.arr=o.arr?"1":"0"; p.dataset.s=String(o.corde); p.dataset.f=String(o.fret);
_ficheTexte(g,cx(o),cy(o.corde)+0.95,o.lab,o.lab.length>3?2:o.lab.length>1?2.4:2.9,{ancre:"middle",gras:true,fill:o.arr?"#2a1d00":"#ffffff"}); }); return 7+larg; }
function _sfRafPages(gr){
const W=210, H=297, M=12, wD=34, hD=33, wM=W-2*M-wD-50, hR=50, pages=[], E=_sfEntete(gr); let svg=null, y=0;
const nouvelle=()=>{ svg=_ficheEl("svg",{xmlns:"http://www.w3.org/2000/svg",viewBox:`0 0 ${W} ${H}`,width:W+"mm",height:H+"mm",class:"fiche-page sfiche-page raf-page","data-orient":"portrait"}); _ficheEl("rect",{x:0,y:0,width:W,height:H,fill:"#ffffff"},svg);
const suite=pages.length>0; y=M+6; _ficheLignes(E.titre+(suite?" (suite)":""),W-2*M,suite?5:6.5,true).forEach(l=>{ _ficheTexte(svg,M,y,l,suite?5:6.5,{gras:true}).classList.add("sf-titre-page"); y+=suite?6:7.5; });
if(!suite){ if(E.sous) _ficheLignes(E.sous,W-2*M,4,false).forEach(l=>{ _ficheTexte(svg,M,y-1.5,l,4,{fill:"#3a404c"}).classList.add("sf-sous-page"); y+=5.2; });
if(E.info){ _ficheTexte(svg,M,y-1,E.info,3.2,{fill:"#5b6270"}).classList.add("sf-info-page"); y+=4.6; }
_ficheLignes(E.grille,W-2*M,3.3,false).forEach(l=>{ _ficheTexte(svg,M,y,l,3.3,{}).classList.add("sf-grille-page"); y+=4.6; }); y+=1.6;
_ficheTexte(svg,M,y,"Rafales : "+_sfRafReglages(),3.6,{gras:true}).classList.add("sf-raf-reglages"); y+=5;
_ficheTexte(svg,M,y,"En doubles croches, à la fin de l'accord : la note jaune tombe sur le 1 de l'accord suivant.",3.1,{fill:"#3a404c"}); y+=5.4;
let xl=M; [[FICHE_BLEU,SF_VERT,"départ"],[FICHE_BLEU,null,"degré sur l'accord"],[SF_JAUNE,"#8a6a00","arrivée, le nom de la note"]].forEach(([c,b,t])=>{ _ficheEl("circle",{cx:xl+1.8,cy:y-1,r:1.6,fill:c,stroke:b||c,"stroke-width":0.7},svg); _ficheTexte(svg,xl+4.6,y,t,3,{fill:"#5b6270"}); xl+=9+t.length*1.55; }); y+=3; }
_ficheEl("line",{x1:M,y1:y,x2:W-M,y2:y,stroke:"#d5d9df","stroke-width":0.3},svg); y+=5; pages.push(svg); };
nouvelle(); const R=_sfRafRangees(gr);
if(!R.length) _ficheTexte(svg,M,y+6,"Aucune rafale sur cette grille avec ces réglages.",4,{});
R.forEach(({r,a,b})=>{ if(y+hR>H-M+4) nouvelle(); const g=_ficheEl("g",{class:"sf-bloc sf-raf-bloc"},svg); g.dataset.titre=r.titre;
const hB=hR-4; _ficheEl("rect",{x:M,y,width:W-2*M,height:hB,rx:1.8,fill:"none",stroke:"#d5d9df","stroke-width":0.35},g);
_sfRafDiag(g,a,M+1.5,y+7,wD,hD); const pris=_sfRafManche(g,r,M+wD+5,y+5.2,wM);
const xT=M+wD+5+pris+6, wT=W-M-xT-2, arr=r.notes.find(o=>o.arr), D=r.notes.filter(o=>!o.arr).map(o=>o.lab); let yT=y+16;
_ficheLignes(D.join(" · "),wT,4.2,true).forEach(l=>{ _ficheTexte(g,xT,yT,l,4.2,{gras:true}).classList.add("sf-raf-suite"); yT+=6; });
if(arr){ yT+=1.5; _ficheTexte(g,xT,yT,"→ "+arr.lab,4.6,{gras:true,fill:"#8a6a00"}).classList.add("sf-raf-arr"); yT+=5.2; _ficheTexte(g,xT,yT,"sur "+_accFr(b.name),3.3,{fill:"#3a404c"}).classList.add("sf-raf-sur"); }
y+=hR; });
return pages; }
let _sfVue="arp";   // la fiche 📋 a deux vues : Arpège et gamme, ⚡ Rafales
function _sfNomFichier(gr){""")
rep('''t.textContent="📋 Fiche · accord, arpège, gamme";''','''t.textContent=_sfVue==="raf"?"📋 Fiche · rafales":"📋 Fiche · accord, arpège, gamme"; const faire=()=>_sfVue==="raf"?_sfRafPages(gr):_sfPages(gr);''')
rep('''()=>_pdfDePages(_sfPages(gr)), _sfNomFichier(gr)));
bar.appendChild(t);''','''()=>_pdfDePages(faire()), _sfVue==="raf"?_sfNomFichier(gr).replace("fiche-arpeges","fiche-rafales"):_sfNomFichier(gr)));
bar.appendChild(t);''')
rep('''const aide=document.createElement("div"); aide.className="sf-aide"; aide.textContent="Touche une page''','''const vues=document.createElement("div"); vues.className="sf-vues";
[["arp","Arpège et gamme"],["raf","⚡ Rafales"]].forEach(([k,n])=>{ const b=document.createElement("button"); b.className="sf-vue"+(_sfVue===k?" on":""); b.dataset.vue=k; b.textContent=n; b.setAttribute("aria-pressed",_sfVue===k?"true":"false"); b.addEventListener("click",()=>{ if(_sfVue===k) return; _sfVue=k; _sfOuvrir(gr); }); vues.appendChild(b); }); ov.appendChild(vues);
const aide=document.createElement("div"); aide.className="sf-aide"; aide.textContent="Touche une page''')
rep('_sfPages(gr).forEach(svg=>{ const ap','faire().forEach(svg=>{ const ap')
rep('#grilleFiche .sf-aide{','''#grilleFiche .sf-vues{display:flex;gap:8px;margin:2px 0 8px;} #grilleFiche .sf-vue{flex:1 1 0;min-width:0;min-height:44px;border:1px solid #33405e;border-radius:10px;background:#17191f;color:#c9d3e6;font:inherit;font-weight:600;padding:6px 4px;} #grilleFiche .sf-vue.on{background:#2f66dc;border-color:#2f66dc;color:#fff;}
#grilleFiche .sf-aide{''')
rep('>v1887 · 25/12</div>','>v1888 · 25/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
