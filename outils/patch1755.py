import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1755 — Étude modale : l'accompagnement refait pour entendre la couleur (choix de Jérémy, 21/12 : vamp de 2 accords sur une basse
#   immobile, même phrase de part et d'autre du changement, 4 mesures par mode, nappe + basse + guitare, pas de batterie).
rep('>v1754 · 21/12</div>','>v1755 · 21/12</div>')
plan=open('outils/etude1755/eb-plan.js',encoding='utf-8').read()
moteur=open('outils/etude1755/eb-moteur.js',encoding='utf-8').read()
# 1. le calcul et le moteur, juste avant l'ancien accompagnement
rep('let backingOn=false;\n', plan+'\nlet backingOn=false;\n')
# 2. l'ancien startBacking / runBackingSegment (une mesure par mode, accord empilé en tierces, gamme d'un trait) remplacé
a=s.index('function startBacking(){'); b=s.index('let perfActive=false;')
s=s[:a]+moteur+s[b:]
# 3. plein écran : les noms du vamp, pas de diagramme calculé
rep('''document.getElementById("perfBpm").textContent=backingBpm+" bpm";
}
function setPerfLink(i){''','''document.getElementById("perfBpm").textContent=backingBpm+" bpm";
if(backingOn && _ebPlanCourant){ const P=_ebPlanCourant, n=P.length, k=Math.max(0,Math.min(n-1,perfIdx)), fr=x=>(typeof _accFr==="function")?_accFr(x):x;   // v1755
  document.getElementById("perfChordNow").textContent=fr(P[k].A.nom)+" ↔ "+fr(P[k].B.nom);
  document.getElementById("perfNext").textContent=fr(P[(k+1)%n].A.nom); document.getElementById("perfPrev").textContent=fr(P[(k-1+n)%n].A.nom); diag.innerHTML=""; }
}
function setPerfLink(i){''')
# 4. la carte 4
rep('''  <div class="ep-sous">L'accompagnement joue tes modes l'un après l'autre. Vise la note verte quand le mode change.</div>
  <div class="ep-ligne" id="epJouer"></div>''','''  <div class="ep-sous">4 mesures par mode, la basse ne bouge pas. Dans la phrase, seule la note qui change bouge : écoute-la.</div>
  <div id="epVamp"></div>
  <div class="ep-ligne" id="epJouer"></div>''')
rep('''{ const c3=$("epC3"), t3=c3 && c3.querySelector(".ep-titre"); if(t3 && typeof _nappeRacEcran==="function") t3.after(_nappeRacEcran("ep","guitare","nappeRacEtude","Accords")); }   // v1754''',
'''{ const c3=$("epC3"), t3=c3 && c3.querySelector(".ep-titre"); if(t3 && typeof _nappeRacEcran==="function") t3.after(_nappeRacEcran("ep","guitare","nappeRacEtude","Accords")); }   // v1754
 { const v=$("epVamp"); if(v && typeof _nappeRacEcran==="function") v.before(_nappeRacEcran("epb","Chaude","nappeRacEtudeAcc","Nappe")); }   // v1755 : la nappe de l'accompagnement''')
rep('''.ep-carte{margin:12px 0;''','''.ep-vamp{display:flex;align-items:baseline;gap:6px;flex-wrap:wrap;padding:5px 8px;margin:3px 0;border-radius:10px;background:#151826;font-size:.85rem;color:#cfd6e6;}
.ep-vamp.on{background:#1e2a4a;outline:1px solid #4d82e8;}
.ep-vamp-m{flex:1 1 100%;font-size:.72rem;color:#9aa3b5;}
.ep-vamp-a{font-weight:600;}
.ep-vamp-a.joue{color:#ffd54a;}
.ep-vamp-f{color:#6b7390;}
#epVamp{margin:4px 0 10px;}
.ep-carte{margin:12px 0;''')
# 5. la liste suit la chaîne
rep('''function rendre(){
 if(!$("etudeParcours")) return;
 const c=appState.chain, st=appState.chainStep, a=c[st], b=c[st+1];''','''function rendre(){
 if(!$("etudeParcours")) return;
 if(typeof _ebCarte==="function") _ebCarte();   // v1755
 const c=appState.chain, st=appState.chainStep, a=c[st], b=c[st+1];''')
# 6. « Son de l'accompagnement (batterie, guitare) » ne règle plus rien ici : retiré de « Pour aller plus loin »
rep('''   ["🥁 Son de l'accompagnement (batterie, guitare)","rythme",["accDrums","accGuitar"]],''','''  ''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
