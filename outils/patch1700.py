#!/usr/bin/env python3
"""v1700 — réglages des Rafales directement sous l'interrupteur de la grille (Jérémy : « je ne trouve pas, je sais pas où aller »,
la carte Rafales est loin, en bas de l'accueil). Quand ⚡ Rafales est sur oui : trois boutons — matière (Gamme / Arpège triade / Arpège 7e),
palier (3, 5, 7 notes), sens (monte / descend) — qui règlent la même chose que la carte."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1699 · 17/12</div>', '>v1700 · 17/12</div>')
rep('''{ const br=mk("⚡ Rafales",()=>_gridRafOn,v=>{ _gridRafOn=v; if(v) _soloReset(); }); br.title="La guitare joue une rafale à la Chris Brooks en fin de chaque accord, qui tombe sur une note de l'accord suivant (palier et sens : carte Rafales)"; toggles.appendChild(br); }   // v1697''',
'''{ const br=mk("⚡ Rafales",()=>_gridRafOn,v=>{ _gridRafOn=v; if(v) _soloReset(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); }); br.title="La guitare joue une rafale à la Chris Brooks en fin de chaque accord, qui tombe sur une note de l'accord suivant"; toggles.appendChild(br);   // v1697
  // v1700 : les réglages de la carte Rafales, ici, visibles quand ⚡ Rafales est sur oui
  const RFo=()=>(window._raf && window._raf.etat) || {}, sauveRF=()=>{ try{ localStorage.setItem("gmmRF", JSON.stringify(RFo())); }catch(e){} };
  const MAT=[["gamme","⚡ Gamme"],["triade","⚡ Arpège triade"],["7e","⚡ Arpège 7e"]];
  const reg=(id, texte, clic)=>{ const b=document.createElement("button"); b.type="button"; b.className="grid-toggle rf-reglage"; b.id=id;
    const paint=()=>{ b.textContent=texte(); b.style.display=_gridRafOn?"":"none"; };
    b.addEventListener("click",()=>{ clic(); sauveRF(); paint(); }); paint(); _gridToggleSync.push({b, paint}); toggles.appendChild(b); };
  reg("rfgMat", ()=>(MAT.find(m=>m[0]===(RFo().matiere||"gamme"))||MAT[0])[1], ()=>{ const R=RFo(); const i=MAT.findIndex(m=>m[0]===(R.matiere||"gamme")); R.matiere=MAT[(i+1)%3][0]; });
  reg("rfgPal", ()=>"⚡ Palier "+(RFo().palier||1)+" · "+[3,5,7][(RFo().palier||1)-1]+" notes", ()=>{ const R=RFo(); R.palier=((R.palier||1)%3)+1; });
  reg("rfgSens", ()=>(RFo().sens||1)>0?"⚡ Elle monte ↗":"⚡ Elle descend ↘", ()=>{ const R=RFo(); R.sens=-(R.sens||1); }); }''')
rep('#rfPanel{width:100%;', '.grid-toggle.rf-reglage{border-color:#6b7cff;color:#c9d1ff;}\n#rfPanel{width:100%;')
open(F, 'w', encoding='utf-8').write(s); print('OK v1700')
