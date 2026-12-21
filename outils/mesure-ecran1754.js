// v1754 — niveau d'un accord joué hors grille (playMidiNotes "block"), son par son, RMS bande 300-3000 Hz sur 3 s.
// node outils/mesure-ecran1754.js essai/complet.html
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const F=process.argv[2]; const SONS=process.argv.length>3?process.argv.slice(3):["pad","chaudeE","cordesE","orgueE","rhodesE","guitar"];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
 for(const son of SONS){ const p=await b.newPage();
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ const hp=ctx.createBiquadFilter(); hp.type='highpass'; hp.frequency.value=300; const lp=ctx.createBiquadFilter(); lp.type='lowpass'; lp.frequency.value=3000; const a=ctx.createAnalyser(); a.fftSize=2048; c0.call(hp,lp); c0.call(lp,a); ctx.__ana=a; ctx.__in=hp; } c0.call(this,ctx.__in); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async(son)=>{ initAudio(); await audioCtx.resume(); if(NAPP_ECH[son]){ await _nappEchPrepare(son); }
   const tot=[]; for(const ch of [[45,52,55,60,64],[50,57,60,65,69],[43,50,55,59,62]]){ playMidiNotes(ch,"block",son);
    const buf=new Float32Array(2048); let s=0,n=0; const T0=performance.now();
    await new Promise(res=>{ const iv=setInterval(()=>{ const t=(performance.now()-T0)/1000; const a=audioCtx.__ana; if(t>=0.2 && a){ a.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } } if(t>3){ clearInterval(iv); res(); } },25); });
    tot.push(10*Math.log10(s/n+1e-12)); await new Promise(r=>setTimeout(r,2500)); }
   return tot.reduce((a,b)=>a+b,0)/tot.length; }, son);
  await p.close(); console.log(son.padEnd(9), r.toFixed(1)+' dB'); }
 await b.close(); })();
