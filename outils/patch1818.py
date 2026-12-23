# python3 outils/patch1818.py [base v1817] — première Bossa réécrite, « Le IV qui s'assombrit » (v1818) : balancement bossa gardé, doigts détachés (bossaNet), contrebasse, sax et guitare claire écrits
import sys; sys.path.insert(0,'outils')
from recette import *
NIV="-4.2,12.6,11.2,0.5,1.7".split(',')
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'''} else {
aigus.forEach((m,i)=>playGuitarMidi(m, 0.85*beatSec, t0+i*0.003, vel(0.38,beat)));
}''','''} else {
const _bn=(_isGrid && g===G.guitar && typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.bossaNet) || null;   // v1818 — bossaNet:{doigts, long, rel} en temps : les doigts se relèvent tôt ; le dernier accord de la 2e mesure du motif sonne
if(_bn){ const d=((barIdx|0)%2===1 && beat===2.5) ? _bn.long : _bn.doigts; _coupNet=true; _coupNetRel=_bn.rel||0.04;
  try{ aigus.forEach((m,i)=>playGuitarMidi(m, Math.max(0.04, d*beatSec-_coupNetRel), t0+i*0.003, vel(0.42,beat))); } finally{ _coupNet=false; } }
else aigus.forEach((m,i)=>playGuitarMidi(m, 0.85*beatSec, t0+i*0.003, vel(0.38,beat)));
}''')
def lab(tierce,app): return [[0,0,1.3],[1.5,0,.4],[2,7,1.3],[3.5,app,.4]],[[0,0,1.2],[1.5,0,.4],[2,7,.9],[3,tierce,.4],[3.5,app,.4]]
MIB=([[0,0,1.3],[1.5,0,.4],[2,-5,1.3],[3.5,-5,.4],[4,0,1.3],[5.5,0,.4],[6,-5,1.3],[7.5,-8,.4]],[[0,0,1.2],[1.5,0,.4],[2,-5,.9],[3,-3,.4],[3.5,-1,.4],[4,0,1.2],[5.5,0,.4],[6,-5,.9],[7,-6,.4],[7.5,-8,.4]])
A=[("Abmaj7","4-x-5-5-4-x","G#:3",4,'',lab(4,0)),("Abm6","4-x-3-4-4-x","G#:melodicMinor:0",4,'',lab(3,6)),("Ebmaj9","x-6-5-7-6-x","D#:0",8,'',MIB)]*2
T1=['.5 A#4 .5|1 C5 2.5 v','.5 A#4 .5|1 B4 2.5 v','0 A#4 2.5 v|3 C5 .5|3.5 D5 .5|4 F5 1|5.5 D5 .5|6 C5 .5|6.5 A#4 1.5','.5 G5 .5|1 D#5 .5|1.5 C5 2 v','.5 F5 .5|1 D#5 .5|1.5 B4 2 v','.5 C5 .5|1 D5 .5|1.5 F5 .5|2 G5 2 v|4.5 F5 .5|5 D5 .5|5.5 C5 .5|6 A#4 1.5']
T2=['0 D#5 .5|.5 G5 .5|1.5 F5 .5|2 C5 1.5 v','0 D#5 .5|.5 F5 .5|1.5 C#5 .5|2 B4 1.5 v','.5 D5 .5|1 C5 .5|1.5 A#4 2 v|4 D5 .5|4.5 F5 .5|5 A#5 .5|5.5 G5 2 v','.5 F5 .5|1 G5 1.5 v|3 D#5 .5|3.5 C5 .5','.5 F5 .5|1 G#5 1.5 v|3 D#5 .5|3.5 B4 .5','0 A#4 1|1.5 D5 .5|2 F5 1.5 v|4 G5 .5|4.5 F5 .5|5 D5 .5|5.5 A#4 2 v']
g=grille("bossa-vamp-iv",entete('lecons:{couleurs:2}, root:"D#", scale:"D#:0",',NIV,'bossaNet:{doigts:0.42, long:1.2, rel:0.04}, '),"Le IV qui s'assombrit",128,"bossa",
 "Le geste : Lab maj7, puis Lab m6, la basse ne bouge pas, deux doigts reculent ; puis Mib maj9. La mélodie suit le doigt qui s'assombrit : Do, Dob, et elle se repose sur le Sib. Pour improviser : Lab lydien, Lab mineur mélodique, puis Mib ionien.",
 A,[list(zip("ssgggs",map(L,T1))),list(zip("ggsssg",map(L,T2)))])
s=poser(s,"bossa-vamp-iv",g,"première Bossa réécrite ; doigts détachés, contrebasse, sax et guitare claire","le IV qui s'assombrit — la première Bossa écrite ; la mélodie suit le doigt, Do, Dob, Sib (Bossa)",1818)
s=s.replace('>v1818 · 22/12</div>','>v1818 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print("ok")
