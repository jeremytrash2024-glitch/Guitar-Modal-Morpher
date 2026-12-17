// v1701 — la carte Rafales dans l'onglet 🎓 Entraîn. (portrait et paysage) ; la carte de l'accueil marche toujours.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('body.in-app.onglet-sans-manche #accRafales:not(.tab-hidden){display:block !important;}',''); fs.writeFileSync('/tmp/sab1701.html',h); F='file:///tmp/sab1701.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ for(const [nom,vp] of [["portrait",{width:393,height:851}],["paysage",{width:851,height:393}]]){
  const p=await b.newPage({viewport:vp}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ enterApp(); document.querySelector('#tabBar .tab-btn[data-target="entrainement"]').click(); }); await p.waitForTimeout(250);
  const r=await p.evaluate(()=>{ const a=document.getElementById('accRafales'); if(!a) return {}; const vis=a.offsetParent!==null; a.open=true; return {vis}; }); await p.waitForTimeout(250);
  const r2=await p.evaluate(()=>{ const pts=[...document.querySelectorAll('#rfAccBody #rfManche .rf-pt')]; return {n:pts.length, vus:pts.filter(x=>{ const q=x.getBoundingClientRect(); return q.width>0; }).length, back:getComputedStyle(document.getElementById('rfBackBtn')).display}; });
  ok(r.vis,nom+' : « ⚡ Rafales » dans l\'onglet Entraîn.'); ok(r2.n===9 && r2.vus===9 && r2.back==="none",nom+' : déplié, la carte s\'affiche (9 pastilles), sans flèche de retour');
  if(nom==="portrait"){ const r3=await p.evaluate(()=>{ document.getElementById('accRafales').open=false; showHome(); window._raf.ouvrir(); const pn=document.getElementById('rfPanel'); return {accueil:pn.parentNode.id!=="rfAccBody" && !pn.classList.contains('hidden'), back:getComputedStyle(document.getElementById('rfBackBtn')).display}; });
    ok(r3.accueil && r3.back!=="none",'la carte de l\'accueil marche toujours, avec sa flèche'); }
  await p.close(); }
  const p=await b.newPage(); await p.goto(F); await p.waitForTimeout(1200); const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1701,'badge ≥ v1701');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
