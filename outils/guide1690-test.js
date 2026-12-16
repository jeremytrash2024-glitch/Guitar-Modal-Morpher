// v1690 — Note en tête : guide « Les formes, une par une » (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage({viewport:{width:393,height:851}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const o={}; const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-sol-immobile-neosoul"); enterApp();
  const box=document.createElement("div"); _rgcInterrupteurs(gr,box); const bt=[...box.querySelectorAll("button")].find(x=>/Formes/.test(x.textContent)); o.bouton=!!bt;
  if(!bt) return o;
  // la ligne en cours de lecture n'est pas dérangée par le guide
  window._nt.reset(); const a1=window._nt.formeAccord(gr.chords[0],gr,0); window._nt.sequence(gr); const a2=window._nt.formeAccord(gr.chords[1],gr,1);
  window._nt.reset(); window._nt.formeAccord(gr.chords[0],gr,0); const a3=window._nt.formeAccord(gr.chords[1],gr,1); o.intact=a2.haut===a3.haut;
  window._nt.etat.cordes="milieu"; bt.click(); const P=document.getElementById("ntGuide"); o.ouvert=P && !P.classList.contains("hidden");
  if(SAB) P.querySelector(".ng-liste").innerHTML="";
  o.liste=P.querySelectorAll(".ng-liste .ng-carte").length; o.mesures=window._nt.sequence(gr).length;
  // « … en tête » = l'étiquette de la note rose du diagramme
  o.coherent=[...P.querySelectorAll(".ng-liste .ng-carte")].every(c=>{ const t=c.querySelector(".ng-tete").textContent.split(" ")[0]; if(t==="inchangé") return true; const tx=[...c.querySelectorAll("svg text")].map(x=>x.textContent); return tx.includes(t)||(t==="1"&&tx.includes("R")); });
  const avant=P.querySelector(".ng-grand .ng-mes").textContent; P.querySelector("#ngSuiv").click(); o.suiv=P.querySelector(".ng-grand .ng-mes").textContent!==avant;
  o.imprime=[...document.styleSheets].some(ss=>{ try{ return [...ss.cssRules].some(r=>/nt-imprime/.test(r.cssText)); }catch(e){ return false; } });
  return o; }, SAB);
 ok(r.bouton,'bouton « 📖 Formes » à côté de Note en tête');
 ok(r.ouvert,'le guide s\'ouvre');
 ok(r.liste===r.mesures && r.mesures===8,'une forme par mesure du 1er tour ('+r.liste+'/'+r.mesures+')');
 ok(r.coherent,'« … en tête » est bien le degré de la note rose du diagramme');
 ok(r.suiv,'› passe à la forme suivante'); ok(r.intact,'le guide ne dérange pas la ligne de la lecture'); ok(r.imprime,'version à imprimer (la liste seule, fond blanc)');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1690,'badge ≥ v1690');
 ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
