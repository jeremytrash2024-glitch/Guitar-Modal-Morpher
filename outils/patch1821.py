# python3 outils/patch1821.py [base v1820] — « 🎤 À toi » (choix de Jérémy) : le sax pose la question sur l'accord posé, la réponse est sur l'accord de couleur ; un tour montré (guitare), un tour pour le joueur (silence, note où se poser en gros, le reste pâle). Une grille d'abord : La lumière qui baisse (champ aToi)
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r('{id:"fus-lumiere-baisse", ','{id:"fus-lumiere-baisse", aToi:[null,["D#","Ré#"],null,["D","Ré"],null,["G","Sol"],null,["F#","Fa#"],null,["F","Fa"],null,["A#","Si♭"],null,["D#","Mi♭"]], ')
r('let _gridNtOn=false, _ntSubst=false, _gridRafOn=false;','let _gridNtOn=false, _ntSubst=false, _gridRafOn=false, _gridAToi=false;   /* v1821 : 🎤 À toi */ const _aToiActif=gr=>!!(_gridAToi && gr && Array.isArray(gr.aToi));')
# le son
r('if((!_gridSoloOn && !_gridRafOn)||!ch)return;','const _at=_aToiActif(gr);   // v1821\nif((!_gridSoloOn && !_gridRafOn && !_at)||!ch)return;')
r('if(_gridRafOn && gr && Array.isArray(gr.chords) && gr.chords.length) evs=_rafBar(','if(_at){ if(((_tourI%2)+2)%2===1) return; evs=(Array.isArray(ch.soloEcrit) && ch.soloEcrit.length) ? _soloEcritBar(ch,barBeats,barDansAccord,debutDansAccord) : []; }   // v1821 : un tour montré, un tour au joueur\nelse if(_gridRafOn && gr && Array.isArray(gr.chords) && gr.chords.length) evs=_rafBar(')
r('if(_gridPhraseOn && gr && !_boucleTait(gr)) _phrasePlanifier(','if((_gridPhraseOn || _aToiActif(gr)) && gr && !_boucleTait(gr)) _phrasePlanifier(')
r('_phraseDe(gr, _tourP).forEach(','_phraseDe(gr, _aToiActif(gr) ? 0 : _tourP).forEach(')   # la même question à chaque tour
r('if(_gridPlayOn && _gridPhraseOn) _phraseShowFret(_m);','if(_gridPlayOn && (_gridPhraseOn || _aToiActif(_activeGrid))) _phraseShowFret(_m);')
r('const impair=((_gridTourAudible|0)%2)===1, out=[];','const _at=_aToiActif(g), impair=!_at && ((_gridTourAudible|0)%2)===1, out=[];   // v1821 : la position contient la question et la réponse écrites')
r('    if(_gridSoloOn){ const L=(impair','    if(_gridSoloOn || _at){ const L=(impair')
r('if(typeof _gridPhraseOn!=="undefined" && _gridPhraseOn && Array.isArray(g.phrase)){ const P=','if(typeof _gridPhraseOn!=="undefined" && (_gridPhraseOn || _at) && Array.isArray(g.phrase)){ const P=')
# l'affichage
r('if(window._rafG) window._rafG.dessinerGrand();   // v1702','if(window._rafG) window._rafG.dessinerGrand(); if(window._aToi) window._aToi.maj();   // v1702 ; v1821')
r('_allumerPuce(_gridAudibleIdx);\nif(gr && gr.id==="magic-custom"','_allumerPuce(_gridAudibleIdx);\nif(window._aToi) setTimeout(()=>window._aToi.maj(),0);   // v1821\nif(gr && gr.id==="magic-custom"')
i=s.index('try{ if(window._rafG){ if(pause) window._rafG.figer();'); s=s[:i]+'try{ if(window._aToi) setTimeout(()=>window._aToi.maj(),0); }catch(e){}   // v1821\n'+s[i:]
# les boutons
r('toggles.appendChild(mk("Chœur",()=>_gridChoeurOn,v=>{ _gridChoeurOn=v; if(!v) _choeurCouper(); }));   // v988','''toggles.appendChild(mk("Chœur",()=>_gridChoeurOn,v=>{ _gridChoeurOn=v; if(!v) _choeurCouper(); }));   // v988
if(gr && Array.isArray(gr.aToi)){   // v1821 : 🎤 À toi, en tête, avec une ligne d'explication
  const ba=mk("🎤 À toi",()=>_gridAToi,v=>window._aToi.regler(v)); ba.id="aToiB"; ba.classList.add("at-orange");
  const ad=document.createElement("div"); ad.className="at-aide"; const pa=()=>{ ba.classList.add("at-orange"); ad.style.display=_gridAToi?"":"none"; };
  ad.textContent="Le sax demande, la guitare montre une réponse. Au tour suivant, même question : c'est toi qui réponds. Pose-toi sur la note orange."; pa(); _gridToggleSync.push({b:ad, paint:pa});
  ba.addEventListener("click",pa); toggles.insertBefore(ad, toggles.firstChild); toggles.insertBefore(ba, toggles.firstChild); }''')
