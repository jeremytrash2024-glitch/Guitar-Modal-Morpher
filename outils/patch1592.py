# v1592 — Clarté pour un nouveau venu (Jérémy, 04/12 : points 1, 2, 3, 4, 5, 7, 9 de la revue) :
# 1 boutons du haut : « ▶ Gamme » au lieu de « ▶ Jouer », Enchaîner/Isoler cachés hors Étude modale, bouton « ? » qui explique chaque bouton
# 2 le bouton rond ← se cache quand on fait défiler vers le bas (il cachait du contenu), revient quand on remonte
# 3 en grille, les panneaux s'appellent « Réglages » et « La grille » (ils contiennent tonalité/tempo, et manche/grille/accords)
# 4 Nouveautés : le nom de la grille, sans « nouvelle v1584 : » ; sous la description, seulement « Rangée dans … »
# 5 noms de notes en français à l'affichage (bandeau de gamme, tonalité, cartes d'accords, puces de la grille, aperçu)
# 7 accueil : une ligne « Première fois ? »   9 badge de version à jour
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
VERSION=sys.argv[3]
# — 5 : utilitaires (script à part, avant tous les autres : fonctions globales)
aide=r'''<script>/* v1592 — noms de notes en français À L'AFFICHAGE seulement (les données restent en lettres anglaises) */
var _FR_NOTE={C:"Do",D:"Ré",E:"Mi",F:"Fa",G:"Sol",A:"La",B:"Si"};
function _noteFr(n){ n=String(n||""); const m=n.match(/^([A-G])([#b♯♭]?)$/); if(!m) return n; return _FR_NOTE[m[1]]+(m[2]==="#"||m[2]==="♯"?"#":m[2]?"♭":""); }
function _accFr(nom){ nom=String(nom||""); const m=nom.match(/^([A-G])([#b]?)(.*?)(?:\/([A-G][#b]?))?$/); if(!m) return nom;
  let q=m[3].replace(/b(5|9|13|6)/g,"♭$1"); const r=_noteFr(m[1]+m[2]);
  return r+(q?(" "+q):"")+(m[4]?("/"+_noteFr(m[4])):""); }
</script>
'''
rep('<script>\n(function(){\nconst ARP_FR=', aide+'<script>\n(function(){\nconst ARP_FR=')
rep('return seq.join(" · ");','return seq.map(_accFr).join(" · ");   // v1592')
rep('card.innerHTML=`<div class="sym">${c.name}</div>`;','card.innerHTML=`<div class="sym">${_accFr(c.name)}</div>`;   // v1592')
rep('if(!d) return `<span class="prog-chip" data-paquet="${k}">${p.nom}</span>`;','if(!d) return `<span class="prog-chip" data-paquet="${k}">${_accFr(p.nom)}</span>`;')
rep('<span class="chip-nom">(${p.nom})</span></span>`;','<span class="chip-nom">(${_accFr(p.nom)})</span></span>`;')
rep('return `<span class="prog-chip" data-paquet="${k}">${p.nom}${d?','return `<span class="prog-chip" data-paquet="${k}">${_accFr(p.nom)}${d?')
rep("""_bsn.textContent = sameScale
? `🎯 ${_rs} ${src.name}`
: `🎯 ${_rs} ${src.name}  →  ${_rt} ${tgt.name}`;""","""_bsn.textContent = sameScale
? `🎯 ${_noteFr(_rs)} ${src.name}`
: `🎯 ${_noteFr(_rs)} ${src.name}  →  ${_noteFr(_rt)} ${tgt.name}`;   // v1592 : Mi, pas E""")
rep('''const r=_effRootName();
c.textContent=r;''','''const r=_effRootName();
c.textContent=_noteFr(r);   // v1592''')
rep("""'<span class="gi-acc">'+L[i].accords.join(" · ")+'</span>'""","""'<span class="gi-acc">'+L[i].accords.map(_accFr).join(" · ")+'</span>'""")
rep("""class="bt-accord">'+c.name.replace(""","""class="bt-accord">'+_accFr(c.name).replace(""")
# — 4 : Nouveautés sans jargon
rep('const ve=ordreFixe ? (_currentFamily.versions[e.gr.id]+" · ") : "";','const ve="";   // v1592 : plus de « nouvelle v1584 : » devant le nom (Jérémy : clair pour un nouveau venu)')
rep('''{ const _v=_currentFamily.versions[gr.id]; ou.textContent=(/^remix /.test(_v) ? "Remixée en "+_v.slice(6) : "Ajoutée en "+_v)+" · rangée dans "+_fReelle.label; }   // v860''','''ou.textContent="Rangée dans "+_fReelle.label;   // v1592 : sans numéro de version''')
# — 9 : badge
import re
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+VERSION+'<')
# — 7 : accueil
rep('<div class="home-sub">Par quoi tu veux commencer ?</div>','<div class="home-sub">Par quoi tu veux commencer ?</div>\n    <div class="home-sub home-premiere">Première fois ? Commence par <b>🎸 Jouer sur un style</b> : choisis une grille, appuie sur ▶ et improvise sur le manche.</div>')
# — 1 : boutons du haut
rep('<button class="pill-btn" id="playScaleBtn" title="Jouer la gamme active">&#9654; Jouer</button>','<button class="pill-btn" id="playScaleBtn" title="Écouter la gamme affichée, note par note">&#9654; Gamme</button>')
rep('''<span class="nps-vue" id="npsVueP"><button class="pill-btn nv-btn" type="button" title="Gamme complète ou une seule forme 3 notes par corde (2 pour une pentatonique)">▦ Complète</button><button class="pill-btn nv-prev" type="button" aria-label="Forme précédente">‹</button><button class="pill-btn nv-next" type="button" aria-label="Forme suivante">›</button></span>''','''<span class="nps-vue" id="npsVueP"><button class="pill-btn nv-btn" type="button" title="Gamme complète ou une seule forme 3 notes par corde (2 pour une pentatonique)">▦ Complète</button><button class="pill-btn nv-prev" type="button" aria-label="Forme précédente">‹</button><button class="pill-btn nv-next" type="button" aria-label="Forme suivante">›</button></span>
        <button class="pill-btn aide-btn" id="aideBoutonsBtn" type="button" aria-expanded="false" title="À quoi servent ces boutons ?">?</button>
    </div>
    <div id="aideBoutons" class="aide-boutons hidden">
        <div><b>▶ Gamme</b> : écoute la gamme affichée, note par note. Pour lancer la grille avec le groupe, c'est <b>▶ Jouer la grille</b>, plus bas.</div>
        <div class="aide-etude"><b>⏯ Enchaîner</b> : joue le mode de départ, puis le mode d'arrivée.</div>
        <div><b>✦ Penta</b> : ne garde que les 5 notes de la pentatonique. Touche encore pour revenir aux 7 notes.</div>
        <div class="aide-etude"><b>🔍 Isoler</b> : ne montre que les notes qui changent entre les deux modes.</div>
        <div><b>Frettes / Degrés / Notes</b> : ce qui est écrit dans les pastilles (numéro de case, degré comme R, 3, b7, ou nom de la note).</div>
        <div><b>Manche : gamme / gamme + arpège / arpège</b> : ce que le manche montre pendant la grille.</div>
        <div><b>▦ Complète</b> : tout le manche, ou une seule position ; ‹ › pour changer de position.</div>''')
