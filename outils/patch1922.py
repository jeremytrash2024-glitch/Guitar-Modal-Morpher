# python3 outils/patch1922.py [base v1921] — v1922 : « Son allégé », un bouton visible dès l'accueil. Jérémy, sur tablette : « le son saute, ça hache régulièrement tout du long… ceux qui ont un portable low-cost ça va faire pareil » ;
# choix : un bouton seulement, « mais il faut qu'il soit visible au démarrage de l'application ». Mesuré (processeur bridé, audioCtx.playbackStats) : c'est le calcul du son en direct qui sature, pas l'écran.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'>v1921 · 27/12<','>v1922 · 27/12<')
# le moteur : lu une fois au démarrage, avant que le son naisse
s=rep(s,'function initAudio(){\n    if(!audioCtx){','''// v1922 — SON ALLÉGÉ (bouton de l'accueil, retenu pour cet appareil) : le son est calculé à 32 000 points par seconde au lieu de 48 000 (rien au-dessus de 16 kHz), avec deux fois plus de réserve,
// et les limiteurs qui tournent tout le temps ne calculent plus double. Les saturations de guitare gardent leur double calcul : sans lui, elles grésillent.
const _sonLeger=(()=>{ try{ return localStorage.getItem("gmmSonLeger")==="1"; }catch(e){ return false; } })(), _surech=_sonLeger?"none":"2x";
function initAudio(){
    if(!audioCtx){''')
s=rep(s,'try{ audioCtx=new _AC({latencyHint:0.15}); }catch(e){','try{ audioCtx=new _AC(_sonLeger?{latencyHint:0.3,sampleRate:32000}:{latencyHint:0.15}); }catch(e){')
for a,b in [('ws.curve=_courbeSecurite(); ws.oversample="2x";','ws.curve=_courbeSecurite(); ws.oversample=_surech;'),
            ('_limBatterie.oversample="2x";','_limBatterie.oversample=_surech;'),
            ("_lim.oversample='2x';","_lim.oversample=_surech;"),
            ('w.curve=c; w.oversample="2x"; const g=audioCtx.createGain(); g.gain.value=0.5; w.connect(g); g.connect(_taikoBus());','w.curve=c; w.oversample=_surech; const g=audioCtx.createGain(); g.gain.value=0.5; w.connect(g); g.connect(_taikoBus());'),
            ('sat.curve=_rudessCourbe.c; sat.oversample="2x";','sat.curve=_rudessCourbe.c; sat.oversample=_surech;')]: s=rep(s,a,b)
# c'est un réglage de l'appareil : il ne part pas dans la sauvegarde
s=rep(s,'sauf=k=>k===AVANT||k===DATE;','sauf=k=>k===AVANT||k===DATE||k==="gmmSonLeger";')
# l'accueil
s=rep(s,'#homeScreen .ac-tete,#homeScreen .ac-court,#acReprendre{display:none;}','''#homeScreen .ac-tete,#homeScreen .ac-court,#acReprendre,#acLeger{display:none;}
/* v1922 — Son allégé : dans la barre du titre (les 15 outils tiennent toujours en un écran) */
#homeScreen.ac #acLeger{display:flex;flex:none;align-items:center;gap:7px;height:44px;padding:0 9px;border:1px solid #2a3040;border-radius:12px;background:#12151d;color:#c9cedb;font-family:inherit;text-align:left;cursor:pointer;}
#acLeger b{font-size:min(.8rem,13.5px);font-weight:600;line-height:1.15;}
#acLeger>i{flex:none;position:relative;width:32px;height:20px;border-radius:10px;background:#3a4256;}
#acLeger>i::after{content:"";position:absolute;top:3px;left:3px;width:14px;height:14px;border-radius:50%;background:#c9cedb;}
#acLeger[aria-checked=true]{background:#234a9c;border-color:#3f78e8;color:#fff;}
#acLeger[aria-checked=true]>i{background:#7aa5ff;}
#acLeger[aria-checked=true]>i::after{left:15px;background:#fff;}
@media (max-width:480px){#homeScreen .ac-nom{font-size:min(.98rem,15.5px);line-height:1.05;}#homeScreen .ac-nom small{font-size:min(.7rem,11px);margin-top:0;}#acLeger br{display:inline;}}
@media (min-width:481px){#acLeger br{display:none;}}''')
s=rep(s,'  const R=document.createElement("button"); R.type="button"; R.id="acReprendre";','''  // v1922 — l'app repart d'elle-même : le son ne change de réglage qu'à sa naissance
  const A=document.createElement("button"); A.type="button"; A.id="acLeger"; A.setAttribute("role","switch"); A.setAttribute("aria-checked",_sonLeger?"true":"false"); A.setAttribute("aria-label","Son allégé, à activer si le son hache");
  A.innerHTML=(_sonLeger?"<b>Son <br>allégé</b>":"<b>Le son <br>hache ?</b>")+"<i></i>"; T.querySelector("#acAide").before(A);
  A.addEventListener("click",()=>{ const dire=x=>{ A.querySelector("b").innerHTML=x; }; try{ if(_sonLeger) localStorage.removeItem("gmmSonLeger"); else localStorage.setItem("gmmSonLeger","1"); }catch(e){ dire("Réglage <br>refusé"); return; }
    A.setAttribute("aria-checked",_sonLeger?"false":"true"); dire("Un <br>instant…"); setTimeout(()=>location.reload(),250); });
  const R=document.createElement("button"); R.type="button"; R.id="acReprendre";''')
open('essai/complet.html','w',encoding='utf-8').write(s)
