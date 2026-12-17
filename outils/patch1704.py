#!/usr/bin/env python3
"""v1704 — en portrait, le manche au-dessus de la grille se cadre sur 5 cases, en grand, comme l'outil Arpèges (Jérémy :
« la lisibilité est vraiment mieux » ; choix : il suit la rafale si ⚡ est allumé, sinon les cases où l'accord est joué).
En paysage, rien ne change (manche entier)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1703 · 17/12</div>', '>v1704 · 17/12</div>')
rep('''if(window._nt && window._nt.dessinerManche) window._nt.dessinerManche(); if(window._rafG) window._rafG.dessinerGrand();   // v1702''',
    '''if(window._nt && window._nt.dessinerManche) window._nt.dessinerManche(); if(window._rafG) window._rafG.dessinerGrand();   // v1702
try{ _boardZoom(); }catch(e){}   // v1704''')
rep('''function renderFretboard(){''', '''/* v1704 — en portrait, avec une grille : le manche cadré sur 5 cases (la rafale si ⚡ est allumé, sinon le doigté de l'accord en cours) */
function _boardZoomFenetre(){
 const g=(typeof _activeGrid!=="undefined" && _activeGrid) || null; if(!g || !Array.isArray(g.chords) || !g.chords.length) return null;
 let fr=[];
 const cur=(typeof _gridRafOn!=="undefined" && _gridRafOn && window._rafG) ? window._rafG.etat() : null;
 if(cur && cur.notes && cur.notes.length) fr=cur.notes.map(n=>n.fret);
 else { const i=(typeof _gridAudibleIdx==="number")?_gridAudibleIdx:0, ch=g.chords[((i%g.chords.length)+g.chords.length)%g.chords.length];
   try{ fr=_parseVoicing(ch.voicing||"").map(v=>v.fret).filter(f=>f!==null); }catch(e){ fr=[]; } }
 const pos=fr.filter(f=>f>0); if(!pos.length) return {a:1, n:5};
 const lo=Math.min(...pos), hi=Math.max(...pos), n=Math.max(5, hi-lo+1);
 let a=lo-Math.floor((n-(hi-lo+1))/2); const max=(typeof _gridNtOn!=="undefined" && _gridNtOn)?15:12; a=Math.max(1, Math.min(a, max-n+1));
 return {a, n};
}
function _boardZoom(){
 const svg=document.getElementById("board"); if(!svg) return;
 const full=(svg.classList.contains("board-zoom") && svg.dataset.vbFull) ? svg.dataset.vbFull : svg.getAttribute("viewBox"); if(!full) return; svg.dataset.vbFull=full;   // recadrage sans redessin : on repart du manche entier
 let paysage=false; try{ paysage=window.matchMedia("(orientation: landscape)").matches; }catch(e){}
 const w=paysage ? null : _boardZoomFenetre(); if(!w){ if(svg.classList.contains("board-zoom")) svg.setAttribute("viewBox", full); svg.classList.remove("board-zoom"); svg.querySelectorAll(".bz-num").forEach(e=>e.remove()); return; }
 const [,,W,H]=full.split(/\\s+/).map(Number), boardX=46, fretW=50;
 const x0=(w.a===1) ? 0 : boardX+(w.a-1)*fretW-3, x1=boardX+(w.a-1+w.n)*fretW+3;
 const nomT=[...svg.querySelectorAll("text")].find(t=>t.getAttribute("fill")==="#f5c518" && +t.getAttribute("y")>H-60);   // le nom de l'arpège, sous le manche
 const H0=nomT ? H-44 : H, NS="http://www.w3.org/2000/svg";
 svg.querySelectorAll(".bz-num").forEach(e=>e.remove());
 for(let f=w.a; f<w.a+w.n; f++){ const t=document.createElementNS(NS,"text"); t.setAttribute("class","bz-num"); t.setAttribute("x", boardX+(f-0.5)*fretW); t.setAttribute("y", H0+12);
   t.setAttribute("text-anchor","middle"); t.setAttribute("font-size","15"); t.setAttribute("fill","#9aa0ab"); t.textContent=f; svg.appendChild(t); }   // numéros de case, comme l'outil Arpèges
 if(nomT){ const larg=x1-x0, txt=nomT.textContent||""; nomT.setAttribute("x", x0+larg/2); nomT.setAttribute("y", H0+44); nomT.setAttribute("font-size", Math.max(11, Math.min(22, larg/(txt.length*0.56)))); }
 svg.setAttribute("viewBox", `${x0} 0 ${x1-x0} ${H+(nomT?24:22)}`); svg.classList.add("board-zoom");
}
window._boardZoom=_boardZoom;
function renderFretboard(){''')
# la rafale qui s'affiche recadre le manche
rep('''     at(raf[0].beat-0.5, ()=>{ cur={notes}; dessinerPetit(); dessinerGrand(); });''',
    '''     at(raf[0].beat-0.5, ()=>{ cur={notes}; dessinerPetit(); dessinerGrand(); try{ if(window._boardZoom) window._boardZoom(); }catch(e){} });''')
rep('''body.in-app.grid-mode svg#board{height:calc(100dvh - 36px);''', '''body.in-app.grid-mode svg#board{height:calc(100dvh - 36px);''')
rep('#rfPanel.rf-onglet{', 'svg#board.board-zoom{min-width:0 !important;max-height:62vh;}\n#rfPanel.rf-onglet{')
open(F, 'w', encoding='utf-8').write(s); print('OK v1704')
