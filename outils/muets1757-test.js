// v1757 — Étude modale : « Animer le passage » et « Arpège qui glisse » s'entendent au téléphone.
// node outils/muets1757-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['Math.round(69+12*Math.log2(freq/440))+24','Math.round(69+12*Math.log2(freq/440))'],   // l'arpège reste en bas
             sabotage2:['try{ _animSon(st, but===100); }catch(e){}','']};                                   // Animer muet
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1757.html', h.split(a).join(b)); F='essai/_sab1757.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ const hp=ctx.createBiquadFilter(); hp.type='highpass'; hp.frequency.value=300; const lp=ctx.createBiquadFilter(); lp.type='lowpass'; lp.frequency.value=3000; const a=ctx.createAnalyser(); a.fftSize=2048; c0.call(hp,lp); c0.call(lp,a); ctx.__ana=a; ctx.__in=hp; } c0.call(this,ctx.__in); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   if(isDronePlaying) toggleDrone();
   const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   appState.root="A"; appState.chain=[{family:"major",idx:3},find("Lydien b3"),find("Diminuée (demi-ton)")]; onChainChanged({resetMorph:true});
   document.getElementById("morphSlider").value="50"; document.getElementById("morphSlider").dispatchEvent(new Event("input"));   // passage 2 (global 50 = début du 2e)
   const rms=async ms=>{ const buf=new Float32Array(2048); let s=0,n=0; const t0=performance.now(); while(performance.now()-t0<ms){ if(audioCtx.__ana){ audioCtx.__ana.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } } await new Promise(r=>setTimeout(r,30)); } return 10*Math.log10(s/(n||1)+1e-12); };
   const solo=[]; const s0=window.playSoloTouche; window.playSoloTouche=function(m,w,d,v){ solo.push({m, t:(w||audioCtx.currentTime)-audioCtx.currentTime}); return s0.apply(this,arguments); };
   let nap=0; const n0=window.playNappeEchNote; window.playNappeEchNote=function(){ nap++; return n0.apply(this,arguments); };
   R.step=appState.chainStep;
   document.getElementById("epAnimer").click(); R.animRms=await rms(2200); R.anim=solo.splice(0); R.animNappe=nap;
   await new Promise(r=>setTimeout(r,1500)); R.silence=await rms(600);
   document.getElementById("epArp").click(); R.arpRms=await rms(3500); R.arp=solo.splice(0).map(x=>x.m);
   R.pad=(typeof arpPadVoices!=="undefined") ? arpPadVoices.map(v=>Math.round(v.osc.frequency.value)) : [];
   document.getElementById("epArp").click(); window.playSoloTouche=s0; window.playNappeEchNote=n0;
   R.badge=/v(?:1[89]\d\d|17(?:5[7-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.step===1, 'passage 2 : Lydien b3 → Diminuée ('+r.step+')');
  ok(r.anim.length===2 && r.anim[0].m%12===11 && r.anim[1].m%12===10 && r.anim[1].t-r.anim[0].t>0.6 && r.anim.every(x=>x.m>=64 && x.m<=76), 'Animer : Si tenu, puis La# quand le manche bascule ('+r.anim.map(x=>x.m+'@'+x.t.toFixed(2)).join(' ')+')');
  ok(r.animNappe>0, 'Animer : la nappe joue ('+r.animNappe+' notes)');
  ok(r.animRms>r.silence+15, 'Animer s\'entend dans la bande du téléphone ('+r.animRms.toFixed(1)+' dB, silence '+r.silence.toFixed(1)+')');
  ok(r.arp.length>=3 && r.arp.every(m=>m>=69 && m<=81), 'Arpège : guitare du Solo entre La4 et La5 ('+r.arp.join(' ')+')');
  ok(r.pad.length>0 && r.pad.every(f=>f>=200), 'nappe de l\'arpège au-dessus de 200 Hz ('+r.pad.join(' ')+')');
  ok(r.arpRms>r.silence+15, 'Arpège s\'entend dans la bande du téléphone ('+r.arpRms.toFixed(1)+' dB)');
  ok(r.badge, 'badge ≥ v1757'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1757.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
