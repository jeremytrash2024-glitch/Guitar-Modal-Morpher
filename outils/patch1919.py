# python3 outils/patch1919.py [base v1918] — v1919 : la pompe coupe net, sur toutes les grilles en pompe (Jérémy, sur La dorien #4 : « le tchik ne s'arrête pas assez net » ; oui pour les 12 autres).
# Cause : le tchik demandait 0,065 s, playGuitarMidi impose 0,2 à 0,3 s (plancher, puis × 1,8) ; le boum aussi était allongé × 1,8 et sonnait encore pendant le silence du tchik.
# Maintenant les deux durent ce qui est écrit (_coupNet, comme les coups nets de v1771). Les quatre styles (Trad, Sèche, Swing, Moderne) s'entendent enfin différemment.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'''const t0=rel(beat);
if(kind==="boum"){
if(ps.grace && beat>0){ // coup de grâce : notes aiguës, très bref, juste avant le boum
voicingMidi.slice(2).forEach((m,i)=>playGuitarMidi(m,0.05,t0-0.065+0.004*i,vel(0.40,beat)));
}
const v=vel(0.68,beat);
voicingMidi.forEach((m,i)=>playGuitarMidi(m,ps.boum*beatSec,t0+0.012*i,v));
} else { // tchik : accord étouffé, très court
const v=vel(0.58,beat);
voicingMidi.forEach((m,i)=>playGuitarMidi(m,ps.tchik,t0+0.003*i,v));
}
});''','''if(beat>=_barBeats-1e-6) return;
const t0=rel(beat); _coupNet=true;   // v1919 : le boum et le tchik durent ce qui est écrit (avant : plancher, puis × 1,8 ; le tchik traînait et le boum couvrait son silence)
try{
if(kind==="boum"){
if(ps.grace && beat>0){ // coup de grâce : notes aiguës, très bref, juste avant le boum
_coupNetRel=0.015; voicingMidi.slice(-3).reverse().forEach((m,i)=>playGuitarMidi(m,0.04,t0-0.075+0.004*i,vel(0.32,beat)));
}
const v=vel(0.68,beat), n=ps.net; _coupNetRel=0.045;   // net : la corde grave devant, le reste plus léger et plus court
voicingMidi.forEach((m,i)=>playGuitarMidi(m,Math.max(0.04,(n&&i?0.6:1)*ps.boum*beatSec-(n?0:0.045)-0.012*i),t0+(n?0.009:0.012)*i,v*(n?(i?0.6:1.15):1)));
} else { // tchik : toutes les cordes d'un coup, main gauche relevée aussitôt
_coupNetRel=0.022; const v=vel(ps.net?0.66:0.62,beat);
voicingMidi.forEach((m,i)=>playGuitarMidi(m,ps.tchik,t0+0.0025*i,v*(ps.net&&!i?0.7:1)));
} } finally{ _coupNet=false; _coupNetRel=0.06; }
});''')
s=rep(s,'const ps=(typeof _pompeStyle!=="undefined" && POMPE_STYLES','const ps=(g.pompe && g.pompe.net) ? g.pompe : (typeof _pompeStyle!=="undefined" && POMPE_STYLES')
s=rep(s,'boum:0.70, tchik:0.065, grace:false, tip:','boum:0.70, tchik:0.05, grace:false, tip:')
s=rep(s,'boum:0.28, tchik:0.05, grace:false, tip:','boum:0.28, tchik:0.04, grace:false, tip:')
s=rep(s,'boum:0.62, tchik:0.09, grace:true,  tip:','boum:0.62, tchik:0.06, grace:true,  tip:')
s=rep(s,'boum:0.45, tchik:0.12, grace:false, tip:','boum:0.45, tchik:0.09, grace:false, tip:')
s=rep(s,'>v1918 · 27/12</div>','>v1919 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
