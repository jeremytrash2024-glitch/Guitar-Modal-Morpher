import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1759 — plein écran (Jérémy, capture : « difficile de comprendre, c'est pas les bonnes notes »). Le titre disait Ionien,
# le manche montrait Diminuée (curseur resté à 98 après l'arpège) avec les notes d'Ionien en pointillés.
# Choix : en plein écran, le manche montre le mode seul — celui du titre — sans pointillés, sa note de couleur en violet.
rep('>v1758 · 21/12</div>','>v1759 · 21/12</div>')
rep('''const p=appState.morphProgress; // 0..100
''','''const p=appState.morphProgress; // 0..100
const _perfSeul=document.body.classList.contains("perf-on");   // v1759 : plein écran = le mode seul
if(_perfSeul && !(p<50 ? inS : inT)) continue;
''')
rep('''if((inS&&inT) || _magicSeul){''','''if((inS&&inT) || _magicSeul || _perfSeul){''')
rep('''if(_peutIsoler && inS===inT) g.setAttribute("opacity","0.16");''','''if(_peutIsoler && inS===inT && !_perfSeul) g.setAttribute("opacity","0.16");''')
# le titre et le manche disent le même mode en entrant (le curseur au-delà de 50 % montre déjà le 2e mode)
rep('''const ov=document.getElementById("perfOverlay");''','''if(!backingOn && c.length>1){ const j=appState.chainStep+(appState.morphProgress>=50?1:0); setPerfLink(j); }   // v1759
else renderFretboard();
const ov=document.getElementById("perfOverlay");''')
# les noms du vamp aussi à l'arrêt (plus de La dim7 empilé en tierces) ; pas de diagramme calculé
rep('''if(backingOn && _ebPlanCourant){ const P=_ebPlanCourant, n=P.length''','''if(appState.chain.length>1 && typeof _ebPlan==="function"){ const P=(backingOn && _ebPlanCourant) ? _ebPlanCourant : _ebPlan(appState.chain), n=P.length''')
# en plein écran, pas de glissade à la 4e mesure : le manche change de mode avec le titre
rep('''  if(j===3 && k<n-1){   // la 4e mesure : le manche glisse vers le mode suivant''','''  if(j===3 && k<n-1 && !perfActive){   // la 4e mesure : le manche glisse vers le mode suivant (pas en plein écran : il suit le titre)''')
rep('''if(boardHome) boardHome.appendChild(document.getElementById("board"));''','''if(boardHome) boardHome.appendChild(document.getElementById("board"));
try{ renderFretboard(); }catch(e){}   // v1759 : hors plein écran, le manche remontre les deux modes du passage''')
open(p,'w',encoding='utf-8').write(s); print("ok")
