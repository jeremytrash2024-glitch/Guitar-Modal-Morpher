import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1747 — Magic : la position choisie dans le panneau des drops reste sur la carte quand on le referme
#   (Jérémy : « choisir une position d'accord et après revenir en vue où je vois bien »).
#   Seulement si on a touché le panneau ; la carte joue, ajoute et montre cette position ; ↺ revient au doigté de départ.
rep('>v1746 · 20/12</div>','>v1747 · 20/12</div>')
rep('''const cur=drops[inv];
const navRow=document.createElement("div");''','''const cur=drops[inv];
panel._cur={voicing:cur.voicing, tun};   // v1747 : la position montrée, reprise par la carte à la fermeture
const navRow=document.createElement("div");''')
rep('''render();
panel._redraw=render;   // permet de réétiqueter sans reconstruire''','''render();
panel.addEventListener("click",()=>{ panel._choisi=true; }, true);   // v1747 : on a touché le panneau
panel._redraw=render;   // permet de réétiqueter sans reconstruire''')
rep('''const voicing=chordVoicing(ch, bassSemi);
if(voicing){
const rootString=voicing.findIndex(v=>v.fret!==null); // 1ère corde utilisée = la plus grave = la basse
diagWrap.appendChild(buildChordDiagramSVG(voicing,{rootString}));''','''const voicing0=chordVoicing(ch, bassSemi);
let voicing=voicing0;   // v1747 : peut devenir la position choisie dans le panneau des drops
if(voicing){
const rootString=voicing.findIndex(v=>v.fret!==null); // 1ère corde utilisée = la plus grave = la basse
diagWrap.appendChild(buildChordDiagramSVG(voicing,{rootString}));''')
rep('''chev.addEventListener("click",(e)=>{
e.stopPropagation();
const open=dropPanel.style.display==="none";
if(open && _magicDropPaysage()) _magicDropFermer(card);   // v1746 : en paysage, un seul panneau ouvert
dropPanel.style.display=open?"block":"none";''','''const depart=document.createElement("button");   // v1747 : revenir au doigté de départ
depart.className="mg-depart"; depart.textContent="↺"; depart.title="Revenir au doigté de départ";
depart.style.cssText="display:none;background:none;border:none;color:var(--accent);font-size:.9rem;cursor:pointer;padding:2px 8px;margin-top:2px;opacity:.75;";
const montrer=(v)=>{ voicing=v; diagWrap.innerHTML="";
  if(v) diagWrap.appendChild(buildChordDiagramSVG(v,{rootString:v.findIndex(x=>x.fret!==null)}));
  depart.style.display=(v===voicing0)?"none":"inline-block"; };
card._mgGarder=()=>{ if(dropPanel._choisi && dropPanel._cur){ montrer(dropPanel._cur.voicing); } dropPanel._choisi=false; };
depart.addEventListener("click",(e)=>{ e.stopPropagation(); montrer(voicing0); });
chev.addEventListener("click",(e)=>{
e.stopPropagation();
const open=dropPanel.style.display==="none";
if(open && _magicDropPaysage()) _magicDropFermer(card);   // v1746 : en paysage, un seul panneau ouvert
if(!open) card._mgGarder();   // v1747 : la position choisie reste sur la carte
dropPanel.style.display=open?"block":"none";''')
rep('''card.classList.toggle("mg-drop-ouvert", open);
if(open && !dropPanel.dataset.built){ _magicBuildDropSelector(dropPanel, ch); dropPanel.dataset.built="1"; }
});
card.appendChild(chev);
card.appendChild(dropPanel);''','''card.classList.toggle("mg-drop-ouvert", open);
if(open && !dropPanel.dataset.built){ _magicBuildDropSelector(dropPanel, ch); dropPanel.dataset.built="1"; }
});
const ligne=document.createElement("div"); ligne.className="mg-chev-ligne";   // v1747 : ▽ et ↺ côte à côte
ligne.style.cssText="display:flex;justify-content:center;align-items:center;gap:4px;";
ligne.appendChild(chev); ligne.appendChild(depart);
card.appendChild(ligne);
card.appendChild(dropPanel);''')
# le panneau n'est plus enfant direct de la carte pour la flèche : on suit la nouvelle structure
rep('''  const pn=c.querySelector(":scope > .magic-drop-panel"), cv=c.querySelector(":scope > .magic-drop-chev");
  if(pn) pn.style.display="none";''','''  const pn=c.querySelector(":scope > .magic-drop-panel"), cv=c.querySelector(".magic-drop-chev");
  if(pn && pn.style.display!=="none" && c._mgGarder) c._mgGarder();   // v1747
  if(pn) pn.style.display="none";''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
