// v1755 — niveaux de l'accompagnement de l'Étude modale, partie par partie (RMS bande 300-3000 Hz, 8 mesures à ♩ 80,
// La mixolydien → lydien dominant → altéré). node outils/mesure-etude1755.js essai/complet.html [basse nappe guit phrase tout]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const F=process.argv[2]; const PARTS=process.argv.length>3?process.argv.slice(3):["basse","nappe","guit","phrase","tout"];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
 for(const part of PARTS){ const p=await b.newPage();
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ const hp=ctx.createBiquadFilter(); hp.type='highpass'; hp.frequency.value=300; const lp=ctx.createBiquadFilter(); lp.type='lowpass'; lp.frequency.value=3000; const a=ctx.createAnalyser(); a.fftSize=2048; c0.call(hp,lp); c0.call(lp,a); ctx.__ana=a; ctx.__in=hp; } c0.call(this,ctx.__in); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async(part)=>{ initAudio(); await audioCtx.resume(); try{ document.getElementById("homeStudy").click(); }catch(e){} await new Promise(r=>setTimeout(r,800));
   if(typeof droneOn!=="undefined" && droneOn) toggleDrone();
   appState.root="A"; appState.chain=[{family:"major",idx:4},{family:"melodicMinor",idx:3},{family:"melodicMinor",idx:6}]; onChainChanged({resetMorph:true});
   const ts=document.getElementById("tempoSlider"); ts.value="80"; ts.dispatchEvent(new Event("input"));
   for(const k in EB_COUPE) EB_COUPE[k]=(part!=="tout" && k!==part);
   startBacking(); const buf=new Float32Array(2048); let s=0,n=0; const T0=audioCtx.currentTime; let deb=null;
   await new Promise(res=>{ const iv=setInterval(()=>{ const a=audioCtx.__ana; if(_ebProchaine && deb===null && audioCtx.currentTime>_ebProchaine-1) deb=audioCtx.currentTime; if(deb!==null && a){ a.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } } if(deb!==null && audioCtx.currentTime-deb>24){ clearInterval(iv); res(); } },25); });
   stopBacking(); return 10*Math.log10(s/n+1e-12); }, part);
  await p.close(); console.log(part.padEnd(7), r.toFixed(1)+' dB'); }
 await b.close(); })();
