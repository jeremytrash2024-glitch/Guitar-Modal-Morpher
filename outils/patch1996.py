# python3 outils/patch1996.py [base v1995] — v1996 : à l'arrêt (⏸ ou ■), plus aucun son ne revient. La mesure est préparée d'avance ; la sortie se rouvrait 0,75 s après l'arrêt et laissait passer les notes déjà en file (jusqu'à 1,5 s de musique).
# Les sources lancées pendant qu'une grille joue, et qui ont une fin prévue, sont notées ; stopGridPlay les coupe toutes. Les oscillateurs permanents (chorus, vibratos de bus) n'ont pas de fin prévue : jamais touchés.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const _GRID_AHEAD=0.60, _GRID_LOOK_MS=40;','''const _GRID_AHEAD=0.60, _GRID_LOOK_MS=40;
// v1996 — LA FILE DES NOTES : tout ce qui est lancé pendant une grille, pour pouvoir l'arrêter net
let _fileNotes=[];
[typeof AudioBufferSourceNode!=="undefined"&&AudioBufferSourceNode, typeof OscillatorNode!=="undefined"&&OscillatorNode].forEach(C=>{ if(!C) return;
  const deb=C.prototype.start, fin=C.prototype.stop;
  C.prototype.start=function(t){ const r=deb.apply(this,arguments);
    try{ if(_gridPlayOn && this.context===audioCtx){ this._debut=t||0; _fileNotes.push(this); if(_fileNotes.length>1500){ const n=audioCtx.currentTime; _fileNotes=_fileNotes.filter(x=>_finNote(x)>n); } } }catch(e){}
    return r; };
  C.prototype.stop=function(t){ this._finPrevue=t||(this.context?this.context.currentTime:0); return fin.apply(this,arguments); };
});
function _finNote(x){ return x._finPrevue!==undefined ? x._finPrevue : (x.buffer && !x.loop) ? x._debut+x.buffer.duration/Math.max(0.1,x.playbackRate?x.playbackRate.value:1) : Infinity; }   // Infinity = permanent (chorus, vibrato d'un bus)
function _fileCouper(){ if(!audioCtx) return; const n=audioCtx.currentTime; _fileNotes.forEach(x=>{ const f=_finNote(x); if(f===Infinity){ return; } if(f>n+0.03){ try{ x.stop(n+0.03); }catch(e){} } }); _fileNotes=_fileNotes.filter(x=>_finNote(x)===Infinity); }''')
s=rep(s,'_orguesCouper();   // v1993\n','_orguesCouper();   // v1993\n_fileCouper();   // v1996\n')
s=rep(s,'>v1995 · 31/12</div>','>v1996 · 31/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
