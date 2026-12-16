// v1695 — Rafales : les 9 pastilles tiennent dans l'écran du téléphone (rien de caché à droite), notes écrites dans le mode (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage({viewport:{width:360,height:780}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const R=window._raf; Object.assign(R.etat,{ton:"A",mode:0,corde:3,pos:0,palier:3,sens:-1}); R.ouvrir();
   if(SAB) document.querySelector('#rfManche svg').setAttribute('width','600');
   const box=document.getElementById('rfManche').getBoundingClientRect(); const pts=[...document.querySelectorAll('#rfManche .rf-pt')].map(e=>e.getBoundingClientRect());
   return {n:pts.length, dedans:pts.every(q=>q.left>=box.left-1 && q.right<=box.right+1), noms:R.rafale().map(x=>x.nom).join(" "), txt:document.getElementById('rfRafale').textContent}; }, SAB);
 ok(r.n===9 && r.dedans,'les 9 pastilles sont dans le cadre, sans défiler (La ionien, Sol-Si-Mi, palier 3)');
 ok(r.noms==="Si La Sol# Fa# Mi Ré Do# Si",'notes de la rafale écrites dans le mode : '+r.noms);
 ok(!/La♭/.test(r.txt),'pas de La♭ en La ionien');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1695,'badge ≥ v1695');
 ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
