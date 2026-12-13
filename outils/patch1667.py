#!/usr/bin/env python3
"""v1667 — nouvelle grille Progressif « Deux notes changent de pays — Mi byzantine sous le koto » (Jérémy),
et deux outils de grille :
 - kotoMotif / kotoMotif2 : une ligne de koto (le son du koto virtuel) qui joue un motif fixe à chaque mesure,
   interrupteur « Koto » sur les grilles qui en ont une ;
 - taiko:true : le taiko d'office même sous 100 à la noire."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1666 · 13/12</div>', '>v1667 · 13/12</div>')

# 1. taiko forcé par la grille
rep('''function _taikoAuto(gr){
  if(!gr || !Array.isArray(gr.chords)) return false;''', '''function _taikoAuto(gr){
  if(!gr || !Array.isArray(gr.chords)) return false;
  if(gr.taiko===true) return true;   // v1667 : la grille demande le taiko, quel que soit le tempo''')

# 2. moteur de la ligne de koto, juste après _scheduleTaikoBar
rep('function _scheduleTaikoBar(barStart, barBeats, beatSec, derniere, chord, pos){',
'''// v1667 — LIGNE DE KOTO : sur les grilles qui ont un kotoMotif ([temps, note, force]), le koto du koto virtuel
// joue ce motif à chaque mesure (kotoMotif2, s'il existe, une mesure sur deux). Ce sont les accords qui changent dessous.
let _gridKotoOn=false, _kotoGrLock=null;
const KOTO_GRILLE_GAIN=1.1;   // mesuré : à 0,42 le koto sortait à −38,8 dB RMS contre −27 pour la rythmique et la Phrase ; 1,1 le met vers −30, juste sous la Phrase
function _kotoNoteGrille(midi, t, vel){
  try{ const {b,rate}=_kotoBuffer(midi), src=audioCtx.createBufferSource(); src.buffer=b;
    const g=audioCtx.createGain(); g.gain.value=KOTO_GRILLE_GAIN*(vel||0.7);
    const t0=Math.max(t, audioCtx.currentTime), pr=src.playbackRate;
    pr.setValueAtTime(rate*Math.pow(2,0.12/12),t0); pr.exponentialRampToValueAtTime(rate,t0+0.06);   // la corde se tend sous l'onglet, comme au koto virtuel
    src.connect(g); g.connect(_kotoSortie()); src.start(t0); }catch(e){}
}
function _scheduleKotoBar(barStart, barBeats, beatSec, gr, barIdx){
  if(!_gridKotoOn || !gr || !Array.isArray(gr.kotoMotif)) return 0;
  const M=(Array.isArray(gr.kotoMotif2) && typeof barIdx==="number" && barIdx%2===1) ? gr.kotoMotif2 : gr.kotoMotif;
  let n=0;
  M.forEach(c=>{ if(c[0]>=barBeats) return; const midi=_phraseMidi(c[1]); if(midi===null) return;
    const t=barStart+c[0]*beatSec+(Math.random()-0.5)*0.008, att=Math.max(0,(t-audioCtx.currentTime-0.15)*1000);
    _gridPlayTimers.push(setTimeout(()=>{ if(_gridPlayOn) _kotoNoteGrille(midi, t, c[2]); }, att)); n++; });
  return n;
}
function _scheduleTaikoBar(barStart, barBeats, beatSec, derniere, chord, pos){''')

# 3. appels, à côté du taiko (grooves décalés et grille normale)
rep('''if(typeof _scheduleTaikoBar==="function") _scheduleTaikoBar(barStart, barBeats, beatSec, bar===nBars-1, chord, {barIdx:barIdx, finGrille:(chordIdx % gr.chords.length)===gr.chords.length-1 && bar===nBars-1});   // v1343 : taiko (grooves décalés aussi)''',
'''if(typeof _scheduleKotoBar==="function") _scheduleKotoBar(barStart, barBeats, beatSec, gr, barIdx);   // v1667 : ligne de koto
if(typeof _scheduleTaikoBar==="function") _scheduleTaikoBar(barStart, barBeats, beatSec, bar===nBars-1, chord, {barIdx:barIdx, finGrille:(chordIdx % gr.chords.length)===gr.chords.length-1 && bar===nBars-1});   // v1343 : taiko (grooves décalés aussi)''')
rep('''if(typeof _scheduleTaikoBar==="function") _scheduleTaikoBar(barStart, barBeats, beatSec, bar===nBars-1, chord, {barIdx:barIdx, finGrille:(chordIdx % gr.chords.length)===gr.chords.length-1 && bar===nBars-1});   // v1343 : taiko ; v1447''',
'''if(typeof _scheduleKotoBar==="function") _scheduleKotoBar(barStart, barBeats, beatSec, gr, barIdx);   // v1667 : ligne de koto
if(typeof _scheduleTaikoBar==="function") _scheduleTaikoBar(barStart, barBeats, beatSec, bar===nBars-1, chord, {barIdx:barIdx, finGrille:(chordIdx % gr.chords.length)===gr.chords.length-1 && bar===nBars-1});   // v1343 : taiko ; v1447''')

# 4. d'office au lancement
rep('if(_taikoLock===null){ _gridTaikoOn=_taikoAuto(gr); }',
    'if(_taikoLock===null){ _gridTaikoOn=_taikoAuto(gr); }\nif(_kotoGrLock===null){ _gridKotoOn=!!(gr && Array.isArray(gr.kotoMotif)); }   // v1667 : le koto d\'office sur les grilles qui ont une ligne de koto')

# 5. interrupteur, seulement sur les grilles qui ont un koto
rep('''toggles.appendChild(mk("Taiko",()=>_gridTaikoOn,v=>{ _gridTaikoOn=v; _taikoLock=v; }));   // v1343
toggles.appendChild(mk("Chœur"''', '''toggles.appendChild(mk("Taiko",()=>_gridTaikoOn,v=>{ _gridTaikoOn=v; _taikoLock=v; }));   // v1343
if(gr && Array.isArray(gr.kotoMotif)) toggles.appendChild(mk("Koto",()=>_gridKotoOn,v=>{ _gridKotoOn=v; _kotoGrLock=v; }));   // v1667
toggles.appendChild(mk("Chœur"''')

# 6. la grille, en fin de famille Progressif
G = '''{id:"prog-byzantin-koto", lecons:{exotiques:3, harmonique:3, immobile:3, metrique:2}, root:"E", sig:5, scale:"E:japanese:5", taiko:true,   // v1667 — Jérémy : Mi byzantine (double harmonique) et instruments du Japon ; le koto reste en miyako-bushi, les accords ajoutent Sol# et Ré#
       voix:"nylon", basseSon:"fretlessReel", basseHarmoniques:-16, nappe:"sho", soloAuto:true, phraseAuto:true, phraseSon:"shakuhachi",
       kotoMotif:[[0,"E4",0.9],[0.5,"B4",0.5],[1,"C5",0.6],[1.5,"B4",0.45],[2,"A4",0.55],[3,"E5",0.75],[3.5,"C5",0.45],[4,"B4",0.5],[4.5,"F4",0.45]],
       kotoMotif2:[[0,"E4",0.9],[0.5,"A4",0.5],[1,"B4",0.6],[1.5,"C5",0.45],[2,"B4",0.55],[3,"F5",0.75],[3.5,"E5",0.5],[4,"C5",0.5],[4.5,"B4",0.45]],
       phrase:[["B4",0,2],["C5",2,1],["B4",3,1.5],["G#4",5,3],["F4",8,1.5],["E5",10,2],["C5",12,2.5],["B4",15,4],["A4",20,2],["C5",22,1],["E5",23,1.5],["G#4",25,4],["D#5",30,2.5],["B4",32.5,1],["G#4",33.5,1.5],["F4",35,2],["E4",37,2.5]],
name:"Deux notes changent de pays — Mi byzantine sous le koto", tempo:84, groove:"prog5",
desc:"Le geste : un doigt descend d'une case et le La devient Sol# : sur la corde de Sol en bas du manche (Mi sus4(b9) → Mi(b9)), sur la corde de Ré en case 5 (La m → La m(maj7)) ; Mi maj7 apporte aussi le Ré#. À écouter : le koto ne quitte jamais Mi miyako-bushi (Mi, Fa, La, Si, Do) et le taiko tient le Mi ; quand le Sol# et le Ré# arrivent dans les accords, les mêmes notes du koto passent du Japon à Byzance. Le shamisen joue sur les accords japonais, la guitare sur les accords byzantins. Pour improviser : Mi miyako-bushi sur les accords japonais, Mi byzantine (Mi, Fa, Sol#, La, Si, Do, Ré#) dès que le Sol# arrive.",
chords:[{name:"Esus4(b9)",beats:5,voicing:"x-x-2-2-0-1",scale:"E:japanese:5",basseLigne:[[0,0,2.5],[3,0,1],[4,12,1]]},
                {name:"E(b9)",beats:5,voicing:"x-x-2-1-0-1",scale:"E:hungarianMinor:4",basseLigne:[[0,0,2.5],[3,0,1],[4,12,1]]},
                {name:"Fmaj7",beats:5,voicing:"x-8-10-9-10-x",scale:"E:japanese:5",basseLigne:[[0,-1,2.5],[3,-1,1],[4,11,1]]},
                {name:"Fmaj7#11",beats:5,voicing:"x-8-9-9-10-x",scale:"E:japanese:5",basseLigne:[[0,-1,2.5],[3,-1,1],[4,11,1]]},
                {name:"Am",beats:5,voicing:"x-0-7-5-5-5",scale:"E:japanese:5",basseLigne:[[0,-5,2.5],[3,-5,1],[4,7,1]]},
                {name:"Am(maj7)",beats:5,voicing:"x-0-6-5-5-5",scale:"E:hungarianMinor:4",basseLigne:[[0,-5,2.5],[3,-5,1],[4,7,1]]},
                {name:"Emaj7",beats:5,voicing:"x-7-9-8-9-x",scale:"E:hungarianMinor:4",basseLigne:[[0,0,2.5],[3,0,1],[4,12,1]]},
                {name:"Esus4(b9)",beats:5,voicing:"x-x-2-2-0-1",scale:"E:japanese:5",basseLigne:[[0,0,2.5],[3,0,1],[4,12,1]]}]}'''
a = "[[0,0],[0.75,0],[1,12],[1.5,11],[2,0],[2.5,6],[3,7],[3.5,0],[4.25,0],[4.5,12],[5,11],[5.5,0],[6,6],[6.5,7],[7,0],[7.75,0],[8,12],[8.5,11],[9,0],[9.5,6],[10,7],[10.5,0],[11.25,0],[11.5,12],[12,11],[12.5,0],[13,6],[13.5,2]]}]}\n]},   // v886 remix"
rep(a, a.replace("]]}]}\n]},", "]]}]},\n" + G + "\n]},"))

# 7. Nouveautés
rep('const NOUVEAUTES=[\n', 'const NOUVEAUTES=[\n["prog-byzantin-koto","nouvelle v1667 : deux notes changent de pays, Mi byzantine sous le koto (Progressif, 5/4)"],   // v1667\n')
open(F, 'w', encoding='utf-8').write(s); print('v1667 appliquée')
