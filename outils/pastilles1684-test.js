// v1684 — Note en tête : sur le grand manche, 4 pastilles pleines avec leur degré, la note du haut en rose (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-mineur-tiroirs-la");
  _rgcCartesAccords(gr); _gridNtOn=true; window._nt.etat.cordes="aigu"; const f=window._nt.formeAccord(gr.chords[0],gr,1);   // La m9 : x-x-5-5-5-7
  window._nt.montrer(gr.chords[0], f); const L=document.getElementById("ntLayer");
  if(SAB) L.querySelectorAll("text").forEach(t=>t.remove());
  const c=[...L.querySelectorAll("circle")], t=[...L.querySelectorAll("text")].map(x=>x.textContent);
  return {pleins:c.every(x=>x.getAttribute("fill")!=="none"), rose:c.filter(x=>x.getAttribute("fill")==="#ff6fae").length, labels:t.join(" "), or:c.filter(x=>x.getAttribute("stroke")==="#f5c518").length}; }, SAB);
 ok(r.pleins,'pastilles pleines (plus de cercles vides)');
 ok(r.rose===1,'la note du haut en rose');
 ok(r.labels==="b7 b3 5 9",'les degrés dans les pastilles : b7 b3 5 9 ('+r.labels+')');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1684,'badge ≥ v1684');
 ok(!errs.length,'pas d\'erreur JS');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