r('    { const okG=()=>!!(window._nt && typeof _activeGrid','''    { const ab=document.createElement("button"); ab.type="button"; ab.className="cp-ch at-orange"; ab.id="cpAToi"; ab.textContent="🎤 À toi";   // v1821
      const paintA=()=>{ ab.style.display=(typeof _activeGrid!=="undefined" && _activeGrid && Array.isArray(_activeGrid.aToi))?"":"none"; ab.classList.toggle("on", !!_gridAToi); ab.setAttribute("aria-pressed", _gridAToi?"true":"false"); };
      ab.addEventListener("click",e=>{ e.stopPropagation(); window._aToi.regler(!_gridAToi); paintA(); });
      paintA(); queueMicrotask(()=>{ rangee.insertBefore(ab, rangee.firstChild); _gridToggleSync.push({b:ab, paint:paintA}); paintA(); }); }
    { const okG=()=>!!(window._nt && typeof _activeGrid''')
r('function _rgcInterrupteurs(gr,card){','''/* v1821 — 🎤 À toi : où en est-on, et ce que le manche montre */
window._aToi=(function(){
  const TXT={question:"🎷 question", exemple:"👂 exemple", prepare:"🎤 bientôt à toi", toi:"🎤 À TOI"};
  function phase(){ const g=(typeof _activeGrid!=="undefined")?_activeGrid:null; if(!_aToiActif(g) || !(_gridPlayOn || _gridReprise!==null)) return null;
    const L=g.chords.length, i=((_gridAudibleIdx|0)%L+L)%L, joueur=(((_gridTourAudible|0)%2)+2)%2===1, rep=!!g.aToi[i], c=rep?g.aToi[i]:g.aToi[(i+1)%L];
    return {etat:rep?(joueur?"toi":"exemple"):(joueur?"prepare":"question"), pc:NOTES.indexOf(c[0]), nom:c[1]}; }
  function maj(){ const svg=document.getElementById("board"), bar=document.getElementById("boardScaleNow"), p=phase();
    if(bar){ if(p) bar.dataset.atoi=TXT[p.etat]+" · "+p.nom; else delete bar.dataset.atoi; bar.classList.toggle("at-moi", !!p && p.etat==="toi"); }
    if(!svg) return; const old=svg.querySelector("#atLayer"); if(old) old.remove();
    svg.classList.toggle("at-pale", !!p && p.etat==="toi"); if(!p || p.etat==="question") return;
    const NS="http://www.w3.org/2000/svg", lay=document.createElementNS(NS,"g"), plein=p.etat==="toi", R=(window._FW||50)===80?23:18; lay.id="atLayer"; lay.setAttribute("pointer-events","none");
    svg.querySelectorAll("g.note-hit").forEach(n=>{ if((((+n.getAttribute("data-midi"))%12)+12)%12!==p.pc) return; const c0=n.querySelector("circle"); if(!c0) return;
      const c=document.createElementNS(NS,"circle"); c.setAttribute("cx",c0.getAttribute("cx")); c.setAttribute("cy",c0.getAttribute("cy")); c.setAttribute("r",R); c.setAttribute("fill",plein?"#ff8a2b":"none"); c.setAttribute("stroke",plein?"#ffd9b8":"#ff8a2b"); c.setAttribute("stroke-width",plein?3:4); lay.appendChild(c);
      if(plein){ const t=document.createElementNS(NS,"text"); t.setAttribute("x",c0.getAttribute("cx")); t.setAttribute("y",c0.getAttribute("cy")); t.setAttribute("text-anchor","middle"); t.setAttribute("dominant-baseline","central"); t.setAttribute("font-size",R===23?17:14); t.setAttribute("font-weight","800"); t.setAttribute("fill","#2b1200"); t.textContent=p.nom; lay.appendChild(t); } });
    const live=svg.querySelector("#soloLiveLayer"); if(live) svg.insertBefore(lay, live); else svg.appendChild(lay); }
  function regler(v){ _gridAToi=!!v; if(v){ _gridRafOn=false; if(window._rafG) window._rafG.effacer(); if(typeof _soloReset==="function") _soloReset(); }
    if(typeof renderFretboard==="function") renderFretboard(); maj(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); }
  return {phase, maj, regler};
})();
function _rgcInterrupteurs(gr,card){''')
r('.rfg-manche svg{display:block;margin:0 auto;}','''.rfg-manche svg{display:block;margin:0 auto;}
.at-orange{border-color:#ff8a2b !important;color:#ffb27a !important;font-weight:700;}   /* v1821 : 🎤 À toi */
.at-orange.on{background:#ff8a2b !important;color:#2b1200 !important;}
.at-aide{flex:1 1 100%;font-size:.85rem;line-height:1.4;color:#c9d3e6;padding:2px 4px 6px;}
#boardScaleNow[data-atoi]::after{content:"  " attr(data-atoi);color:#ffb27a;font-weight:700;white-space:nowrap;margin-left:.5em;}
#boardScaleNow.at-moi::after{color:#2b1200;background:#ff8a2b;border-radius:999px;padding:.12em .6em;}
svg#board.at-pale g.note-hit{opacity:.32;}''')
r('>v1820 · 23/12</div>','>v1821 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
