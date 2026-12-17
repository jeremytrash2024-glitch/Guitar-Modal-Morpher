#!/usr/bin/env python3
"""v1705 — arpèges superposés à la Jack Gardiner sur le manche de la grille (Jérémy ; choix : un seul endroit, le manche de la grille).
Bouton « Arpège depuis : R / 3 / 5 / 7 » à côté de « Manche : … » (visible quand le manche montre l'arpège) : l'arpège à 4 notes
bâti sur la 3, la 5 ou la 7 de l'accord en cours, dans sa gamme ; degrés comptés depuis la fondamentale de l'accord (9, 11, 13)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1704 · 17/12</div>', '>v1705 · 17/12</div>')
rep('''        <button class="pill-btn" id="boardArpBtn" aria-pressed="false" title="Manche : gamme, gamme + arpège de l'accord, ou arpège seul">Manche : gamme</button>''',
    '''        <button class="pill-btn" id="boardArpBtn" aria-pressed="false" title="Manche : gamme, gamme + arpège de l'accord, ou arpège seul">Manche : gamme</button>
        <button class="pill-btn" id="boardDepuisBtn" type="button" title="Arpèges superposés (Jack Gardiner) : l'arpège bâti sur la 3, la 5 ou la 7 de l'accord fait sonner 9, 11, 13" style="display:none">Arpège depuis : R</button>''')
rep('''function _fbArpDepuisAccord(chord){''', '''/* v1705 — arpèges superposés (Jack Gardiner) : 0 = l'accord, 2 = depuis la 3, 4 = depuis la 5, 6 = depuis la 7 */
var _fbArpDepuis=0; try{ _fbArpDepuis=+(localStorage.getItem("gmmArpDepuis")||0)||0; if(![0,2,4,6].includes(_fbArpDepuis)) _fbArpDepuis=0; }catch(e){}
function _arpSuperpose(chord){
 const k=(typeof kvParseChord==="function") ? kvParseChord(chord && chord.name) : null; if(!k) return null;
 const rc=((k.root%12)+12)%12, g=(typeof _activeGrid!=="undefined" && _activeGrid) || null;
 const P=new Set(_soloScalePcs(chord, g)); const L=[...P].map(p=>((p-rc)%12+12)%12).sort((a,b)=>a-b); if(L.length!==7 || L[0]!==0) return null;
 const ton=[0,2,4,6].map(j=>L[(_fbArpDepuis+j)%7]), base=ton[0], iv=ton.map(t=>((t-base)%12+12)%12).join();
 const Q={"0,4,7,11":"maj7","0,4,7,10":"7","0,3,7,10":"m7","0,3,6,10":"m7b5","0,3,7,11":"m(maj7)","0,4,8,11":"maj7#5","0,3,6,9":"dim7"}[iv]||"";
 const N=["C","Db","D","Eb","E","F","F#","G","Ab","A","Bb","B"], deg={2:"3",4:"5",6:"7"}[_fbArpDepuis];
 const b5=k.iv.some(x=>((x%12)+12)%12===6);
 return {pcs:new Set(ton.map(t=>(rc+t)%12)), rootPc:rc, ordrePc:(rc+base)%12, joue:true, gardiner:true, b5, nom:N[(rc+base)%12]+Q+" depuis la "+deg, centre:_arpCentre(chord)};
}
function _fbArpDepuisAccord(chord){''')
rep('''if(!chord || !chord.voicing) return null;
try{
const tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();''', '''if(_fbArpDepuis>0 && chord && chord.name){ try{ const sp=_arpSuperpose(chord); if(sp) return sp; }catch(e){} }   // v1705
if(!chord || !chord.voicing) return null;
try{
const tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();''')
rep('''if(_labelMode==="deg") label=(_fbA.joue && _semi===2) ? "9" : (_fbA.joue && _semi===1) ? "b9" : SEMITONE_DEGREE_LABELS[_semi];   // v1553 ; v1556 : b9''',
    '''if(_labelMode==="deg") label=(_fbA.gardiner && ({1:"b9",2:"9",5:"11",6:_fbA.b5?"b5":"#11",8:"b13",9:"13"})[_semi]) || ((_fbA.joue && _semi===2) ? "9" : (_fbA.joue && _semi===1) ? "b9" : SEMITONE_DEGREE_LABELS[_semi]);   // v1553 ; v1556 : b9 ; v1705 : 9 11 13''')
rep('''const b=document.getElementById("boardArpBtn"); if(!b) return;
b.textContent=_arpBtnText();''', '''{ const d=document.getElementById("boardDepuisBtn"); if(d){ d.style.display=_fbArpMode>0?"":"none"; d.textContent="Arpège depuis : "+({0:"R",2:"3",4:"5",6:"7"}[_fbArpDepuis]); d.setAttribute("aria-pressed",_fbArpDepuis>0?"true":"false");
  d.style.border="2px solid #19e0ff"; d.style.color=_fbArpDepuis>0?"#00222b":"#19e0ff"; d.style.background=_fbArpDepuis>0?"#19e0ff":"transparent"; d.style.fontWeight="700";
  if(!d.dataset.br){ d.dataset.br="1"; d.addEventListener("click",()=>{ _fbArpDepuis=({0:2,2:4,4:6,6:0})[_fbArpDepuis]; try{ localStorage.setItem("gmmArpDepuis",String(_fbArpDepuis)); }catch(e){} _syncArpBtn(); if(typeof renderFretboard==="function") renderFretboard(); }); } } }   // v1705
const b=document.getElementById("boardArpBtn"); if(!b) return;
b.textContent=_arpBtnText();''')
rep('nomT.setAttribute("font-size", Math.max(11, Math.min(22,', 'nomT.setAttribute("font-size", Math.max(8, Math.min(22,')   # le nom plus long (« depuis la 7 ») tient
open(F, 'w', encoding='utf-8').write(s); print('OK v1705')
