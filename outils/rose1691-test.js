// v1691 — « Note en tête » et « 📖 Formes » en tête des interrupteurs, en rose ; rose plein quand c'est sur oui (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage({viewport:{width:393,height:851}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-sol-immobile-neosoul"); enterApp(); const box=document.createElement("div"); document.body.appendChild(box); _gridNtOn=false; _rgcInterrupteurs(gr,box);
  const B=[...box.querySelectorAll(".grid-toggles > button")]; if(SAB) B[0].classList.remove("nt-rose");
  const coul=x=>getComputedStyle(x).color; const o={premiers:B.slice(0,2).map(x=>x.textContent), rose:B.slice(0,2).every(x=>coul(x)==="rgb(255, 111, 174)")};
  B[0].click(); o.plein=getComputedStyle(B[0]).backgroundColor==="rgb(255, 111, 174)" && B[0].classList.contains("nt-rose"); o.on=_gridNtOn; return o; }, SAB);
 ok(/Note en tête/.test(r.premiers[0]) && /Formes/.test(r.premiers[1]),'en tête des interrupteurs : '+r.premiers.join(" · "));
 ok(r.rose,'les deux boutons en rose');
 ok(r.on && r.plein,'sur oui : Note en tête se remplit de rose');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1691,'badge ≥ v1691');
 ok(!errs.length,'pas d\'erreur JS');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
