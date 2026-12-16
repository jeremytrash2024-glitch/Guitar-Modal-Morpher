#!/usr/bin/env python3
"""v1680 — interrupteur « Note en tête » sur les grilles à 1 ou 2 accords (choix de Jérémy le 16/12).
Quand il est sur ON, la rythmique garde son rythme mais change de forme à chaque mesure : les formes de la carte
« Chaque note en tête » (même jeu de cordes que la carte), la note du haut monte la gamme puis redescend.
Seuls les accords m7 (m6, m9…), maj7 (lydien si la gamme de l'accord a la #4), 7 et m7♭5 changent ; les autres
restent joués comme avant. Une forme dont une note sort de la gamme de l'accord (ex. la 13 dorienne sur un La m7
éolien) est sautée."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1679 · 16/12</div>', '>v1680 · 16/12</div>')
rep('let _gridGuitarOn=true, _gridBassOn=true, _gridDrumsOn=true, _gridSlapBass=false;',
    'let _gridGuitarOn=true, _gridBassOn=true, _gridDrumsOn=true, _gridSlapBass=false;\nlet _gridNtOn=false;   // v1680 : « Note en tête » (formes de la carte Chaque note en tête, une par mesure)\n'
    'function _ntMesure(gr, chord, barIdx, voicingMidi){ if(!_gridNtOn || !window._nt) return voicingMidi; try{ const m=window._nt.pourAccord(chord, gr, barIdx); return m || voicingMidi; }catch(e){ return voicingMidi; } }')
rep('if(_gridGuitarOn) _scheduleGuitarBar(t+_humT(), null, null, voicingMidi, _gridGrooveName(chord, sig), barIdx, chord, g.beats, beatSec, g.bar, chordBeats);',
    'if(_gridGuitarOn) _scheduleGuitarBar(t+_humT(), null, null, _ntMesure(gr, chord, barIdx, voicingMidi), _gridGrooveName(chord, sig), barIdx, chord, g.beats, beatSec, g.bar, chordBeats);')
rep('try{ _scheduleGuitarBar(barStart+_humT(), null, null, voicingMidi, _gridGrooveName(chord, sig), barIdx, chord, barBeats, beatSec, bar, chordBeats);',
    'try{ _scheduleGuitarBar(barStart+_humT(), null, null, _ntMesure(gr, chord, barIdx, voicingMidi), _gridGrooveName(chord, sig), barIdx, chord, barBeats, beatSec, bar, chordBeats);')
rep('if(gr && Array.isArray(gr.kotoMotif)) toggles.appendChild(mk("Koto",()=>_gridKotoOn,v=>{ _gridKotoOn=v; _kotoGrLock=v; }));   // v1667',
    'if(gr && Array.isArray(gr.kotoMotif)) toggles.appendChild(mk("Koto",()=>_gridKotoOn,v=>{ _gridKotoOn=v; _kotoGrLock=v; }));   // v1667\n'
    'if(window._nt && window._nt.grilleOk(gr)) toggles.appendChild(mk("Note en tête",()=>_gridNtOn,v=>{ _gridNtOn=v; }));   // v1680')
rep('window._nt={ouvrir, fermer, rendre, placer, etat:NT, T, QUAL, nomAccord};', r'''/* v1680 — pour l'interrupteur « Note en tête » des grilles à 1 ou 2 accords */
function qualiteDe(chord, gr){
 const k=(typeof kvParseChord==="function") ? kvParseChord(chord && chord.name) : null; if(!k) return null;
 const iv=new Set(k.iv.map(x=>((x%12)+12)%12)), g=(typeof _shoGamme==="function") ? _shoGamme(chord, gr) : null;
 let q=null;
 if(iv.has(3) && iv.has(6) && iv.has(10) && !iv.has(7)) q="m7b5";
 else if(iv.has(3) && (iv.has(10) || iv.has(9)) && !iv.has(11)) q="m7";
 else if(iv.has(4) && iv.has(10)) q="7";
 else if(iv.has(4) && (iv.has(11) || iv.has(9)) && !iv.has(10)) q=(g && g.pcs.has((k.root+6)%12)) ? "lyd" : "maj7";
 return q ? {q, root:k.root, g} : null;
}
function formesToutes(chord, gr){
 const Q=qualiteDe(chord, gr); if(!Q) return null;
 return placer(Q.q, NT.cordes, Q.root).sort((x,y)=>x.haut-y.haut).map(a=>({...a, ok:!Q.g || a.midis.every(m=>Q.g.pcs.has(m%12))}));   // ok:false = une note hors de la gamme de l'accord
}
function formesPour(chord, gr){ const A=formesToutes(chord, gr); if(!A) return null; const B=A.filter(a=>a.ok); return B.length>=2 ? B : null; }
function pourAccord(chord, gr, barIdx){
 const A=formesToutes(chord, gr); if(!A || A.filter(a=>a.ok).length<2) return null;
 const per=12, p=(((barIdx|0)%per)+per)%per, monte=p<6;   // monte puis redescend sur les 7 degrés : 0 1 … 6 … 1
 let i=p<7 ? p : per-p;
 while(!A[i].ok){ i+= monte ? 1 : -1; if(i>6 || i<0){ monte ? i=6 : i=0; while(!A[i].ok) i+= monte ? -1 : 1; break; } }   // forme hors gamme : on passe à la suivante
 return A[i].midis.slice();
}
function grilleOk(gr){
 if(!gr || !Array.isArray(gr.chords) || !gr.chords.length) return false;
 if(new Set(gr.chords.map(c=>c.name)).size>2) return false;
 return gr.chords.some(c=>!!formesPour(c, gr));
}
window._nt={ouvrir, fermer, rendre, placer, etat:NT, T, QUAL, nomAccord, qualiteDe, formesPour, pourAccord, grilleOk};''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1680')
