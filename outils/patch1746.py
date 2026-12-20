import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1746 — Magic en paysage (Jérémy : « difficile de voir les accords en paysage »).
#   Choix : panneaux des drops fermés par défaut en paysage, en ouvrir un referme les autres ;
#   boutons « Drop 2 / Drop 3 » (avant « D2 / D3 », traduits à tort en « Ré 2 / Ré 3 »).
#   Une carte au panneau ouvert, en paysage : le panneau prend la place du diagramme de la carte,
#   le diagramme du drop remplit ce qui reste (avant : diagramme de la carte réduit et drop coupé en bas).
rep('>v1745 · 20/12</div>','>v1746 · 20/12</div>')
rep('''body.in-app.grid-mode.pv-accords #chordGrid > .chord-card .deg-ghost{padding:0 !important;white-space:nowrap;}''',
'''body.in-app.grid-mode.pv-accords #chordGrid > .chord-card .deg-ghost{padding:0 !important;white-space:nowrap;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .chord-diagram-wrap,body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .fn{display:none !important;}   /* v1746 : le panneau des drops prend la place */
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel{flex:1 1 auto;min-height:0;margin-top:2px !important;padding:4px !important;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel{display:grid !important;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:auto auto auto minmax(0,1fr);column-gap:4px;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel > *{grid-column:1 / -1;margin-bottom:3px !important;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel > .mg-dr-nav{grid-column:1;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel > .mg-dr-aj{grid-column:2;grid-row:3;align-self:center;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel > .mg-dr-aj button{white-space:nowrap;padding:2px 2px !important;font-size:.62rem !important;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel > .mg-dr-nav{gap:2px !important;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel > .mg-dr-nav > button{padding:2px 4px !important;}
body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel > svg{min-height:0;height:100% !important;width:auto !important;max-width:100% !important;margin:0 auto !important;}''')
rep('''else ["drop2","drop3"].forEach(dt=>{
const b=document.createElement("button");
b.textContent=dt==="drop2"?"D2":"D3";''','''else ["drop2","drop3"].forEach(dt=>{
const b=document.createElement("button");
b.textContent=dt==="drop2"?"Drop 2":"Drop 3";
b.setAttribute("data-nofr","");   // v1746 : « D2 » était traduit en « Ré 2 »''')
rep('''chev.addEventListener("click",(e)=>{
e.stopPropagation();
const open=dropPanel.style.display==="none";
dropPanel.style.display=open?"block":"none";
chev.textContent=open?"△":"▽";
if(open && !dropPanel.dataset.built){ _magicBuildDropSelector(dropPanel, ch); dropPanel.dataset.built="1"; }
});''','''chev.addEventListener("click",(e)=>{
e.stopPropagation();
const open=dropPanel.style.display==="none";
if(open && _magicDropPaysage()) _magicDropFermer(card);   // v1746 : en paysage, un seul panneau ouvert
dropPanel.style.display=open?"block":"none";
chev.textContent=open?"△":"▽";
card.classList.toggle("mg-drop-ouvert", open);
if(open && !dropPanel.dataset.built){ _magicBuildDropSelector(dropPanel, ch); dropPanel.dataset.built="1"; }
});''')
rep('''function _magicFlashAdd(card, n){''','''// v1746 : Magic en paysage — panneaux des drops fermés en arrivant, un seul ouvert à la fois
function _magicDropPaysage(){ return document.body.classList.contains("pv-accords") && _paysageActif(); }
function _magicDropFermer(sauf){
document.querySelectorAll("#chordGrid .chord-card").forEach(c=>{ if(c===sauf) return;
  const pn=c.querySelector(":scope > .magic-drop-panel"), cv=c.querySelector(":scope > .magic-drop-chev");
  if(pn) pn.style.display="none"; if(cv) cv.textContent="▽"; c.classList.remove("mg-drop-ouvert"); });
}
function _magicFlashAdd(card, n){''')
rep('''if(acc){
const a=document.getElementById("accChords"); if(a) a.open=true;''','''if(acc){
if(_paysageActif()) _magicDropFermer(null);   // v1746 : en paysage, Magic s'ouvre panneaux fermés
const a=document.getElementById("accChords"); if(a) a.open=true;''')
rep('''if(savedOpen===null) savedOpen=acc.open;  // mémorise une seule fois à l'entrée
acc.open=true;                            // déplie pour montrer les diagrammes''','''if(savedOpen===null) savedOpen=acc.open;  // mémorise une seule fois à l'entrée
acc.open=true;                            // déplie pour montrer les diagrammes
try{ _magicDropFermer(null); }catch(e){}  // v1746 : en tournant le téléphone, Magic arrive panneaux fermés''')
rep('''const navRow=document.createElement("div");
navRow.style.cssText=''','''const navRow=document.createElement("div");
navRow.className="mg-dr-nav";   // v1746
navRow.style.cssText=''')
rep('''const addRow=document.createElement("div");
addRow.style.cssText=''','''const addRow=document.createElement("div");
addRow.className="mg-dr-aj";   // v1746 : en paysage, à droite de ‹ basse ›
addRow.style.cssText=''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
