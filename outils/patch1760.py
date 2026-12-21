import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1760 — plein écran (Jérémy : « maintenant j'ai que le drone sur les boutons play » ; « en plein écran, ça serait mieux un ⏸ »).
# Cause trouvée : hors de chez lui, les sons de l'accompagnement se chargent par le réseau ; le message « ⏳ Chargement des sons… »
# était posé sur la page, et un écran en plein écran ne montre que lui-même : rien ne s'affichait, seul le drone sonnait.
rep('>v1759 · 21/12</div>','>v1760 · 21/12</div>')
rep('''    document.body.appendChild(el); } }''','''    (document.fullscreenElement || document.body).appendChild(el); }   // v1760 : visible aussi en plein écran
  else if(document.fullscreenElement && el.parentElement!==document.fullscreenElement) document.fullscreenElement.appendChild(el); }''')
rep('''  ["backingBtn","perfBackingBtn"].forEach(id=>{ const btn=document.getElementById(id); if(btn) btn.innerHTML="&#9632; Stop"; });''',
'''  { const b1=document.getElementById("backingBtn"); if(b1) b1.innerHTML="&#9632; Stop"; const b2=document.getElementById("perfBackingBtn"); if(b2) b2.innerHTML="⏳"; }   // v1760 : en plein écran, ⏳ le temps des sons, puis ⏸''')
rep('''    _ebProchaine=audioCtx.currentTime+0.12; _ebPlanifier();''','''    { const b2=document.getElementById("perfBackingBtn"); if(b2) b2.innerHTML="⏸"; }
    _ebProchaine=audioCtx.currentTime+0.12; _ebPlanifier();''')
# les sons de l'accompagnement se chargent dès l'entrée en plein écran
rep('''function enterPerf(){
perfActive=true;''','''function enterPerf(){
perfActive=true;
try{ initAudio(); ["acier","claire"].forEach(id=>_guitEchPrepare(id)); _bassEchPrepare("fretlessReel"); const nid=_ebNappeId(); if(nid) _nappEchPrepare(nid); }catch(e){}   // v1760''')
open(p,'w',encoding='utf-8').write(s); print("ok")
