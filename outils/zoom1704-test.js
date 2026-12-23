// v1704 — en portrait, avec une grille : le manche cadré sur 5 cases (doigté de l'accord, ou la rafale si ⚡) ; en paysage, manche entier.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('try{ _boardZoom(); }catch(e){}   // v1704',''); fs.writeFileSync('/tmp/sab1704.html',h); F='file:///tmp/sab1704.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{
  const p=await b.newPage({viewport:{width:393,height:851}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  const r=await p.evaluate(()=>{ const s=document.getElementById('board'); const vb=()=>s.getAttribute('viewBox').split(' ').map(Number); const nums=()=>[...s.querySelectorAll('.bz-num')].map(t=>+t.textContent);
    enterApp(); renderFretboard(); const sans=vb()[2];
    const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-sowhat"); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g; _gridAudibleIdx=0; renderFretboard();
    const a=vb(), na=nums(); _gridAudibleIdx=4; renderFretboard(); const nb=nums();
    _gridRafOn=true; window._rafG.montrer([{midi:57,corde:2,fret:7,lab:"R",arr:false},{midi:59,corde:2,fret:9,lab:"2",arr:false},{midi:60,corde:3,fret:5,lab:"b3",arr:true}]); window._boardZoom(); const nc=nums(); window._rafG.effacer(); _gridRafOn=false;
    const R=s.getBoundingClientRect(); return {sans, a, na, nb, nc, h:R.height, w:R.width}; });
  ok(r.sans>380&&r.sans<800,'sans grille : une forme en grand, l\'Étude modale (v1836)');
  ok(r.a[2]<420 && r.na.length===5 && r.na.includes(5) && r.na.includes(6),'Ré m11 (x-5-5-5-6-5) : 5 cases (v1711) autour du doigté, numérotées ('+r.na.join()+')');   // v1706 : 7 cases
  ok(r.nb.includes(10) && r.nb.includes(11),'Sol m11 (x-10-10-10-11-10) : le cadre suit l\'accord ('+r.nb.join()+')');
  ok([5,7].every(f=>r.nc.includes(f)),'⚡ : le cadre contient la rafale (cases 5 à 7)');
  ok(r.h>=240 && r.h<=340,'la taille de l\'outil Arpèges ('+Math.round(r.w)+'×'+Math.round(r.h)+')');
  await p.setViewportSize({width:851,height:393}); await p.waitForTimeout(300);
  const L=await p.evaluate(()=>{ renderFretboard(); return document.getElementById('board').getAttribute('viewBox').split(' ').map(Number)[2]; });
  ok(L>600,'en paysage : manche entier');
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1704,'badge ≥ v1704');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
