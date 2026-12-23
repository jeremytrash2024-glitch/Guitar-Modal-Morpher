// v1760 — plein écran : ⏳ puis ⏸ sur le bouton de l'accompagnement, le message de chargement visible dans le plein écran.
// Réseau lent simulé (sons/*.js retardés de 4 s) sur la version GitHub (essai/index.html).
// node outils/pause1760-test.js essai/index.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['(document.fullscreenElement || document.body).appendChild(el); }','document.body.appendChild(el); }'],
             sabotage2:['if(b2) b2.innerHTML="⏸"; }','if(b2) b2.innerHTML="&#9632; Stop"; }'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1760.html', h.split(a).join(b)); F='essai/_sab1760.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.route(/\/sons\//, async route=>{ await new Promise(r=>setTimeout(r,4000)); await route.continue(); });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   const ov=document.getElementById("perfOverlay"); Object.defineProperty(document,'fullscreenElement',{configurable:true,get:()=>document.body.classList.contains("perf-on")?ov:null});
   const ev=[]; const g0=window.playGuitarMidi; window.playGuitarMidi=function(){ ev.push(1); return g0.apply(this,arguments); };
   const pb=[...document.querySelectorAll('#epJouer button')].find(x=>/Plein/.test(x.textContent)); pb.click(); await new Promise(r=>setTimeout(r,200));
   document.getElementById("perfBackingBtn").click(); await new Promise(r=>setTimeout(r,600));
   R.btn1=document.getElementById("perfBackingBtn").textContent; const m=document.getElementById("sonsAttente"); R.msg=!!m; R.msgDansPlein=!!(m && ov.contains(m)); R.ev1=ev.length;
   await new Promise(r=>setTimeout(r,8000));
   R.btn2=document.getElementById("perfBackingBtn").textContent; R.msg2=!!document.getElementById("sonsAttente"); R.ev2=ev.length;
   document.getElementById("perfBackingBtn").click(); R.btn3=document.getElementById("perfBackingBtn").textContent;
   window.playGuitarMidi=g0; R.badge=/v(?:1[89]\d\d|17(?:6\d|[7-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.btn1==="⏳", 'en attendant les sons : ⏳ ('+r.btn1+')');
  ok(r.msgDansPlein, 'le message de chargement est dans le plein écran ('+(r.msg?'présent':'absent')+')');
  ok(r.btn2==="⏸" && !r.msg2 && r.ev2>r.ev1, 'les sons arrivés : ⏸, l\'accompagnement joue ('+r.btn2+', '+(r.ev2-r.ev1)+' notes de guitare)');
  ok(/▶|Accompagnement|Backing/.test(r.btn3), 'arrêté : ▶ ('+r.btn3+')');
  ok(r.badge, 'badge ≥ v1760'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1760.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
