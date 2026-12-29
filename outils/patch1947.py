# python3 outils/patch1947.py [base v1946] — v1947 : « la ronde des six » (Jérémy : « Il faut changer le Fa# mineur. Solos trop forts et pas assez humains »).
# 1. Fa# m du pont : x-x-4-6-7-5 (forme de Ré m montée de 4 cases) au lieu de x-9-7-6-7-x. 2. Solo et Phrase environ 3 dB plus bas. 3. Mélodies réécrites avec des gestes de main (tiré½, lâché½, glissé½, fantôme) et des respirations.
# 4. Moteur : option de grille jeuVivant:true — notes longues un peu en retard, notes de passage plus douces, vibrato qui arrive tard et change à chaque fois. Sans l'option, rien ne change.
import sys,re,json; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:2.4, basseDb:-7.2, basseHarmoniques:-12, soloDb:-7.3, phraseDb:6, jeuVivant:true'   # mesurés
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
MOTS={'v':'vib','t':'tiré½','T':'tiré','l':'lâché½','g':'glissé½','G':'glissé','f':'fantôme','F':'fort'}
def P(txt):
    o=[]
    for x in txt.split('|'):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(MOTS[z] for z in a[3:])] if len(a)>3 else []))
    return o
def B(t): return [[float(y) if '.' in y else int(y) for y in x.split(',')] for x in t.split()]
def N(*n): return [[i,x,.9] for i,x in enumerate(n)]
def W(l,i,x,y): return l[:i]+[[i,x,.5],[i+.5,y,.4]]+l[i+1:]
def R(*m): return json.dumps(list(m),separators=(',',':'))
def RR(a,b): return 'riff:%s, riff2:%s, '%(a,b)
K="A:hungarianMinor:2"
def b1(x,y): return B(f"0,0,1.4 1.5,0,.4 2,{x},.9 3,{y},.9")
def b2(x,y): return B(f"0,0,.9 1,0,.4 1.5,0,.4 2,{x},.9 3,{y},.9")
def deux(f,x,y,z,w): return f(x,y)+[[t+4,n,d] for t,n,d in f(z,w)]
L=[("F/A","5-x-7-5-6-x",4,(-4,-1),'.5 A4 .5|1 C5 2 g v|3.5 A4 .25 f','0 F5 .5|.5 A5 .5 t|1 C6 1.75 g v|3.25 A5 .25 f|3.5 C6 .5'),
   ("Aaug","5-x-7-6-6-x",4,(-4,4),'0 C#5 1.75 t v|2.5 F5 .5|3 G#5 .25|3.25 A5 .75','0 C#6 1.5 t v|1.75 A5 .5|2.25 F5 .75|3.25 A5 .25|3.5 C#6 .5'),
   ("Dm/A","5-x-7-7-6-x",4,(5,3),'0 D6 1.5 t v|2 C#6 .5|2.5 A5 .5|3 F5 .75','0 D6 1.75 t v F|2 C#6 .25|2.25 A5 .25|2.5 F5 1 v'),
   ("D/A","5-x-7-7-7-x",4,(5,4),'.5 A4 .5|1 D5 .5|1.5 F#5 1.75 t v','.5 D6 .5|1 A5 .5|1.5 F#5 1.25 t v|3 A5 .5|3.5 D6 .5'),
   ("F#m/A","5-x-7-6-7-x",4,(-3,-1),'0 C#5 .25 f|.25 F#5 .75|1 G#5 .5|1.5 A5 .5 t|2.25 C#6 1.5 t v','0 C#6 2 l v|2.25 A5 .5|2.75 G#5 .25|3 F#5 .75'),
   ("F#dim/A","5-x-7-5-7-x",4,(3,-1),'.25 C6 1.25 l v|1.75 A5 .5|2.25 F#5 1 v|3.5 G#5 .25 f|3.75 A5 .25 f','.5 F#5 .5|1 A5 .5|1.5 C6 1.5 l v|3.25 A5 .25|3.5 G#5 .5'),
   ("F#m","x-x-4-6-7-5",8,(7,3,3,-1),'.5 F#5 .5|1 A5 .5|1.5 C#6 2.5 t v|4.5 A5 .5|5 G#5 .5|5.5 F#5 1.5 v','0 A5 .25|.25 C#6 .25|.5 D6 .5|1 F#6 2.5 t v F|4 D6 .5|4.5 C#6 1 l v|5.75 A5 .5|6.25 F#5 1.25 v'),
   ("F","x-8-7-5-6-x",8,(4,7,7,8),'.5 A4 .5|1 C5 .5|1.5 F5 .5|2 A5 2 t v|4.5 C6 1.25 v|5.75 A5 .5|6.25 F5 1.25 v','1 C6 .5|1.5 F6 1.5 v|3.25 D6 .5|3.75 C6 .25|4 A5 1.5 t v|6 C6 1.25 v'),
   ("Dm","x-5-7-7-6-x",8,(-5,-9,-5,0),'1 F5 .5|1.5 A5 .5|2 D6 2.5 t v|5 C#6 .25|5.25 D6 .25|5.5 C#6 .5|6 A5 1.25 v','.5 D6 .5|1 F6 1 v|2.25 D6 .5|2.75 C#6 .25|3 D6 1.5 t v|5 A5 .5 t|5.5 F5 .5|6 D5 1.5 v'),
   ("C#aug","x-4-7-6-6-x",8,(-4,-8,-4,-5),'.5 C#6 1.75 t v|2.5 A5 .5|3 G#5 .5|3.5 F5 1.5 v|5.5 G#5 .5|6 A5 .5|6.5 C#5 1 v','.5 F5 .5|1 A5 .5|1.5 C#6 2.5 t v|4.5 A5 .5 l|5 G#5 .5|5.5 F5 .5|6 C#5 1.25 v')]