css='''/* v1592 — clarté pour un nouveau venu */
body.grid-mode #chainScaleBtn, body.grid-mode #morphIsolateBtn, body.grid-mode .aide-etude { display:none !important; }
.aide-btn { min-width:36px; font-weight:800; }
.aide-boutons { margin:-8px 0 14px; padding:10px 12px; border:1px solid rgba(77,130,232,.45); border-radius:12px; background:#121826; font-size:.84rem; line-height:1.4; color:var(--text); }
.aide-boutons > div + div { margin-top:6px; }
.aide-boutons.hidden { display:none; }
#homeScreen > .home-sub.home-premiere { margin-top:-6px; font-size:.86rem; color:#9fb6e8; }
.lbl-grille { display:none; }
body.grid-mode .acc-lbl.lbl-std { display:none; }
body.grid-mode .acc-lbl.lbl-grille { display:inline; }
body.fab-cache #appBackBtn { opacity:0 !important; pointer-events:none; }
'''
rep('.back-fab:active, .back-fab:hover, .back-fab:focus { opacity: 1; }','.back-fab:active, .back-fab:hover, .back-fab:focus { opacity: 1; }\n'+css)
rep('document.getElementById("chainScaleBtn").addEventListener("click",()=>{','''(function(){   // v1592 : le bouton « ? » des boutons du haut
const b=document.getElementById("aideBoutonsBtn"), a=document.getElementById("aideBoutons"); if(!b||!a) return;
b.addEventListener("click",()=>{ const ouvert=a.classList.toggle("hidden")===false; b.setAttribute("aria-expanded", ouvert?"true":"false"); b.classList.toggle("primary", ouvert); });
})();
document.getElementById("chainScaleBtn").addEventListener("click",()=>{''')
# — 3 : noms de panneaux en grille
rep('<summary aria-label="Manche &amp; réglages" title="Manche &amp; réglages">📐 <span class="acc-lbl">Manche</span></summary>','<summary aria-label="Manche &amp; réglages" title="Manche &amp; réglages">📐 <span class="acc-lbl lbl-std">Manche</span><span class="acc-lbl lbl-grille">Réglages</span></summary>')
rep('<summary aria-label="Accords &amp; diagrammes" title="Accords &amp; diagrammes">🎹 <span class="acc-lbl">Accords</span></summary>','<summary aria-label="Accords &amp; diagrammes" title="Accords &amp; diagrammes">🎹 <span class="acc-lbl lbl-std">Accords</span><span class="acc-lbl lbl-grille">La grille</span></summary>')
# — 2 : ← qui se cache en descendant, partout en portrait (avant : seulement dans Paires)
rep('''const dansPaires = typeof npsMode!=="undefined" && npsMode==="paires" && j && j.offsetParent!==null;
if(!dansPaires){ document.body.classList.remove("fab-cache"); dernier=y; return; }''','''const dansPaires = typeof npsMode!=="undefined" && npsMode==="paires" && j && j.offsetParent!==null;
const portrait = document.body.classList.contains("in-app") && innerHeight>innerWidth;   // v1592 : partout en portrait
if(!dansPaires && !portrait){ document.body.classList.remove("fab-cache"); dernier=y; return; }
if(y<40){ document.body.classList.toggle("fab-cache", portrait && !dansPaires); dernier=y; return; }   /* en haut, le bouton maison suffit */''')
rep('document.body.classList.add("home-open"); // accueil visible au lancement','''document.body.classList.add("home-open"); // accueil visible au lancement
setInterval(()=>{ if(scrollY>=40) return; const B=document.body, port=B.classList.contains("in-app") && innerHeight>innerWidth;   // v1592 : tout en haut, en portrait, le 🏠 de l'en-tête suffit ; le ← rond ne cache rien
  const paires=typeof npsMode!=="undefined" && npsMode==="paires"; B.classList.toggle("fab-cache", port && !paires); }, 600);''')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1592.json','w'),ensure_ascii=False); print("ok",len(E))
