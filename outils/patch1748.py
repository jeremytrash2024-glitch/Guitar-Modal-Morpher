import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1748 — Magic en paysage : les boutons du panneau des drops sur deux rangées fines
#   (Jérémy : « les boutons prennent beaucoup de place » ; choix : D2 D3 | 3 2 1, puis ‹ basse › +).
rep('>v1747 · 20/12</div>','>v1748 · 20/12</div>')
L=s.split('\n')
i=[k for k,l in enumerate(L) if 'mg-drop-ouvert > .magic-drop-panel{display:grid !important;' in l]
if len(i)!=1: sys.exit('bloc css')
i=i[0]; assert '.mg-dr-nav > button{padding:2px 4px' in L[i+6]
P='body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel'
L[i:i+7]=[
P+'{display:grid !important;grid-template-columns:auto minmax(0,1fr) auto;grid-template-rows:auto auto minmax(0,1fr);grid-template-areas:"type jeu jeu" "nav nav aj" "diag diag diag";gap:3px 4px;}   /* v1748 : deux rangées fines */',
P+' > *{grid-column:1 / -1;margin:0 !important;}',
P+' > .mg-dr-type{grid-area:type;gap:2px !important;}',
P+' > .mg-dr-jeu{grid-area:jeu;gap:2px !important;}',
P+' > .mg-dr-nav{grid-area:nav;gap:2px !important;}',
P+' > .mg-dr-aj{grid-area:aj;align-self:center;}',
P+' > svg{grid-area:diag;}',
P+' > .mg-dr-type > button,'+P+' > .mg-dr-jeu > button{font-size:.6rem !important;padding:2px 4px !important;line-height:1.3;min-height:24px;flex:0 0 auto !important;min-width:1.5em !important;}',
P+' > .mg-dr-jeu > button{flex:1 1 0 !important;}',
P+' > .mg-dr-nav > button{padding:0 6px !important;font-size:.7rem;line-height:1.2;min-height:24px;}',
P+' > .mg-dr-nav > div{font-size:.6rem !important;}',
P+' > .mg-dr-aj button{white-space:nowrap;padding:0 8px !important;font-size:.9rem !important;min-height:24px;}',
P+' .mg-dl{display:none;}']
s='\n'.join(L)
rep('''panel.innerHTML="";
const switchRow=document.createElement("div");''','''panel.innerHTML="";
const switchRow=document.createElement("div");
switchRow.className="mg-dr-type";   // v1748''')
rep('''b.textContent=dt==="drop2"?"Drop 2":"Drop 3";
b.setAttribute("data-nofr","");''','''b.innerHTML='D<span class="mg-dl">rop </span>'+(dt==="drop2"?"2":"3");   // v1748 : « D2 » en paysage ouvert
b.setAttribute("data-nofr","");''')
rep('''const setRow=document.createElement("div");
setRow.style.cssText=''','''const setRow=document.createElement("div");
setRow.className="mg-dr-jeu";   // v1748
setRow.style.cssText=''')
rep('''addBtn.textContent="+ ajouter";
addBtn.title=''','''addBtn.title=''')
rep('''addBtn=document.createElement("button");
addBtn.title=''','''addBtn=document.createElement("button");
addBtn.innerHTML='+<span class="mg-dl"> ajouter</span>';   // v1748 : « + » en paysage ouvert
addBtn.title=''')
rep('''addThis(); addBtn.textContent="✓ ajouté"; setTimeout(()=>{ addBtn.textContent="+ ajouter"; },700); }); }''','''addThis(); addBtn.innerHTML='✓<span class="mg-dl"> ajouté</span>'; setTimeout(()=>{ addBtn.innerHTML='+<span class="mg-dl"> ajouter</span>'; },700); }); }''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