bs=lambda f,q: f(*q) if len(q)==2 else deux(f,*q)
OG=grille("prog-echhong-ionien-5-2",'lecons:{immobile:3, voicings:3, modal:2}, root:"A", scale:"A:hungarianMinor:2", fondamentale:"nom", feel:"droit", intro:1, batterieDes:6, voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, '+NIV+',   /* v1946-1947 */',
 "La ionien #5 #2 — la ronde des six (Échelle hongroise 2/7)",96,"progArp4",
 "Le geste : dans la ronde, un seul doigt bouge à chaque accord, et le La reste en bas. Puis vient le pont : la main continue ses petits pas, et c'est la basse qui descend, Fa#, Fa, Ré, Do#, avant de rentrer sur le La. Pour improviser : La ionien #5 #2 partout (La Do Do# Ré Fa Fa# Sol#). Tiens la note qui vient de bouger.",
 [(n,v,K,b,"",(bs(b1,q),bs(b2,q))) for (n,v,b,q,m1,m2) in L],[list(zip('sssgggsgsg',[P(x[4]) for x in L])),list(zip('gggsssgsgs',[P(x[5]) for x in L]))])
i=s.index('{id:"prog-echhong-ionien-5-2"'); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'"v1946 : La ionien','"v1947 : La ionien')
# --- le jeu vivant (option de grille) ---
s=rep(s,"function _gesteDe(mots){",'''/* v1947 — JEU VIVANT (option jeuVivant:true d'une grille ; Jérémy : « solos pas assez humains »). N = notes d'un accord [temps, durée, midi], i = la note, bs = secondes par temps, gr = graine du passage.
   La note longue arrive 18 à 34 ms après le temps et porte ; les notes de passage sont plus douces, un peu plus fortes en montant, encore plus douces quand elles sont liées ; la note tient jusqu'à la suivante ; le vibrato attend, puis varie de vitesse et de largeur. */
function _vieLag(n, gr){ const r=_soloRand(_soloHash(gr+":"+n[0]+":"+n[2])); return n[1]>=1 ? 0.018+0.016*r : (r-0.5)*0.014; }
function _vie(N, i, bs, gr){
  const n=N[i], av=N[i-1], ap=N[i+1], r=_soloRand(_soloHash("v"+gr+":"+n[0]+":"+n[2])), r2=_soloRand(_soloHash("w"+gr+":"+n[0]+":"+n[2]));
  const lag=_vieLag(n,gr), lie=!!(av && Math.abs(av[0]+av[1]-n[0])<1e-3), suit=!!(ap && Math.abs(n[0]+n[1]-ap[0])<1e-3);
  const v=n[1]>=1 ? 0.96+0.1*r : 0.7+(av && n[2]>av[2] ? 0.12 : 0)-(lie && Math.abs(n[2]-av[2])<=2 ? 0.08 : 0)+0.08*r;
  return {lag, v, dur:Math.max(0.06, n[1]*bs+(suit ? _vieLag(ap,gr)-lag : -0.02)), f:4.7+0.9*r2, amp:0.3+0.2*r, deb:Math.min(0.45, 0.32*n[1]*bs)};
}
var _vieG=null;
function _gesteDe(mots){''')
s=rep(s,'if(mots.includes("vib")) g.vib=true;','if(mots.includes("vib")){ g.vib=true; if(_vieG) Object.assign(g,_vieG); }')
s=rep(s,"const deb=t0+0.1, fin=t+tenue, f=5.2, amp=0.5, monte=0.35;","const deb=t0+(G.deb||0.1), fin=t+tenue, f=G.f||5.2, amp=G.amp||0.5, monte=0.35;")
s=rep(s,"lfo.frequency.value=5.6; const lg=","lfo.frequency.value=(G && G.f)||5.6; const lg=")
s=rep(s,"const large=!!(G && G.vib), dv=large?0.25:0.4;","const large=!!(G && G.vib), dv=(large && G.deb)||(large?0.25:0.4), prof=(large && G.amp) ? G.amp*80 : (large?38:14);")
s=rep(s,"lg.gain.linearRampToValueAtTime(large?38:14, t+","lg.gain.linearRampToValueAtTime(prof, t+")
s=rep(s,"const relBase=barStart-audioCtx.currentTime;\nif(_gridRafOn","""if(gr && gr.jeuVivant && _soloMode==="ecrit" && !_at && !_gridRafOn){ const N=((_tour2?ch.soloEcrit2:ch.soloEcrit)||[]).map(n=>[n[0],n[2],_soloNoteMidi(n[1])]), db=(typeof debutDansAccord==="number")?debutDansAccord:barDansAccord*barBeats;   // v1947
  evs.forEach(e=>{ const i=N.findIndex(n=>Math.abs(n[0]-db-e.beat)<1e-3 && n[2]===e.midi); if(i<0) return; const w=_vie(N,i,beatSec,"g"+chordIdx); e.lag=w.lag; e.vel*=w.v; e.dur=w.dur/beatSec; if(e.geste && e.geste.vib) e.geste=Object.assign({},e.geste,{f:w.f,amp:w.amp,deb:w.deb}); }); }
const relBase=barStart-audioCtx.currentTime;\nif(_gridRafOn""")
s=rep(s,"evs.forEach(e=>{const rel=Math.max(0.09,relBase+e.beat*beatSec+_swingLag(e.beat,beatSec,ch));","evs.forEach(e=>{const rel=Math.max(0.09,relBase+e.beat*beatSec+_swingLag(e.beat,beatSec,ch)+(e.lag||0));")
s=rep(s,'''_phraseDe(gr, _aToiActif(gr) ? 0 : _tourP).forEach(([m,t,d,g])=>{
if(t<s-1e-6 || t>=s+chordBeats-1e-6) return;
try{ _phraseNote(''','''const _pN=_phraseDe(gr, _aToiActif(gr) ? 0 : _tourP), _pV=gr.jeuVivant ? _pN.filter(x=>x[1]>=s-1e-6 && x[1]<s+chordBeats-1e-6).map(x=>[x[1],x[2],x[0]]) : null;   // v1947
_pN.forEach(([m,t,d,g])=>{
if(t<s-1e-6 || t>=s+chordBeats-1e-6) return;
if(_pV){ const w=_vie(_pV,_pV.findIndex(x=>x[0]===t),beatSec,"p"+chordIdx); _vieG={f:w.f,amp:w.amp,deb:w.deb}; try{ _phraseNote(m, startTime+(t-s)*beatSec+_swingLag(t-s,beatSec,_acc)+w.lag, w.dur, 0.2*_nuance(g)*w.v, g); }catch(e){} finally{ _vieG=null; } return; }
try{ _phraseNote(''')
s=rep(s,'>v1946 · 29/12</div>','>v1947 · 29/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
