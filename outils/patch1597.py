# v1597 — « Vérifier que tout est accessible pour quelqu'un d'étranger à l'application » (Jérémy, 04/12).
# Audit des 13 cartes de l'accueil ; Jérémy a choisi de tout corriger (A, B, C) et l'accueil rangé par usage.
# A. Mauvais endroits : Triades & quartes ouvre Paires seul ; Chercher sans « ← Parcours » ni bandeau du morphing ;
#    Magic sans légende, barre ni bandeau du morphing.
# B. Accueil rangé en 4 groupes (Jouer, Comprendre, S'entraîner, Outils) ; carte Étude modale réécrite ;
#    les flèches ← disent « ← Accueil ».
# C. Mots d'initié expliqués : modes de l'Entraînement (3nps, Sweep, Skip, Duo…), koto, RCR, Barry Harris, Pédale et
#    Groupe des Couleurs modales, cadenas de la Mémoire d'oreille ; nom de progression qui n'est plus coupé.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)

rep('<span class="hc-desc">Morphing de modes, chaîne modale, entraînement 3nps et quiz de théorie.</span>',
    '<span class="hc-desc">Entends et vois ce qui change d\'un mode à l\'autre, en 4 étapes : choisir deux modes, les écouter, voir la note qui bouge, improviser dessus.</span>')
rep("Les 13 cordes du koto en kumoi-jōshi, à pincer",
    "Les 13 cordes du koto, accordées en kumoi-jōshi (un accord japonais à 5 notes, sombre), à pincer")
rep("avec la couleur que chacune apporte. Référence de coloriste.",
    "avec la couleur que chacune apporte. Pour choisir la couleur de ton solo.")
rep('<span class="cmx-titre">Arranger (RCR)</span>', '<span class="cmx-titre">Arranger (RCR : Racine, Chord, Rythme)</span>')
rep("'Prochain mode quand 8 des 10 dernières réponses sont bonnes : '",
    "'🔒 Le mode suivant s\\'ouvre quand 8 de tes 10 dernières réponses sont bonnes : '")

