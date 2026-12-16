#!/usr/bin/env python3
"""v1697 — interrupteur « ⚡ Rafales » sur les grilles (Jérémy : la rafale part en fin de mesure et tombe sur une note de l'accord suivant).
La guitare du Solo se tait, sauf : en fin de dernière mesure de chaque accord, une rafale (palier de la carte Rafales : 3, 5 ou 7 double-croches)
dans la gamme de l'accord en cours, qui monte (ou descend, sens de la carte) vers une note de l'accord suivant — sa tierce, sinon sa 7e,
sa quinte, sa fondamentale — posée sur le 1 et tenue."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1696 · 16/12</div>', '>v1697 · 16/12</div>')
rep('let _gridNtOn=false, _ntSubst=false;', 'let _gridNtOn=false, _ntSubst=false, _gridRafOn=false;   // v1697 : _gridRafOn = interrupteur ⚡ Rafales\n')
rep('function _soloEcritBar(ch,barBeats,barDansAccord,debut){', r'''/* v1697 — ⚡ Rafales sur une grille : la cible = une note de l'accord (3, sinon 7, 5, 1) près du Si4 ;
   la rafale = n notes de la gamme de l'accord en cours qui mènent à la cible, en double-croches, collées à la barre. */
function _rafCible(c){
  const k=(typeof kvParseChord==="function") ? kvParseChord(c && c.name) : null; if(!k) return null;
  const iv=new Set(k.iv.map(x=>((x%12)+12)%12)); const pref=[4,3,11,10,7,6,8,0].find(x=>iv.has(x)); const pc=(k.root+(pref===undefined?0:pref))%12;
  let best=null; for(let m=64;m<=79;m++) if(m%12===pc && (best===null || Math.abs(m-71)<Math.abs(best-71))) best=m; return best;
}
function _rafApproche(cible, pcs, n, sens){
  const P=new Set(pcs), out=[]; let m=cible;
  while(out.length<n){ m+= (sens>0 ? -1 : 1); if(P.has(((m%12)+12)%12)) out.push(m); if(Math.abs(m-cible)>36) break; }
  return out.reverse();
}
function _rafBar(ch, gr, chordIdx, debut, barBeats){
  const RF=(window._raf && window._raf.etat) || {palier:1, sens:1}, n=((window._raf && window._raf.PALIERS)||[3,5,7])[(RF.palier||1)-1]||3;
  const L=gr.chords.length, i=((chordIdx%L)+L)%L, nx=gr.chords[(i+1)%L], out=[];
  const dernier=debut+barBeats >= (ch.beats||barBeats)-1e-6, depart=Math.max(0, barBeats-n*0.25);
  if(debut<1e-6){ const a=_rafCible(ch); if(a!==null) out.push({beat:0, dur:Math.max(0.5, Math.min(2, (dernier?depart:barBeats)-0.25)), vel:0.62, midi:a, anchor:true, approach:false, raf:"arrivee"}); }
  if(dernier){ const c=_rafCible(nx); if(c!==null) _rafApproche(c, _soloScalePcs(ch,gr), n, RF.sens||1).forEach((m,k)=>out.push({beat:depart+k*0.25, dur:0.27, vel:0.5, midi:m, anchor:false, approach:false, raf:"rafale"})); }
  return out;
}
function _soloEcritBar(ch,barBeats,barDansAccord,debut){''')
rep('''if(!_gridSoloOn||!ch)return;
const _tourI=''', '''if((!_gridSoloOn && !_gridRafOn)||!ch)return;
const _tourI=''')
rep('''if(_soloMode==="ecrit" && _tour3) evs=[];''', '''if(_gridRafOn && gr && Array.isArray(gr.chords) && gr.chords.length) evs=_rafBar(ch, gr, chordIdx, (typeof debutDansAccord==="number")?debutDansAccord:barDansAccord*barBeats, barBeats);   // v1697 : ⚡ Rafales
else if(_soloMode==="ecrit" && _tour3) evs=[];''')
# portrait : l'interrupteur, après le Solo
rep('''toggles.appendChild(mk("Chœur",()=>_gridChoeurOn,v=>{ _gridChoeurOn=v; if(!v) _choeurCouper(); }));   // v988''',
    '''toggles.appendChild(mk("Chœur",()=>_gridChoeurOn,v=>{ _gridChoeurOn=v; if(!v) _choeurCouper(); }));   // v988
{ const br=mk("⚡ Rafales",()=>_gridRafOn,v=>{ _gridRafOn=v; if(v) _soloReset(); }); br.title="La guitare joue une rafale à la Chris Brooks en fin de chaque accord, qui tombe sur une note de l'accord suivant (palier et sens : carte Rafales)"; toggles.appendChild(br); }   // v1697''')
# paysage : panneau 🎚
rep('''    { const okG=()=>!!(window._nt && typeof _activeGrid!=="undefined" && _activeGrid && window._nt.grilleOk(_activeGrid));''',
    '''    { const rb=document.createElement("button"); rb.type="button"; rb.className="cp-ch"; rb.id="cpRafales"; rb.textContent="⚡ Rafales";   // v1697
      const paintR=()=>{ rb.classList.toggle("on", !!_gridRafOn); rb.setAttribute("aria-pressed", _gridRafOn?"true":"false"); };
      rb.addEventListener("click",e=>{ e.stopPropagation(); _gridRafOn=!_gridRafOn; if(_gridRafOn) _soloReset(); paintR(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); });
      paintR(); queueMicrotask(()=>{ outils.insertBefore(rb, outils.firstChild); _gridToggleSync.push({b:rb, paint:paintR}); paintR(); }); }
    { const okG=()=>!!(window._nt && typeof _activeGrid!=="undefined" && _activeGrid && window._nt.grilleOk(_activeGrid));''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1697')
