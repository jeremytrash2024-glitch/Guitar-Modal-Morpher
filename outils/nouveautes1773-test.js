// v1773 — les six grilles à guitare qui coupe net en tête des Nouveautés. node outils/nouveautes1773-test.js essai/complet.html [sabotage]
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const SAB=process.argv[3]==='sabotage';
const ID=["fus-quartes-sowhat","fus-sixte-doigt","fus-just-two-of-us","fus-quartes-basse","jz-so-what-deplace","jz-basse-marche"];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+process.argv[2],{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
 const r=await p.evaluate(S=>{ if(S) NOUVEAUTES.shift(); const g=_groupeNouveautes(); const i=g.grids.map(x=>x.id); return {i, v:["fus-quartes-sowhat","fus-sixte-doigt","fus-just-two-of-us","fus-quartes-basse","jz-so-what-deplace","jz-basse-marche"].map(x=>g.versions[x])}; },SAB);
 ok(JSON.stringify(r.i.filter(x=>ID.includes(x)))===JSON.stringify(ID),'six grilles en tête : '+r.i.slice(0,6).join(', '));
 ok(r.v.every(x=>/coupe net/.test(x)),'chacune dit que la guitare coupe net');
 ok(new Set(r.i).size===r.i.length,'aucune grille en double ('+r.i.length+')'); ok(!errs.length,'aucune erreur JS '+errs.join('|'));
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
