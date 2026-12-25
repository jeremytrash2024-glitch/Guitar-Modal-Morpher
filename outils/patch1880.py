# python3 outils/patch1880.py — ⚡ Rafales (Jérémy : « j'ai deux 3 dans l'arpège ») : la note d'arrivée porte son nom (Sol#), le #5 s'écrit #5, et la gamme du manche compte depuis l'accord en cours tant que les Rafales sont allumées (un seul R)
P='essai/complet.html'; s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# 1. les étiquettes : le degré sur l'accord, comme la fiche ; l'arrivée = le nom de la note, écrit depuis l'accord d'arrivée
i=s.index("function lab(m, c){ const k=_sfAcc(c);"); j=s.index("function construire(gr, i, raf){",i)
s=s[:i]+'''function lab(m, c){ const k=_sfAcc(c); return k ? _sfDegSur(m-k.root, k.iv, c.name) : ""; }   // v1880 : #5, b13, 9… comme sur la fiche
function nomNote(m, c){ const k=_sfAcc(c), pc=((m%12)+12)%12; if(k){ const o=((k.root%12)+12)%12, n=_arpEpeler({nom:c.name, rootPc:o, pcs:new Set(k.iv.map(x=>(o+x)%12))}, o, ((pc-o)%12+12)%12); if(n) return n; } return _noteFr(NOTES[pc]); }
function courant(gr){ const L=gr.chords.length, i=_gridPlayOn ? _gridAudibleIdx : (_gridReprise||0); return ((i%L)+L)%L; }
/* v1880 — l'accord depuis lequel le manche compte, quand les Rafales sont allumées */
function repere(){ try{ if(!_gridRafOn || typeof _activeGrid==="undefined" || !_activeGrid || !Array.isArray(_activeGrid.chords) || !_activeGrid.chords.length || !document.body.classList.contains("grid-mode")) return null; const c=_activeGrid.chords[courant(_activeGrid)], k=_sfAcc(c); return k ? {root:((k.root%12)+12)%12, iv:k.iv, nom:c.name, note:nomNote(k.root, c)} : null; }catch(e){ return null; } }
let compte=false; function recompter(){ const v=!!repere(); if(v!==compte){ compte=v; try{ renderFretboard(); }catch(e){} } }
'''+s[j:]
r('return {titre:fr(ch)+" → "+fr(nx), notes:midis.map(','return {i, midis:midis.join(), titre:fr(ch)+" → "+fr(nx), notes:midis.map(')
r('arr:a, lab:lab(m, a?nx:ch)}','arr:a, lab:a?nomNote(m,nx):lab(m,ch)}')
r('function renouveler(){ cur=(_gridPlayOn || _gridReprise!==null) ? prochaine() : null; dessinerPetit(); dessinerGrand(); }','function renouveler(){ cur=(_gridPlayOn || _gridReprise!==null) ? prochaine() : null; dessinerPetit(); dessinerGrand(); recompter(); }')
r('if(o) o.remove(); dessinerPetit(); }\nwindow._rafG={programmer,','if(o) o.remove(); dessinerPetit(); recompter(); }\nwindow._rafG={repere, programmer,')
# 2. une fois l'arrivée jouée, la rafale suivante s'affiche (l'ancienne comptait depuis l'accord d'avant) ; déjà affichée, elle ne bouge pas
r('at(raf[0].beat-0.5, ()=>{ cur=C; dessinerPetit();','at(raf[0].beat-0.5, ()=>{ if(!cur || cur.i!==C.i || cur.midis!==C.midis) cur=C; dessinerPetit();')
r(' arr.forEach(e=>at(e.beat, ()=>allumer(e.midi, true)));',''' arr.forEach(e=>at(e.beat, ()=>allumer(e.midi, true)));
 arr.forEach(e=>at(e.beat+1, ()=>{ if(cur && cur.i===i) return; const C=construire(gr, i); if(!C) return; cur=C; dessinerPetit(); dessinerGrand(); try{ if(window._boardZoom) window._boardZoom(); }catch(e){} }));   // v1880''')
r(' cur.notes.forEach(x=>{ const cx=boardX+(x.fret-0.5)*fretW, cy=padTop+(5-x.corde)*rowH;',' const passee=_gridPlayOn && cur.i!==undefined && _activeGrid && cur.i!==courant(_activeGrid);   // v1880 : l\'accord a changé, il ne reste que l\'arrivée\n cur.notes.forEach(x=>{ if(passee && !x.arr) return; const cx=boardX+(x.fret-0.5)*fretW, cy=padTop+(5-x.corde)*rowH;')
r('t.setAttribute("font-size","13"); t.setAttribute("font-weight","800");\n   t.setAttribute("fill",x.arr?"#2a1d00":"#002a33");','t.setAttribute("font-size",String(x.lab).length>3?"11.5":"13"); t.setAttribute("font-weight","800");\n   t.setAttribute("fill",x.arr?"#2a1d00":"#002a33");')
r('font-size="10" font-weight="700" text-anchor="middle" pointer-events="none">${x.lab}</text>`; });\n box.innerHTML=(V.titre','font-size="${String(x.lab).length>3?8.5:10}" font-weight="700" text-anchor="middle" pointer-events="none">${x.lab}</text>`; });\n box.innerHTML=(V.titre')
# 3. le grand manche : degrés et cercle d'or depuis l'accord en cours
r('for(let s=0;s<nStr;s++){\nconst y=padTop+s*rowH;\nfor(let f=0;f<=frets;f++){\nconst midi=inst.tunings[s]+f;\nconst semiS=','const _rafR=(window._rafG && window._rafG.repere) ? window._rafG.repere() : null;   // v1880\nfor(let s=0;s<nStr;s++){\nconst y=padTop+s*rowH;\nfor(let f=0;f<=frets;f++){\nconst midi=inst.tunings[s]+f;\nconst semiS=')
r('g.setAttribute("data-midi",midi);\nconst circAttrs=','''if(_rafR){ const _sr=((midi-_rafR.root)%12+12)%12; if(_labelMode==="deg") label=_sfDegSur(_sr,_rafR.iv,_rafR.nom); if(_sr===0){ stroke="#f5c518"; strokeW=3.5; dash=""; g.removeAttribute("opacity"); } else if(stroke==="#f5c518"){ stroke="#6f9cf0"; strokeW=2; } }   // v1880 : un seul R, celui de l'accord
g.setAttribute("data-midi",midi);
const circAttrs=''')
r('const _lg=document.querySelector(\'.legend\');\nif(_lg) _lg.style.display = sameScale','if(_rafR && _rafR.root!==srcRootIdx) _bsn.dataset.rafr="R = "+_rafR.note; else delete _bsn.dataset.rafr;   // v1880\nconst _lg=document.querySelector(\'.legend\');\nif(_lg) _lg.style.display = sameScale')
r('#boardScaleNow.at-moi::after{','#boardScaleNow[data-rafr]::after{content:"  " attr(data-rafr);color:#19e0ff;font-weight:700;white-space:nowrap;margin-left:.5em;}   /* v1880 : le manche compte depuis l\'accord */\n#boardScaleNow.at-moi::after{')
r('>v1879 · 25/12</div>','>v1880 · 25/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
