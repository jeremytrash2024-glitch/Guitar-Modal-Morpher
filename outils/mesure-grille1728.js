// v1728 — niveaux d'une grille partie par partie (RMS en dB dans la bande téléphone 300-3000 Hz).
// node outils/mesure-grille1728.js essai/complet.html <id de grille>   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const [F,ID]=process.argv.slice(2);
const PARTS={ rythmique:{g:1}, basse:{b:1}, batterie:{d:1}, sax:{p:1,t:[1,19]}, solo:{s:1,t:[21,39]}, nappeChoeur:{n:1,c:1}, tout:{g:1,b:1,d:1,p:1,s:1,n:1,c:1,t:[1,39]} };
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); const out={};
 for(const [nom,P] of Object.entries(PARTS)){ const p=await b.newPage();
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ const hp=ctx.createBiquadFilter(); hp.type='highpass'; hp.frequency.value=300; const lp=ctx.createBiquadFilter(); lp.type='lowpass'; lp.frequency.value=3000; const a=ctx.createAnalyser(); a.fftSize=2048; c0.call(hp,lp); c0.call(lp,a); ctx.__ana=a; ctx.__in=hp; } c0.call(this,ctx.__in); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  out[nom]=await p.evaluate(async([ID,P])=>{ initAudio(); await audioCtx.resume();
   let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===ID && !gr) gr=x; }));
   _loadGridOntoBoard(gr);
   _gridGuitarOn=!!P.g; _gridBassOn=!!P.b; _gridDrumsOn=!!P.d; _gridPhraseOn=!!P.p; _gridSoloOn=!!P.s; _gridNappeOn=!!P.n; _gridChoeurOn=!!P.c;
   toggleGridPlay(gr, document.createElement('button'));
   _gridGuitarOn=!!P.g; _gridBassOn=!!P.b; _gridDrumsOn=!!P.d; _gridPhraseOn=!!P.p; _gridSoloOn=!!P.s; _gridNappeOn=!!P.n; _gridChoeurOn=!!P.c;
   const [t0,t1]=P.t||[1,19]; const a=audioCtx.__ana, buf=new Float32Array(a.fftSize); let s=0,n=0; const T0=performance.now();
   await new Promise(res=>{ const iv=setInterval(()=>{ const t=(performance.now()-T0)/1000; if(t>=t0){ a.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } } if(t>t1){ clearInterval(iv); res(); } },25); });
   try{ stopGridPlay(true); }catch(e){} return +(10*Math.log10(s/n+1e-12)).toFixed(1); },[ID,P]);
  await p.close(); console.log(nom.padEnd(12), out[nom]+' dB'); }
 await b.close(); })();
