#!/usr/bin/env python3
"""v1681 — « Note en tête » : la forme jouée s'allume, mesure après mesure (demande de Jérémy : sur le grand manche ET
dans la carte d'accord). Interrupteur ON : le grand manche passe à 15 cases (une forme de 4 cases tient toujours
entre 1 et 15) et les formes de l'interrupteur sont prises entre les cases 1 et 15. À chaque mesure, les 4 notes de la
forme sont cerclées sur le manche (la note du haut en rose), et le diagramme de la carte de l'accord en cours devient
celui de la forme jouée, avec « 9 en tête ». À l'arrêt ou à OFF, tout redevient comme avant."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1680 · 16/12</div>', '>v1681 · 16/12</div>')
# 1) le grand manche : 15 cases quand l'interrupteur est ON (2e « const frets=12; » = renderFretboard)
i = s.index('function renderFretboard(){'); j = s.index('const frets=12;', i)
s = s[:j] + 'const frets=(typeof _gridNtOn!=="undefined" && _gridNtOn) ? 15 : 12;   // v1681 : Note en tête — une forme de 4 cases tient toujours entre 1 et 15' + s[j+len('const frets=12;'):]
A='svg.appendChild(el("circle",{cx:boardX+11.5*fretW,cy:midY+rowH*0.7,r:6,fill:"#565b6c",opacity:0.7}));'
i = s.index('function renderFretboard(){'); j = s.index(A, i)
s = s[:j+len(A)] + '\nif(frets>=15) svg.appendChild(el("circle",{cx:boardX+14.5*fretW,cy:midY,r:6,fill:"#565b6c",opacity:0.7}));   // v1681' + s[j+len(A):]
rep('if(typeof _leconDessiner==="function") _leconDessiner();   // v1635',
    'if(typeof _leconDessiner==="function") _leconDessiner();   // v1635\nif(window._nt && window._nt.dessinerManche) window._nt.dessinerManche();   // v1681 : la forme de « Note en tête »')
# 2) la mesure jouée s'affiche à son heure
rep('function _ntMesure(gr, chord, barIdx, voicingMidi){ if(!_gridNtOn || !window._nt) return voicingMidi; try{ const m=window._nt.pourAccord(chord, gr, barIdx); return m || voicingMidi; }catch(e){ return voicingMidi; } }',
    'function _ntMesure(gr, chord, barIdx, voicingMidi, t){ if(!_gridNtOn || !window._nt) return voicingMidi; try{ const f=window._nt.formeAccord(chord, gr, barIdx); if(!f) return voicingMidi;\n'
    '  if(typeof t==="number" && typeof audioCtx!=="undefined" && audioCtx){ const ms=Math.max(0,(t-audioCtx.currentTime)*1000); _gridPlayTimers.push(setTimeout(()=>{ if(_gridPlayOn && _gridNtOn) window._nt.montrer(chord, f); }, ms)); }   // v1681\n'
    '  return f.midis.slice(); }catch(e){ return voicingMidi; } }')
rep('_ntMesure(gr, chord, barIdx, voicingMidi), _gridGrooveName(chord, sig), barIdx, chord, g.beats,', '_ntMesure(gr, chord, barIdx, voicingMidi, t), _gridGrooveName(chord, sig), barIdx, chord, g.beats,')
rep('_ntMesure(gr, chord, barIdx, voicingMidi), _gridGrooveName(chord, sig), barIdx, chord, barBeats,', '_ntMesure(gr, chord, barIdx, voicingMidi, barStart), _gridGrooveName(chord, sig), barIdx, chord, barBeats,')
rep('if(window._nt && window._nt.grilleOk(gr)) toggles.appendChild(mk("Note en tête",()=>_gridNtOn,v=>{ _gridNtOn=v; }));   // v1680',
    'if(window._nt && window._nt.grilleOk(gr)) toggles.appendChild(mk("Note en tête",()=>_gridNtOn,v=>{ _gridNtOn=v; if(!v) window._nt.effacer(); if(typeof renderFretboard==="function") renderFretboard(); }));   // v1680 ; v1681 : manche 15 cases')
rep('function stopGridPlay(pause){\n', 'function stopGridPlay(pause){\ntry{ if(window._nt) window._nt.effacer(); }catch(e){}   // v1681\n')
# 3) le module : placement 1-15 pour l'interrupteur, montrer / effacer
rep('function placer(q, cordes, tonPc){', 'function placer(q, cordes, tonPc, lim){\n lim=lim||17;')
rep('if(Math.min(...f)>=1 && Math.max(...f)<=17){ t0=t; break; }', 'if(Math.min(...f)>=1 && Math.max(...f)<=lim){ t0=t; break; }')
rep(" return placer(Q.q, NT.cordes, Q.root).sort((x,y)=>x.haut-y.haut).map(a=>({...a, ok:!Q.g || a.midis.every(m=>Q.g.pcs.has(m%12))}));",
    " const D=(QUAL.find(x=>x.k===Q.q)||QUAL[0]);\n return placer(Q.q, NT.cordes, Q.root, 15).sort((x,y)=>x.haut-y.haut).map(a=>({...a, q:Q.q, root:Q.root, deg:D.deg[a.top], app:NOTES[Q.root]+D.app.slice(1), ok:!Q.g || a.midis.every(m=>Q.g.pcs.has(m%12))}));")
rep('''function pourAccord(chord, gr, barIdx){
 const A=formesToutes(chord, gr); if(!A || A.filter(a=>a.ok).length<2) return null;''', '''function formeAccord(chord, gr, barIdx){
 const A=formesToutes(chord, gr); if(!A || A.filter(a=>a.ok).length<2) return null;''')
rep(''' return A[i].midis.slice();
}''', ''' return A[i];
}
function pourAccord(chord, gr, barIdx){ const f=formeAccord(chord, gr, barIdx); return f ? f.midis.slice() : null; }
/* v1681 — la forme jouée s'allume : grand manche (4 notes cerclées, la note du haut en rose) et carte de l'accord */
let courant=null;
function effacer(){
 courant=null;
 document.querySelectorAll(".nt-forme").forEach(e=>e.remove());
 document.querySelectorAll("[data-nt-cache]").forEach(e=>{ e.style.display=e.dataset.ntCache; e.removeAttribute("data-nt-cache"); });
 const L=document.getElementById("ntLayer"); if(L) L.remove();
}
function dessinerManche(){
 const svg=document.getElementById("board"); if(!svg) return;
 const old=svg.querySelector("#ntLayer"); if(old) old.remove();
 if(!courant || typeof _gridNtOn==="undefined" || !_gridNtOn) return;
 const inst=(typeof INSTRUMENTS!=="undefined" && typeof appState!=="undefined") ? INSTRUMENTS[appState.instrument] : null; if(!inst || inst.tunings.length!==6) return;
 const NS="http://www.w3.org/2000/svg", openW=38, fretW=50, rowH=54, padTop=26, boardX=openW+8;
 const L=document.createElementNS(NS,"g"); L.id="ntLayer"; L.setAttribute("pointer-events","none");
 const f=courant.forme, cordes=f.voicing.map((v,i)=>v.fret===null?null:i).filter(i=>i!==null), haut=cordes[cordes.length-1];
 cordes.forEach(i=>{ const fr=f.voicing[i].fret, x=boardX+(fr-0.5)*fretW, y=padTop+(5-i)*rowH, top=(i===haut);
   const c=document.createElementNS(NS,"circle"); c.setAttribute("cx",x); c.setAttribute("cy",y); c.setAttribute("r",top?19:17);
   c.setAttribute("fill","none"); c.setAttribute("stroke",top?"#ff6fae":"#ffffff"); c.setAttribute("stroke-width",top?"5":"3"); c.setAttribute("class","nt-cercle"+(top?" nt-haut":"")); L.appendChild(c); });
 svg.appendChild(L);
}
function montrer(chord, forme){
 effacer(); courant={chord, forme};
 dessinerManche();
 const cc=(typeof _gridCarteDe==="function") ? _gridCarteDe(chord) : null; if(!cc) return;
 const orig=cc.querySelector(".chord-diagram-wrap svg")||cc.querySelector("svg"); let svg=null;
 try{ svg=buildChordDiagramSVG(forme.voicing,{highlightPc:(forme.root+forme.top)%12, highlightTuning:OUV, melodyOnTop:true, rolesRootPc:forme.root, nomAccord:forme.app}); }catch(e){}
 if(!svg) return;
 const box=document.createElement("div"); box.className="nt-forme"; box.style.cssText="display:flex;flex-direction:column;align-items:center;gap:2px;";
 const t=document.createElement("div"); t.style.cssText="font-size:.78rem;font-weight:800;color:#ff6fae;"; t.textContent=forme.deg+" en tête"; box.appendChild(t);
 if(orig){ svg.setAttribute("style", orig.getAttribute("style")||""); if(orig.getAttribute("class")) svg.setAttribute("class", orig.getAttribute("class")); }
 box.appendChild(svg);
 if(orig && orig.parentNode){ orig.dataset.ntCache=orig.style.display||""; orig.style.display="none"; orig.parentNode.insertBefore(box, orig); } else cc.appendChild(box);
}''')
rep('window._nt={ouvrir, fermer, rendre, placer, etat:NT, T, QUAL, nomAccord, qualiteDe, formesPour, pourAccord, grilleOk};',
    'window._nt={ouvrir, fermer, rendre, placer, etat:NT, T, QUAL, nomAccord, qualiteDe, formesPour, pourAccord, formeAccord, grilleOk, montrer, effacer, dessinerManche, courant:()=>courant};')
open(F, 'w', encoding='utf-8').write(s); print('OK v1681')
