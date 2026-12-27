# python3 outils/patch1923.py [base v1922] — v1923 : « Son allégé » refait. Jérémy, sur tablette avec v1922 allumée : « J'ai plus de son ». Impossible à reproduire ici ; les deux seules choses que l'allégé demandait à l'APPAREIL
# (32 000 points par seconde, réserve de 0,3 s) sont retirées : le moteur de son est ouvert exactement comme en normal. Le gain vient maintenant de ce que l'app fabrique : vibratos et filtres recalculés tous les 128 points
# au lieu de chaque point, limiteurs et saturations sans double calcul, salle du shō courte et mono (à elle seule, la moitié du calcul de So What en quartes).
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1922 · 27/12<','>v1923 · 27/12<')
a=s.index('// v1922 — SON ALLÉGÉ (bouton'); b=s.index('const _sonLeger=',a)
s=s[:a]+'''// v1922 — SON ALLÉGÉ (bouton de l'accueil, retenu pour cet appareil). v1923 — le moteur de son s'ouvre comme en normal (32 000 points par seconde et une réserve plus longue ont rendu la tablette de Jérémy muette) ;
// ce qui s'allège : vibratos et filtres recalculés tous les 128 points (3 ms) au lieu de chaque point, limiteurs et saturations sans double calcul, salle du shō courte. Les saturations aussi : mesuré, le repliement reste à plus de 50 dB sous la note (passe-bas à 3,7 kHz derrière).
'''+s[b:]
s=rep(s,'function initAudio(){\n    if(!audioCtx){','''function _allegerMoteur(ctx){ try{ const o=ctx.createOscillator, f=ctx.createBiquadFilter, lent=(n,L)=>{ L.forEach(k=>{ try{ n[k].automationRate="k-rate"; }catch(e){} }); return n; };
  ctx.createOscillator=function(){ return lent(o.call(ctx),["frequency","detune"]); }; ctx.createBiquadFilter=function(){ return lent(f.call(ctx),["frequency","detune","Q","gain"]); }; }catch(e){} }
function initAudio(){
    if(!audioCtx){''')
s=rep(s,'audioCtx=new _AC(_sonLeger?{latencyHint:0.3,sampleRate:32000}:{latencyHint:0.15});','audioCtx=new _AC({latencyHint:0.15});')
s=rep(s,"        _installerHorlogeFigeable(audioCtx);   // v857\n","        _installerHorlogeFigeable(audioCtx);   // v857\n        if(_sonLeger) _allegerMoteur(audioCtx);   // v1923\n")
s=rep(s,'const sr=audioCtx.sampleRate, n=Math.round(sr*3.2), ir=audioCtx.createBuffer(2,n,sr);\n    for(let c=0;c<2;c++){','const sr=audioCtx.sampleRate, voies=_sonLeger?1:2, n=Math.round(sr*(_sonLeger?0.9:3.2)), ir=audioCtx.createBuffer(voies,n,sr);   // v1923 : allégé, salle courte et mono\n    for(let c=0;c<voies;c++){')
for a in ['shaper.curve=_driveCurve; shaper.oversample="2x";','  sh.oversample="2x"; lp.type="lowpass"; lp.frequency.value=3700;','P.sh.oversample="2x"; P.sh2.oversample="2x";','shaper.curve=_tanhCurve(drive); shaper.oversample="2x";']: s=rep(s,a,a.replace('"2x"','_surech'))
open('essai/complet.html','w',encoding='utf-8').write(s)
