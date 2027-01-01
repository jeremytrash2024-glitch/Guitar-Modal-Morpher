# python3 outils/patch2002.py [base v2001] — v2002 : traits nets partout (Jérémy, 01/01 : « Oui »). Le moteur reconnaît un trait tout seul : trois notes de Solo ou plus à moins de 0,17 s l'une de l'autre, écrites, improvisées ou en Rafales.
# Dans un trait, chaque note attaque tout de suite et se tait quand la suivante arrive ; la note d'arrivée attaque net aussi. Guitare saturée (et guitare 2) : petit accent, comme dans Becker ; claire, folk, nylon : sans accent. traitNet:false = une grille qui n'en veut pas.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const _net=!!(_activeGrid && _activeGrid.traitNet) && _trBrut<9, _vite=_net && _trBrut<0.17, _pose=_net && !_vite && Math.abs(t-_trFin)<0.05; if(_vite) _trFin=t+_trBrut;',
 'const _net=_trBrut<9 && !(_activeGrid && _activeGrid.traitNet===false), _vite=_net && _trBrut<0.17, _tv=_pedSource==="solo"?0:1, _pose=_net && !_vite && Math.abs(t-_trFin[_tv])<0.05, _acc=(id==="saturee" || _tv) ? 1 : 0; if(_vite) _trFin[_tv]=t+_trBrut;')
s=rep(s,'_vite ? _trBrut/0.96+0.002 : tenueMax','_vite ? Math.min(_trBrut+0.006, tenueMax) : tenueMax')
s=rep(s,'lvl*(_vite?1.9:1.3),t+0.003); g.gain.setTargetAtTime(lvl*(_vite?1.25:1),t+0.010,0.018);','lvl*(!_acc?1:_vite?1.9:1.3),t+0.003); g.gain.setTargetAtTime(lvl*(_acc&&_vite?1.25:1),t+0.010,0.018);')
s=rep(s,'lvl*(_vite?1.25:1),t+tenue)','lvl*(_acc&&_vite?1.25:1),t+tenue)')
s=rep(s,'/* v2001 : _trBrut = durée écrite de la note de Solo ou de guitare 2 (s), 9 = autre chose ; _trFin = fin du dernier trait ;','/* v2001, v2002 : _trBrut = temps jusqu\'à la note suivante dans un trait de Solo ou de guitare 2 (s), 1 = note de mélodie hors trait, 9 = autre chose ; _traitDe range les notes de Solo d\'une mesure ; _trFin = fin du dernier trait (Solo, guitare 2) ;')
s=rep(s,'let _trBrut=9, _trFin=-9;','''let _trBrut=9, _trEcart=1; const _trFin=[-9,-9];
function _traitDe(evs, beatSec, t0){ try{ const L=evs.filter(e=>!e.echo).sort((a,b)=>a.beat-b.beat), E=L.map((e,i)=>L[i+1]?(L[i+1].beat-e.beat)*beatSec+(L[i+1].lag||0)-(e.lag||0):e.dur*beatSec), ok=x=>x>0.02 && x<0.17; for(let i=0;i<L.length;){ if(!ok(E[i])){ i++; continue; } let j=i; while(j<L.length && ok(E[j])) j++; if(j-i>=3 || (i===0 && Math.abs(t0+L[0].beat*beatSec-_trFin[0])<0.05)) for(let k=i;k<j;k++) L[k].trait=E[k]; i=j; } }catch(e){} }''')
s=rep(s,'_trBrut=(_pedSource==="solo")?(duration||0.4):9;','_trBrut=(_pedSource==="solo")?_trEcart:9;')
s=rep(s,'evs.forEach(e=>{const rel=Math.max(0.09,relBase+e.beat*beatSec+','_traitDe(evs, beatSec, barStart);   // v2002\nevs.forEach(e=>{ _trEcart=e.trait||1; const rel=Math.max(0.09,relBase+e.beat*beatSec+')
s=rep(s,'_geste=null; window._aToiNote=false; } /* v1299 : le Solo joue sa guitare','_geste=null; window._aToiNote=false; _trEcart=1; } /* v1299 : le Solo joue sa guitare')
s=rep(s,'nappeDb:2, traitNet:true','nappeDb:2')
s=rep(s,'>v2001 · 01/01</div>','>v2002 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
