# python3 outils/patch1857.py [base v1856] — Mélodie harmonisée : les accords s'enchaînent sans trou (demande de Jérémy)
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# étape 2
r('playMidiNotes(choice.midis,"block",_voixEcran("cm","pad")); // accord choisi (contient la note de mélodie)\n}','_lie.accord(choice.midis, spd/1000, !_cmLoop && i===_cmMelody.length-1); // v1857 : il tient jusqu\'au suivant\n}')
r('_melSon.note(_cmMelody[i].midi, 0.02, 1.6, true);   // v1856','_melSon.note(_cmMelody[i].midi, 0.02, spd/1000+0.05, true);   // v1856')
r('_melSon.note(_cmMelody[i].midi, 0.02, 1.6); // pas','if(!_cmHold) _lie.accord([],0); _melSon.note(_cmMelody[i].midi, 0.02, spd/1000+0.05); // pas')
# de l'accord vers la mélodie (▶ jouait toujours la forme de base, même quand un autre doigté était choisi)
i=s.index('function _cmPlayChordSeq(){'); j=s.index('function _cmRenderSkipped(){',i); F=s[i:j]
a=F.index('const inst=INSTRUMENTS[appState.instrument];'); b=F.index('if(_cmHold){\nconst asc'); F=F[:a]+'const midis=_cmChordMidis(i).midis;\n'+F[b:]
a='playMidiNotes(midis,"block",_voixEcran("cm","pad"),1,holdSec);'; assert F.count(a)==1; F=F.replace(a,'_lie.accord(midis, spd/1000, !_cmLoop && i===_cmChordSeq.length-1);'); s=s[:i]+F+s[j:]
r('else playMidiNotes(midis,"block",_voixEcran("cm","pad"),1,holdSec);\n};\nplay();\n_cmLoopTimer','else _lie.accord(midis, spd/1000);\n};\nplay();\n_cmLoopTimer')
# étape 3 : tout le tour calé sur l'horloge du son, basses et accords tenus jusqu'au prochain
r('ev:[[0,"basse",1.5],[0,"mel",4],[1.5,"acc",.5]]','ev:[[0,"basse",4],[0,"mel",4],[1.5,"acc",2.5]]')
r('ev:[[0,"basse",1],[0,"mel",4],[1,"acc",.4],[2,"basse",1],[3,"acc",.4]]','ev:[[0,"basse",2],[0,"mel",4],[1,"acc",.9],[2,"basse",2],[3,"acc",.9]]')
i=s.index('  const tour=()=>{ _rcrSeq.forEach((c,i)=>{ const t0=i*bar'); j=s.index('  tour(); }',i)
s=s[:i]+'''  initAudio(); if(audioCtx.state!=="running") audioCtx.resume(); let T=audioCtx.currentTime+.06; const lier=_rcrEtape!=="Y"||_rcrRythme==="blocs", ici=t=>Math.max(0,(t-audioCtx.currentTime)*1000);   /* v1857 */
  const tour=()=>{ const L=[], T0=T; _rcrSeq.forEach((c,i)=>{ const t0=T0+i*bar, N=_rcrNotes(c,i);
      const ev=_rcrEtape==="R"?[[0,"basse",4],[0,"mel",4]]:_rcrEtape==="C"?[[0,"tout",4]]:RCR_RYT[_rcrRythme].ev;
      ev.forEach(([t,q,d])=>{ (q==="tout"?[...N.basse,...N.acc]:q==="mel"?[]:N[q]).forEach(m=>L.push([m,t0+t*beat,t0+Math.min(t+d,4)*beat])); });
      N.mel.forEach(m=>_melSon.note(m,t0-audioCtx.currentTime,bar+.05,true));
      _rcrTm.push(setTimeout(()=>{ document.querySelectorAll("#cmRcrCartes .rcr-carte").forEach((x,j)=>x.classList.toggle("now",j===i)); if(window._mel) _mel.sonne(i); },ici(t0))); });
    _lie.suite(L,lier); T=T0+n*bar;
    _rcrTm.push(setTimeout(()=>{ if(_rcrTm.length) { _rcrTm=_rcrTm.slice(-1); tour(); } },ici(T-.2))); };
'''+s[j:]
k=s.rindex('<style>/* v1854') if '<style>/* v1854' in s else 0; assert k
s=s[:k]+'<script>\n'+open('outils/lie1857/li.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('g.gain.setValueAtTime(v,t+d); g.gain.linearRampToValueAtTime(0,t+d+.12);','{ const e=d>1.2?.3:.12; d-=d>1.2?.1:0; g.gain.setValueAtTime(v,t+d); g.gain.linearRampToValueAtTime(0,t+d+e); }')
r('src.start(t,deb); src.stop(t+d+.15); const o={src,g}; voix.push(o);','src.start(t,deb); src.stop(t+d+.35); const o={src,g}; voix.push(o);')
r('d=Math.min(dur||1.4,(b.duration-deb)/r-.15), src=audioCtx.createBufferSource(), g=audioCtx.createGain(), v=','src=audioCtx.createBufferSource(), g=audioCtx.createGain(), v=')
r('/20)); \n' if 0 else 'src.buffer=b; src.playbackRate.value=r; g.gain.setValueAtTime(v,t); {','let d=Math.min(dur||1.4,(b.duration-deb)/r-.3); src.buffer=b; src.playbackRate.value=r; g.gain.setValueAtTime(v,t); {')
r('const db=fort?-25:-31;','const db=fort?-23:-31;')   # la mélodie un peu devant les accords tenus
r('>v1856 · 24/12</div>','>v1857 · 24/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
