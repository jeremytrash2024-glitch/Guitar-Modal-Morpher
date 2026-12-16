#!/usr/bin/env python3
"""v1685 — la position affichée (3nps / forme, et l'arpège qui s'y range) s'aligne sur ce qui est joué (Jérémy : « les deux »).
1) Position automatique : avec Note en tête, celle qui contient la forme jouée par la rythmique ; sinon, pendant la lecture,
   celle qui contient le plus de notes écrites du Solo et du sax sur l'accord en cours (à égalité : la plus proche du doigté).
   Une position choisie à la main (‹ ›) reste choisie.
2) Les pastilles du Solo (jaune) et du sax (rose) se posent dans la position montrée, cases 13 à 15 comprises quand le manche
   en a 15 ; à défaut, une octave plus bas ou plus haut, toujours sur une pastille dessinée. Le son ne change pas."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1684 · 16/12</div>', '>v1685 · 16/12</div>')
rep('''  let auto=0; const ch=_npsAccordCourant();
  if(ch && ch.voicing){ const v=ch.voicing.split("-").filter(x=>x!=="x" && +x>0).map(Number);
    if(v.length){ const c=v.reduce((x,y)=>x+y,0)/v.length; let best=1e9; P.forEach((p,k)=>{ const d=Math.abs(moy(p.frets)-c); if(d<best){ best=d; auto=k; } }); } }''',
'''  let auto=0; const ch=_npsAccordCourant();
  const cib=(typeof _npsCibles==="function") ? _npsCibles(ch) : null;   // v1685 : la position suit ce qui est joué (forme de Note en tête, ou Solo et sax écrits)
  let c=null; if(cib && typeof cib.centre==="number") c=cib.centre;
  else if(ch && ch.voicing){ const v=ch.voicing.split("-").filter(x=>x!=="x" && +x>0).map(Number); if(v.length) c=v.reduce((x,y)=>x+y,0)/v.length; }
  if(cib && cib.midis.length){ const tun=[...inst.tunings].reverse(); let bn=-1, bd=1e9;
    P.forEach((p,k)=>{ const ms=new Set(); p.frets.forEach((fr,s)=>fr.forEach(f=>ms.add(tun[s]+f))); const n=cib.midis.filter(m=>ms.has(m)).length, d=(c===null)?0:Math.abs(moy(p.frets)-c);
      if(n>bn || (n===bn && d<bd)){ bn=n; bd=d; auto=k; } }); }
  else if(c!==null){ let best=1e9; P.forEach((p,k)=>{ const d=Math.abs(moy(p.frets)-c); if(d<best){ best=d; auto=k; } }); }''')
rep('function _npsVueCases(src, inst, tgt, p){', '''function _npsCibles(ch){   // v1685 — ce que la position doit contenir : la forme jouée (Note en tête), sinon les notes écrites du Solo et du sax de l'accord en cours
  try{
    if(typeof _gridNtOn!=="undefined" && _gridNtOn && window._nt){ const k=window._nt.courant(); if(k && k.forme){ const fr=k.forme.frets; return {midis:k.forme.midis.slice(), centre:fr.reduce((a,b)=>a+b,0)/fr.length}; } }
    const g=(typeof _activeGrid!=="undefined" && _activeGrid)||null; if(!g || !_gridPlayOn || !Array.isArray(g.chords) || !g.chords.length) return null;
    const i=((_gridAudibleIdx|0)%g.chords.length+g.chords.length)%g.chords.length, c=g.chords[i]; if(!c) return null;
    const impair=((_gridTourAudible|0)%2)===1, out=[];
    if(_gridSoloOn){ const L=(impair && Array.isArray(c.soloEcrit2)) ? c.soloEcrit2 : c.soloEcrit; (L||[]).forEach(x=>{ const m=_phraseMidi(x[1]); if(m!==null) out.push(m); }); }
    if(typeof _gridPhraseOn!=="undefined" && _gridPhraseOn && Array.isArray(g.phrase)){ const P=(impair && Array.isArray(g.phrase2)) ? g.phrase2 : g.phrase;
      let s0=0; for(let k=0;k<i;k++) s0+=_chordBeats(g.chords[k],_chordSig(g,g.chords[k])); const b=_chordBeats(c,_chordSig(g,c));
      P.forEach(x=>{ if(x[1]>=s0-1e-6 && x[1]<s0+b-1e-6){ const m=_phraseMidi(x[0]); if(m!==null) out.push(m); } }); }
    return out.length ? {midis:out} : null;
  }catch(e){ return null; }
}
function _npsVueCases(src, inst, tgt, p){''')
# pastilles du Solo et du sax : jusqu'à la dernière case du manche, une octave plus bas ou plus haut au besoin
rep('''    for(let m=Math.round(midi),k=0;k<3;k++,m-=12){ let best=null;
      tun.forEach((o,s)=>{ const f=m-o; if(f<0||f>12) return;''', '''    const _fMax=(typeof _gridNtOn!=="undefined" && _gridNtOn) ? 15 : 12;   // v1685 : le manche a 15 cases avec Note en tête
    for(const m of [Math.round(midi), Math.round(midi)-12, Math.round(midi)+12, Math.round(midi)-24]){ let best=null;   // v1685 : aussi une octave plus haut
      tun.forEach((o,s)=>{ const f=m-o; if(f<0||f>_fMax) return;''')
rep(''' effacer(); courant={chord, forme};
 dessinerManche();''', ''' effacer(); courant={chord, forme};
 if(typeof renderFretboard==="function") renderFretboard(); else dessinerManche();   // v1685 : la position suit la forme (renderFretboard redessine aussi la forme)''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1685')
