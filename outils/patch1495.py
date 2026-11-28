import json,sys
src=open(sys.argv[1],encoding='utf-8').read(); orig=src
def rep(a,c):
    global src; assert src.count(a)==1,(a[:60],src.count(a)); src=src.replace(a,c)
rep('_nappeEtagere.connect(_amBus().piano);','_nappeEtagere.connect(_effaceVers(_amBus().piano));')
rep('_choeurBusNode.connect(_amBus().piano);','_choeurBusNode.connect(_effaceVers(_amBus().piano));')
rep('g.gain.value=TAIKO_GAIN; g.connect(_amBus().master);','g.gain.value=TAIKO_GAIN; g.connect(_effaceVers(_amBus().master));')
rep('let _gridTaikoOn=false, _taikoLock=null, _taikoBusNode=null, _taikoBruitBuf=null;',
 'let _gridTaikoOn=false, _taikoLock=null, _taikoBusNode=null, _taikoBruitBuf=null;\n'
 '/* v1495 : sur les grilles marquées effacer:true, la nappe, le chœur et le taiko baissent quand le Solo ou la Phrase joue, et remontent dans les silences (Jérémy : « quand j\'active taiko, nappe et chœur, ça se mélange ») */\n'
 'let _effaceNoeuds=[], _effacePlages=[], _effaceTimer=null, _effaceActif=false; const EFFACE_BAS=0.3;\n'
 'function _effaceVers(dest){ try{ let n=_effaceNoeuds.find(x=>x.dest===dest && x.g.context===audioCtx); if(n) return n.g; const g=audioCtx.createGain(); g.gain.value=1; g.connect(dest); _effaceNoeuds.push({dest:dest, g:g, cible:1}); return g; }catch(e){ return dest; } }\n'
 'function _effaceNote(t0,t1){ if(!_effaceActif) return; _effacePlages.push([t0-0.06, t1+0.12]); if(!_effaceTimer) _effaceTimer=setInterval(_effaceTic,30); }\n'
 'function _effaceTic(){ const now=audioCtx.currentTime; _effacePlages=_effacePlages.filter(p=>p[1]>now-0.5); const bas=_effaceActif && _gridPlayOn && _effacePlages.some(p=>p[0]<=now && now<p[1]); _effaceNoeuds.forEach(n=>{ const c=bas?EFFACE_BAS:1; if(n.cible!==c){ n.cible=c; try{ n.g.gain.cancelScheduledValues(now); n.g.gain.setTargetAtTime(c, now, bas?0.03:0.25); }catch(e){} } }); if(!bas && !_effacePlages.some(p=>p[1]>now)){ clearInterval(_effaceTimer); _effaceTimer=null; } }')
rep('if(_taikoLock===null){ _gridTaikoOn=_taikoAuto(gr); }',
    '_effaceActif=!!(gr && gr.effacer); _effacePlages=[];   // v1495\nif(_taikoLock===null){ _gridTaikoOn=_taikoAuto(gr); }')
rep('else playGuitarMidi(e.midi,e.dur*beatSec,rel,e.vel*_soloGain()*((ch&&ch.wah)?1.41:1)); }catch(err){}',
    'else playGuitarMidi(e.midi,e.dur*beatSec,rel,e.vel*_soloGain()*((ch&&ch.wah)?1.41:1)); _effaceNote(audioCtx.currentTime+rel, audioCtx.currentTime+rel+e.dur*beatSec); }catch(err){}')
rep('try{ _phraseDiag.n++; if(t<audioCtx.currentTime-0.005) _phraseDiag.tard++; }catch(e){}',
    'try{ _phraseDiag.n++; if(t<audioCtx.currentTime-0.005) _phraseDiag.tard++; _effaceNote(t, t+dur); }catch(e){}')
rep('{id:"rock-fadiese-en-haut", soloSon:"claire",','{id:"rock-fadiese-en-haut", effacer:true, soloSon:"claire",')
rep('{id:"rock-fadiese-hindou", soloSon:"claire",','{id:"rock-fadiese-hindou", effacer:true, soloSon:"claire",')
open(sys.argv[2],'w',encoding='utf-8').write(src)
ol=orig.split('\n'); nl=src.split('\n')
print(len(ol),len(nl))
