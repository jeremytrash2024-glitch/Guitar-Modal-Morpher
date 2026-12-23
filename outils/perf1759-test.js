// v1759 — plein écran : le manche montre le mode du titre, seul (pas de pointillés), les noms du vamp à l'arrêt aussi.
// node outils/perf1759-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['if(_perfSeul && !(p<50 ? inS : inT)) continue;',''],   // les notes de l'autre mode restent
             sabotage2:['if(!backingOn && c.length>1){ const j=appState.chainStep+(appState.morphProgress>=50?1:0); setPerfLink(j); }','if(false){}'] };   // titre et manche décalés
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1759.html', h.split(a).join(b)); F='essai/_sab1759.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   appState.root="A"; appState.chain=[find("Ionien (Majeur)"),find("Diminuée (demi-ton)")]; onChainChanged({resetMorph:true}); applyHomeChoice("study"); await new Promise(r=>setTimeout(r,300));
   document.getElementById("epArp").click(); await new Promise(r=>setTimeout(r,3000));   // le curseur reste sur le 2e mode
   R.morphAvant=Math.round(appState.morphProgress);
   const lire=()=>{ const c=[...document.querySelectorAll("#board g.note-hit")]; return { labels:[...new Set(c.map(g=>g.querySelector("text") && g.querySelector("text").textContent))].sort(), pointilles:c.filter(g=>{ const ci=g.querySelector("circle"); return ci && ci.getAttribute("stroke-dasharray"); }).length }; };
   const pb=[...document.querySelectorAll('#epJouer button')].find(x=>/Plein/.test(x.textContent)); pb.click(); await new Promise(r=>setTimeout(r,500));
   R.titre=document.getElementById("perfModeNow").textContent; R.accord=[...document.querySelectorAll("#perfDiagram .perf-acc-nom")].map(x=>x.textContent).join(" ↔ ") || document.getElementById("perfChordNow").textContent;   /* v1763 : les noms sont sous les diagrammes */ R.diag=(document.getElementById("perfDiagram")||{innerHTML:""}).innerHTML.length;
   R.b1=lire();
   document.getElementById("perfPrevBtn") ? document.getElementById("perfPrevBtn").click() : setPerfLink(perfIdx-1); await new Promise(r=>setTimeout(r,300));
   R.titre2=document.getElementById("perfModeNow").textContent; R.accord2=[...document.querySelectorAll("#perfDiagram .perf-acc-nom")].map(x=>x.textContent).join(" ↔ ") || document.getElementById("perfChordNow").textContent; R.b2=lire();
   exitPerf(); await new Promise(r=>setTimeout(r,200)); R.b3=lire();
   R.badge=/v(?:1[89]\d\d|17(?:59|[6-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.morphAvant>=50, 'avant : le manche sur le 2e mode ('+r.morphAvant+')');
  ok(/Diminuée/.test(r.titre), 'plein écran : le titre dit le mode montré ('+r.titre+')');
  const dim=["2","3","5","6","R","b2","b3","b7","#4","b5","4","7"]; const okDim=["R","b2","b3","3","#4","5","6","b7"];
  ok(r.b1.labels.every(l=>okDim.includes(l)) && r.b1.labels.includes("b2") && r.b1.labels.includes("#4"), 'manche : seulement les notes de Diminuée ('+r.b1.labels.join(" ")+')');
  ok(r.b1.pointilles===0, 'manche : plus de pointillés ('+r.b1.pointilles+')');
  ok(/La 7\(♭9\)|La 7/.test(r.accord) && r.accord.includes("↔"), 'accords du vamp ('+r.accord+')');
  ok(/Ionien/.test(r.titre2) && r.b2.labels.join(" ")===["2","3","4","5","6","7","R"].sort().join(" ") && r.b2.pointilles===0, 'mode précédent : Ionien seul ('+r.titre2+' : '+r.b2.labels.join(" ")+')');
  ok(/La maj7/.test(r.accord2) && r.accord2.includes("↔"), 'Ionien : '+r.accord2);
  ok(r.b3.pointilles>0, 'hors plein écran : les deux modes du passage reviennent ('+r.b3.pointilles+' pointillés)');
  ok(r.badge, 'badge ≥ v1759'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1759.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
