// v1652 — niveau (RMS en dB, sortie entière) de ▶ Gamme, de l'Étude modale et d'une note de quiz : ancien synthé contre guitare.
// node outils/niveau1652.js ancien.html nouveau.html   (servis depuis la racine en http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const [A,B]=process.argv.slice(2);
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
 async function mesurer(f){ const p=await b.newPage();
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ ctx.__ana=ctx.createAnalyser(); ctx.__ana.fftSize=2048; c0.call(ctx.__ana,t); } return c0.call(this,ctx.__ana,...r); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+f,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ initAudio(); await audioCtx.resume();
   const rms=async(fn,ms)=>{ await new Promise(r=>setTimeout(r,600)); const a=audioCtx.__ana, buf=new Float32Array(a.fftSize); let s=0,n=0; fn(); const t0=performance.now();
     await new Promise(res=>{ const iv=setInterval(()=>{ a.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } if(performance.now()-t0>ms){ clearInterval(iv); res(); } },20); }); return +(10*Math.log10(s/n+1e-12)).toFixed(1); };
   const m=modeOf(appState.target); playSoloTouche(getNoteMidi(appState.root,3)); playScaleUp(m); await new Promise(r=>setTimeout(r,3500));
   return { gamme: await rms(()=>playScaleUp(m), 3200), quiz: await rms(()=>playPluck(getNoteMidi(appState.root,3)), 1200), solo: await rms(()=>playSoloTouche(getNoteMidi(appState.root,3)), 1200) }; });
  await p.close(); return r; }
 console.log('ancien',JSON.stringify(await mesurer(A))); console.log('nouveau',JSON.stringify(await mesurer(B)));
 await b.close(); })();
