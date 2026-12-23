// v1753 — paysage, panneau 🎚 : les boutons Chaude · Cordes · Orgue · Rhodes à la taille des boutons de la 2e ligne (Rafales…).
// node outils/petits1753-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['padding:3px 12px !important;border-radius:999px;font-weight:700;font-size:.6rem !important;line-height:1.1;min-height:0 !important;','padding:7px 14px !important;border-radius:999px;font-weight:700;line-height:1.1;'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1753.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1753.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:851,height:393}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ document.documentElement.style.fontSize="130%"; const fam=STYLE_FAMILIES.find(f=>f.id==="funk"); _currentFamily=fam; _selectedGrid=fam.grids[0]; enterPlay(); renderGridChords(_selectedGrid); _activeGrid=_selectedGrid;
   _couchesInit(); window._couchesOuvrir(true); await new Promise(r=>setTimeout(r,200));
   const row=document.getElementById("nappeRacPaysage"); if(!row) return null; const nb=row.querySelector("button").getBoundingClientRect();
   const raf=[...document.querySelectorAll("#couchesPanel button")].find(x=>/Rafales/.test(x.textContent)).getBoundingClientRect();
   const ch=[...document.querySelectorAll("#couchesPanel .cp-ch")].find(x=>/Rythmique/.test(x.textContent)).getBoundingClientRect();
   const bs=[...row.querySelectorAll("button")]; return {h:nb.height, raf:raf.height, ch:ch.height, w:Math.round(row.getBoundingClientRect().width), entier:bs.every(x=>x.scrollWidth<=x.clientWidth+1), ligne:bs.every(x=>Math.abs(x.getBoundingClientRect().top-nb.top)<2),
    badge:/v(?:1[89]\d\d|17(?:5[3-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML)}; });
  ok(!!r,'raccourci présent');
  ok(r && r.h<=r.raf+1.5, 'hauteur des boutons de nappe ≤ celle de « Rafales » ('+(r&&r.h.toFixed(1))+' / '+(r&&r.raf.toFixed(1))+' px ; Rythmique '+(r&&r.ch.toFixed(1))+')');
  ok(r && r.entier && r.ligne, 'texte entier, sur une ligne');
  ok(r && r.badge,'badge ≥ v1753'); ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1753.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
