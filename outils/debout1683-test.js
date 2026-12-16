// v1683 — Note en tête : paysage (Par 6, couché) → forme jouée → portrait → arrêt : le diagramme de la carte doit revenir debout.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const o={}; const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-mineur-tiroirs-la");
  _rgcCartesAccords(gr); _gridNtOn=true; const cartes=[...document.querySelectorAll("#chordGrid > .chord-card")];
  const carte=_gridCarteDe(gr.chords[0]), diag=()=>carte.querySelector(".chord-diagram-wrap > svg");
  const f=window._nt.formeAccord(gr.chords[0],gr,0);
  if(SAB) window._accOrienter=(cs,co)=>{ cs.forEach(c=>{ const sv=c.querySelector(".chord-diagram-wrap svg"); if(!sv) return; if(co) _diagCoucher(sv); else if(sv.dataset.couche) _diagRedresser(sv); }); document.body.classList.toggle("acc-couche",!!co); };   // l'ancien _accOrienter
  _accOrienter(cartes,true);                       // paysage, Par 6 : couché
  window._nt.montrer(gr.chords[0], f);             // la forme jouée arrive
  o.formeCouchee=!!(carte.querySelector(".nt-forme svg")||{dataset:{}}).dataset.couche;
  o.cache=getComputedStyle(diag()).display==="none";
  _accOrienter(cartes,false);                      // retour en portrait
  o.formeDebout=!(carte.querySelector(".nt-forme svg")||{dataset:{}}).dataset.couche;
  window._nt.effacer();                            // arrêt
  o.deboutApres=!diag().dataset.couche; o.visible=getComputedStyle(diag()).display!=="none"; o.une=carte.querySelectorAll(".chord-diagram-wrap svg").length===1;
  return o; }, SAB);
 ok(r.cache,'la forme jouée remplace le diagramme de la carte');
 ok(r.formeCouchee,'en Par 6 (paysage), la forme jouée est couchée comme les autres');
 ok(r.formeDebout,'en portrait, la forme jouée est debout');
 ok(r.deboutApres && r.visible && r.une,'à l\'arrêt, le diagramme de la carte revient, debout');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1683,'badge ≥ v1683');
 ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
