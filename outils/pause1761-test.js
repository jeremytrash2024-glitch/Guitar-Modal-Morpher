// v1761 — plein écran : lecture / pause qui repart d'où on s'est arrêté ; ‹ › choisit le mode d'où repartir (à l'arrêt) ou y saute (en lecture).
// node outils/pause1761-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['const d=(_ebReprise!==null) ? _ebReprise : Math.max(0,perfIdx)*4;','const d=0;'],    // repart toujours du début
             sabotage2:['if(_etait) startBacking(i*4); else','if(false) startBacking(i*4); else'] };            // ‹ › en lecture arrête tout
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1761.html', h.split(a).join(b)); F='essai/_sab1761.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   appState.root="A"; appState.chain=[{family:"major",idx:4},{family:"melodicMinor",idx:3},{family:"melodicMinor",idx:6}]; onChainChanged({resetMorph:true});
   const ts=document.getElementById("epTempo"); ts.value="200"; ts.dispatchEvent(new Event("input")); const bar=4*60/backingBpm, att=ms=>new Promise(r=>setTimeout(r,ms));
   const pb=[...document.querySelectorAll('#epJouer button')].find(x=>/Plein/.test(x.textContent)); pb.click(); await att(300);
   const B=()=>document.getElementById("perfBackingBtn");
   B().click(); await att((5.5*bar+0.3)*1000);   // dans le 2e mode, 2e mesure
   R.sonne=_ebSonne; R.btn1=B().textContent; B().click(); R.btn2=B().textContent; R.on2=backingOn; R.titre2=document.getElementById("perfModeNow").textContent;
   await att(1500); B().click(); R.depart=_ebSonne; R.mode3=_ebEtat.mode; R.on3=backingOn; await att(300); R.titre3=document.getElementById("perfModeNow").textContent;
   document.getElementById("perfNextBtn").click(); await att(400); R.on4=backingOn; R.depart4=_ebSonne; R.titre4=document.getElementById("perfModeNow").textContent;
   B().click(); await att(200); document.getElementById("perfPrevBtn").click(); await att(200); R.on5=backingOn; R.btn5=B().textContent;
   B().click(); await att(300); R.depart6=_ebSonne; R.titre6=document.getElementById("perfModeNow").textContent;
   B().click(); exitPerf();
   R.badge=/v(?:1[89]\d\d|17(?:6[1-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.btn1==="⏸" && r.btn2==="▶" && !r.on2, 'pause : ⏸ puis ▶, l\'accompagnement s\'arrête ('+r.btn1+' → '+r.btn2+')');
  ok(r.sonne===5, 'en pause sur la 2e mesure du 2e mode (mesure '+(r.sonne+1)+')');
  ok(r.on3 && r.depart===r.sonne && r.mode3===1 && /Lydien dominant/.test(r.titre3), '▶ repart de la même mesure ('+(r.depart+1)+', '+r.titre3+')');
  ok(r.on4 && r.depart4===8 && /Superlocrien/.test(r.titre4), '› en lecture : on saute au mode suivant sans s\'arrêter (mesure '+(r.depart4+1)+', '+r.titre4+')');
  ok(!r.on5 && r.btn5==="▶", '‹ à l\'arrêt : on choisit le mode sans lancer');
  ok(r.depart6===4 && /Lydien dominant/.test(r.titre6), '▶ repart du mode choisi (mesure '+(r.depart6+1)+', '+r.titre6+')');
  ok(r.badge, 'badge ≥ v1761'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1761.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
