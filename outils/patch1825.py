# python3 outils/patch1825.py [base v1824] — Jérémy : « on : c'est moi qui joue ; off : c'est l'exemple qui joue ». Plus d'alternance entre les tours. 🎷 Exercice allume l'exercice, 🎤 À toi dit qui répond. L'exemple est toujours programmé derrière une porte (gain) : le bouton agit tout de suite, même au milieu d'une phrase, dans les deux sens
import sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# le son
r('if(_at){ if(window._aToi.joueur(gr,chordIdx)) return; const _ce','if(_at){ const _ce')
r('// v1821 : un tour montré, un tour au joueur','// v1825 : l\'exemple, toujours programmé ; la porte de _aToi le laisse passer ou non')
r('_pedSource="solo"; _geste=e.geste||null; if(!_tour2','_pedSource="solo"; _geste=e.geste||null; window._aToiNote=_at; if(!_tour2')
r('_pedSource="rythme"; _geste=null; } /* v1299','_pedSource="rythme"; _geste=null; window._aToiNote=false; } /* v1299')
r('if(_gridPlayOn&&_gridSoloOn)_soloShowFret(e.midi);','if(_gridPlayOn&&(_at?(_aToiActif(gr)&&!window._aToi.moi()):_gridSoloOn))_soloShowFret(e.midi);')
r('{ _guitEchPrepare(id); return false; }\n  const m=Math.round(midi); let best','{ _guitEchPrepare(id); return !!(window._aToiNote && window._aToi.moi()); }\n  const m=Math.round(midi); let best')
r('src.connect(g); g.connect(_guitEchEntree(id,dest)); src.start(t,deb);','src.connect(g); g.connect(window._aToiNote ? window._aToi.porte(_guitEchEntree(id,dest)) : _guitEchEntree(id,dest)); src.start(t,deb);')
# l'état
i=s.index('  let ex=true; try{ ex=localStorage'); j=s.index('  const TXT={question:"🎷 question"'); s=s[:i]+'''  let _moi=false; try{ _moi=localStorage.getItem("gmmAToiEx")==="0"; }catch(e){}   // v1825 : 🎤 À toi — vrai = le joueur répond, faux = l'exemple joue ; à chaque tour
  let P={ctx:null, m:new Map()};   // les portes de l'exemple, une par sortie
  function porte(dest){ if(P.ctx!==audioCtx) P={ctx:audioCtx, m:new Map()}; let g=P.m.get(dest); if(!g){ g=audioCtx.createGain(); g.gain.value=_moi?0:1; g.connect(dest); P.m.set(dest,g); } return g; }
  function moi(v){ if(v===undefined) return _moi; _moi=!!v; try{ localStorage.setItem("gmmAToiEx", _moi?"0":"1"); }catch(e){}
    if(P.ctx && P.ctx===audioCtx) P.m.forEach(g=>{ const t=audioCtx.currentTime; g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(_moi?0:1, t, 0.012); });
    if(_moi) document.querySelectorAll("#board .solo-live-note").forEach(n=>n.remove());
    maj(); if(typeof _gridSyncToggles==="function") _gridSyncToggles(); return _moi; }
'''+s[j:]
r('i=((_gridAudibleIdx|0)%L+L)%L, moi=joueur(g,((_gridTourAudible|0)+(g.intro|0))*L+i), rep=','i=((_gridAudibleIdx|0)%L+L)%L, rep=')
r('{etat:rep?(moi?"toi":"exemple"):(moi?"prepare"','{etat:rep?(_moi?"toi":"exemple"):(_moi?"prepare"')
r(' EX[ci]=ex; F.push(',' F.push(')
r('rep=!!g.aToi[i], moi=joueur(g,f.ci), k=i+(rep&&moi?','rep=!!g.aToi[i], k=i+(rep&&_moi?')
r('R.className=rep?(moi?"toi"','R.className=rep?(_moi?"toi"')
r('planifier, joueur, exemples};','planifier, moi, porte, portes:()=>[...P.m.values()]};')
# les boutons
r('const ba=mk("🎤 À toi",','const ba=mk("🎷 Exercice",')
i=s.index('    ad.textContent="Le sax joue une phrase.'); j=s.index('\n',i); s=s[:i]+'''    ad.textContent="Le sax joue une phrase. On reprend son rythme avec d'autres notes du mode, et la note longue tombe sur l'orange. "+(window._aToi.moi()?"C'est toi qui réponds.":"L'exemple répond ; appuie sur À toi pour prendre sa place."); };'''+s[j:]
r('const be=mk("👂 Exemples",()=>window._aToi.exemples(),v=>window._aToi.exemples(v)); be.id="aToiEx";','const be=mk("🎤 À toi",()=>window._aToi.moi(),v=>window._aToi.moi(v)); be.id="aToiMoi";')
r('ab.id="cpAToi"; ab.textContent="🎤 À toi";','ab.id="cpAToi"; ab.textContent="🎷 Exercice";')
r('xb.id="cpAToiEx"; xb.textContent="👂 Exemples";   // v1824','xb.id="cpAToiMoi"; xb.textContent="🎤 À toi";   // v1825')
r('const v=window._aToi.exemples(); xb','const v=window._aToi.moi(); xb')
r('window._aToi.exemples(!window._aToi.exemples()); paintX();','window._aToi.moi(!window._aToi.moi()); paintX();')
r('>v1824 · 23/12</div>','>v1825 · 23/12</div>')
assert '.exemples(' not in s and 'joueur(' not in s
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
