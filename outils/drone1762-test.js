// v1762 — « j'ai que le drone » : la sortie générale ne reste plus coupée après un arrêt de grille pendant que l'horloge audio est arrêtée,
// et l'accompagnement de l'Étude rouvre la sortie comme le ▶ d'une grille.
// node outils/drone1762-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['if(_amGains.master && !_gridPlayOn){ const g=_amGains.master.gain, n=audioCtx.currentTime; g.cancelScheduledValues(n); g.setValueAtTime(0.8, n); }','if(_amGains.master && !_gridPlayOn) _amGains.master.gain.setValueAtTime(0.8, audioCtx.currentTime);'],
             sabotage2:['initAudio(); _amBus(); _ebSortieOuverte();','initAudio(); _amBus();'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1762.html', h.split(a).join(b)); F='essai/_sab1762.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ const a=ctx.createAnalyser(); a.fftSize=2048; ctx.__ana=a; } c0.call(this,ctx.__ana); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,1200));
   const rms=async ms=>{ const buf=new Float32Array(2048); let s=0,n=0; const t0=performance.now(); while(performance.now()-t0<ms){ audioCtx.__ana.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } await new Promise(r=>setTimeout(r,30)); } return 10*Math.log10(s/(n||1)+1e-12); };
   const att=ms=>new Promise(r=>setTimeout(r,ms)); _amBus();
   // 1. l'app passe en arrière-plan pendant un arrêt de grille : l'horloge audio s'arrête, puis repart
   await audioCtx.suspend(); stopGridPlay(); await att(1500); await audioCtx.resume(); await att(1500);
   R.master1=_amGains.master.gain.value;
   // 2. la sortie coupée par ailleurs : l'accompagnement la rouvre
   const g=_amGains.master.gain, n=audioCtx.currentTime; g.cancelScheduledValues(n); g.setValueAtTime(0.0001,n); await att(200);
   document.getElementById("epBacking").click(); R.rms=await rms(4000); R.master2=_amGains.master.gain.value; document.getElementById("epBacking").click();
   R.badge=/v(?:1[89]\d\d|17(?:6[2-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.master1>0.7, 'après l\'arrière-plan, la sortie générale est rouverte ('+r.master1.toFixed(4)+')');
  ok(r.master2>0.7 && r.rms>-40, 'l\'accompagnement rouvre la sortie et s\'entend ('+r.rms.toFixed(1)+' dB)');
  ok(r.badge, 'badge ≥ v1762'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1762.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