CSS=r'''<style>/* v1597 — nouveau venu */
.back-fab{width:auto !important;min-width:52px;padding:0 16px;border-radius:26px !important;font-size:.95rem !important;font-weight:600;gap:6px;}
body.etude-sousvue #appBackBtn{display:none !important;}
body.etude-sousvue #boardScaleNow{display:none !important;}
body.mode-magic #neckHead .legend, body.mode-magic #boardMorphProg, body.mode-magic #boardScaleNow{display:none !important;}
.home-groupe{font-size:.78rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#f5c518;opacity:.9;margin:10px 4px -8px;}
.home-groupe:first-child{margin-top:0;}
#modalColorRoot{min-width:0 !important;max-width:84px !important;width:84px !important;flex:0 0 84px !important;}
.gmm-explique{font-size:.8rem;color:var(--text-dim,#9aa3b5);line-height:1.4;margin:2px 2px 10px;}
.gmm-explique b{color:var(--text,#e8eef8);}
</style>
'''
JS=r'''<script>/* v1597 — NOUVEAU VENU : accueil rangé par usage, retours qui disent où ils mènent, mots d'initié expliqués. */
(function(){
const $=id=>document.getElementById(id);
/* B — l'accueil en 4 groupes */
const GROUPES=[["Jouer",["homeStyle","homeMagic","homeKoto"]],
  ["Comprendre",["homeStudy","homeModalColor","homeEmotions","homePentaMap"]],
  ["S'entraîner",["homePaires","homeSolfege"]],
  ["Outils",["homeFinders","homeChordFinder","homeChordMelody","homeVoiceLeading"]]];
function rangerAccueil(){
  const box=$("homeCards"); if(!box || box.dataset.range) return; box.dataset.range="1";
  const reste=[...box.querySelectorAll(":scope > .home-card")];
  GROUPES.forEach(([titre,ids])=>{ const h=document.createElement("div"); h.className="home-groupe"; h.textContent=titre; box.appendChild(h);
    ids.forEach(id=>{ const c=$(id); if(c){ box.appendChild(c); reste.splice(reste.indexOf(c),1); } }); });
  reste.forEach(c=>box.appendChild(c));   /* une carte ajoutée plus tard reste visible, à la fin */
}
/* B — les flèches de retour disent où elles mènent */
function etiqueterRetours(){ document.querySelectorAll(".back-fab").forEach(b=>{ if(!b.dataset.lbl){ b.dataset.lbl="1"; b.textContent="← Accueil"; b.setAttribute("aria-label","Retour à l'accueil"); } }); }
/* C — ce que veut dire chaque entraînement */
const NPS={scale:"<b>3nps</b> : la gamme à 3 notes par corde, une position après l'autre.",
  arp:"<b>Arpèges</b> : les notes de l'accord, jouées une par une.",
  sweep:"<b>Sweep</b> : un arpège balayé d'un seul geste de médiator, une note par corde.",
  skip:"<b>Skip</b> : on saute une corde, pour des écarts plus larges qu'en gamme.",
  penta:"<b>Penta</b> : la pentatonique du mode, 2 notes par corde.",
  duo:"<b>Duo</b> : une ligne harmonisée, deux notes qui avancent ensemble.",
  paires:"<b>Paires</b> : deux triades sur un bourdon, puis des quartes empilées, sur 3 cordes."};
function expliquer(id,apres,html){ if($(id)) { $(id).innerHTML=html; return; } const a=$(apres); if(!a||!a.parentNode) return;
  const d=document.createElement("div"); d.id=id; d.className="gmm-explique"; d.innerHTML=html; a.parentNode.insertBefore(d,a.nextSibling); }
function majNps(){ if(typeof npsMode!=="undefined") expliquer("npsExplique","npsModeSwitch",NPS[npsMode]||""); }
function textesFixes(){
  expliquer("cmHarmExplique","cmHarmSw","<b>Accords du mode</b> : les accords de la gamme qui contiennent la note. <b>Barry Harris</b> : un seul accord par note, à la façon du pianiste de jazz Barry Harris.");
  const tb=document.querySelector("#modalColorPlay") ? document.querySelector("#modalColorPlay").closest(".mc-toolbar") : null;
  if(tb && !$("mcExplique")){ tb.id=tb.id||"mcToolbar"; expliquer("mcExplique",tb.id,"<b>Pédale</b> : la fondamentale tenue en dessous, pour ancrer l'oreille. <b>Groupe</b> : batterie aux balais et contrebasse sous la nappe."); }
}
/* A — Magic : pas de légende ni de bandeau du morphing */
const _ahc=window.applyHomeChoice;
window.applyHomeChoice=function(mode){ document.body.classList.toggle("mode-magic", mode==="magic"); return _ahc.apply(this,arguments); };
/* A — raccourcis de l'accueil : une seule section, et le retour mène à l'accueil */
function raccourci(ids, tab){ const ep=window._etudeParcours; if(!ep || !ep.sousVue) return; ep.sousVue(tab, ids, "accueil"); }
function brancher(){
  const p=$("homePaires"); if(p && !p.dataset.v1597){ p.dataset.v1597="1"; p.addEventListener("click",()=>setTimeout(()=>{ raccourci(["accNps"],"entrainement"); majNps();
    const l=$("npsModeLabel"); if(l){ l.scrollIntoView({block:"start"}); scrollBy(0,-90); } },220)); }
  ["homeFinders","homeChordFinder"].forEach(id=>{ const b=$(id); if(b && !b.dataset.v1597){ b.dataset.v1597="1";
    b.addEventListener("click",()=>setTimeout(()=>raccourci(["accFinders"],"finders"),260)); } });
  const sw=$("npsModeSwitch"); if(sw && !sw.dataset.v1597){ sw.dataset.v1597="1"; sw.addEventListener("click",()=>setTimeout(majNps,30)); }
}
function demarrer(){ rangerAccueil(); etiqueterRetours(); brancher(); textesFixes(); majNps(); }
if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",demarrer); else demarrer();
setTimeout(demarrer,1500);
})();
</script>
'''
# sous-vue : un 3e argument « accueil » change le bouton de retour
rep('''function sousVue(tab,ids){
 document.body.classList.remove("etude-parcours");''','''function sousVue(tab,ids,retour){
 const rb=$("etudeRetour"); if(rb){ rb.textContent = retour==="accueil" ? "← Accueil" : "← Parcours"; rb.dataset.retour = retour||""; }
 document.body.classList.remove("etude-parcours");''')
rep(''' r.addEventListener("click",entrer); document.body.appendChild(r);''',
    ''' r.addEventListener("click",()=>{ if(r.dataset.retour==="accueil"){ sortir(); showHome(); } else entrer(); }); document.body.appendChild(r);''')
rep('''window._etudeParcours={entrer,sortir,ceQuiChange,voisins,versPassage};''','''window._etudeParcours={entrer,sortir,sousVue,ceQuiChange,voisins,versPassage};''')
rep(''' if(t && enParcours()){ document.body.classList.remove("etude-parcours"); document.body.classList.add("etude-sousvue"); }''',
    ''' if(t && enParcours()){ document.body.classList.remove("etude-parcours"); document.body.classList.add("etude-sousvue"); const rb=$("etudeRetour"); if(rb){ rb.textContent="← Accueil"; rb.dataset.retour="accueil"; } }''')

i=t.rfind('</body>'); assert i>0
t=t[:i]+CSS+JS+t[i:]
E.append({'old_text':'</body>\n</html>\n\n</body></html>','new_text':CSS+JS+'</body>\n</html>\n\n</body></html>'})
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+sys.argv[3]+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1597.json','w'),ensure_ascii=False); print("ok",len(E))
