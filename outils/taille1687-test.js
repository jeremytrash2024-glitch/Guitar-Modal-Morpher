// v1687 — Note en tête, paysage vue Accords (Par 6) : la forme jouée a la même taille que les autres diagrammes (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage({viewport:{width:851,height:393}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate(async(SAB)=>{ const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-mineur-tiroirs-la"); enterApp(); _loadGridOntoBoard(gr); renderGridChords(gr); _activeGrid=gr;
   document.body.classList.add("in-app","grid-mode","pv-accords"); try{ _accMode=6; _accDisposer(); }catch(e){}
   await new Promise(r=>setTimeout(r,300)); _gridNtOn=true; window._nt.etat.cordes="aigu"; window._nt.montrer(gr.chords[0], window._nt.formeAccord(gr.chords[0],gr,2));
   if(SAB) document.querySelector(".nt-forme").style.height="40px";
   await new Promise(r=>setTimeout(r,300));
   const s1=document.querySelector(".nt-forme svg").getBoundingClientRect(), s2=_gridCarteDe(gr.chords[3]).querySelector(".chord-diagram-wrap > svg").getBoundingClientRect();
   const lab=document.querySelector(".nt-forme > div").getBoundingClientRect();
   return {r:s1.height/s2.height, couche:!!document.querySelector(".nt-forme svg").dataset.couche, lab:lab.height>0}; }, SAB);
 ok(r.r>0.9 && r.r<1.1,'la forme jouée a la taille des autres diagrammes (rapport '+r.r.toFixed(2)+')');
 ok(r.couche,'couchée en Par 6 comme les autres'); ok(r.lab,'« … en tête » affiché');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1687,'badge ≥ v1687');
 ok(!errs.length,'pas d\'erreur JS');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
