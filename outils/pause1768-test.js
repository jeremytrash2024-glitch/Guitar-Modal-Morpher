// v1768 — Étude en paysage : le bouton de l'accompagnement redevient lecture / pause (⏸ garde la mesure, ▶ Reprendre repart de là),
// ‹ › autour du nom du mode choisissent le mode à l'arrêt ; portrait inchangé (▶ Accompagnement / ■ Arrêter).
// node outils/pause1768-test.js essai/complet.html [sabotage1|sabotage2]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['if(document.body.classList.contains("ep-pays")) _ebPlayPause(); else clic("backingBtn");','clic("backingBtn");'],
             sabotage2:['_ebReprise=null; const segs=Math.max(1,n-1); updateMorphUI(Math.min(100,k/segs*100));','const segs=0;'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1768.html', h.split(a).join(b)); F='essai/_sab1768.html'; }
const prep=async(p)=>p.evaluate(async()=>{ initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   appState.root="A"; appState.chain=[find("Diminuée (demi-ton)"),find("Hirajoshi")]; onChainChanged({resetMorph:true}); applyHomeChoice("study"); await new Promise(r=>setTimeout(r,500)); });
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:919,height:411},isMobile:true,hasTouch:true}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000); await prep(p);
  const r=await p.evaluate(async()=>{ const R={}, att=ms=>new Promise(r=>setTimeout(r,ms)), B=()=>document.getElementById("epBacking"), tete=()=>document.querySelector("#epVamp .ep-vamp-m").textContent;
   document.querySelector('#epRail button[data-n="4"]').click(); await att(300);
   R.t0=B().textContent; R.nav=document.querySelectorAll("#epVamp .ep-mnav").length;
   document.querySelector('#epVamp .ep-mnav[data-s="1"]').click(); await att(300); R.tete1=tete();
   B().click(); await att(300); for(let i=0;i<80 && !_ebSonne;i++) await att(100); R.t1=B().textContent; R.on1=backingOn; R.mode1=_ebEtat.mode;
   for(let i=0;i<60 && _ebSonne<5;i++) await att(100);
   B().click(); await att(300); R.t2=B().textContent; R.on2=backingOn; R.rep=_ebReprise; R.tete2=tete();
   B().click(); await att(300); for(let i=0;i<40 && !backingOn;i++) await att(100); R.on3=backingOn; R.mode3=_ebEtat.mode; R.depart=_ebSonne;
   B().click(); await att(200);
   R.badge=/v(?:1[89]\d\d|17(?:6[8-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.t0==="▶ Jouer" && r.nav===2, 'étape 4 en paysage : « ▶ Jouer » et ‹ › autour du mode ('+r.t0+')');
  ok(/^‹Hirajoshi›$/.test(r.tete1.replace(/\s/g,"")), '› à l\'arrêt : on choisit Hirajoshi ('+r.tete1+')');
  ok(r.on1 && r.t1==="⏸ Pause" && r.mode1===1, 'lecture : part du mode choisi, le bouton devient ⏸ Pause');
  ok(!r.on2 && r.t2==="▶ Reprendre" && r.rep>=4 && /en pause/.test(r.tete2), '⏸ garde la mesure ('+r.rep+') et propose ▶ Reprendre');
  ok(r.on3 && r.mode3===1 && r.depart>=r.rep-1, '▶ Reprendre repart de là (mesure '+r.depart+')');
  const q=await b.newPage({viewport:{width:393,height:850},isMobile:true,hasTouch:true}); q.on('pageerror',e=>errs.push(e.message));
  await q.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await q.waitForTimeout(2000); await prep(q);
  const s=await q.evaluate(()=>document.getElementById("epBacking").textContent);
  ok(s==="▶ Accompagnement", 'portrait inchangé ('+s+')');
  ok(r.badge, 'badge ≥ v1768'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1768.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
