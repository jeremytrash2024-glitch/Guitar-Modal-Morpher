// v1751 — niveau de la nappe seule, son par son (RMS en dB, bande téléphone 300-3000 Hz, et plein spectre).
// node outils/mesure-nappe1751.js essai/complet.html <id de grille> [sons…]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const [F,ID,...S]=process.argv.slice(2); const SONS=S.length?S:["rhodes","pad","hammond","chaudeE","cordesE","orgueE","rhodesE"];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
 for(const son of SONS){ const p=await b.newPage();
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ const hp=ctx.createBiquadFilter(); hp.type='highpass'; hp.frequency.value=300; const lp=ctx.createBiquadFilter(); lp.type='lowpass'; lp.frequency.value=3000; const a=ctx.createAnalyser(); a.fftSize=2048; c0.call(hp,lp); c0.call(lp,a); const a2=ctx.createAnalyser(); a2.fftSize=2048; ctx.__ana=a; ctx.__ana2=a2; ctx.__in=hp; c0.call(this,a2); } c0.call(this,ctx.__in); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async([ID,son])=>{ initAudio(); await audioCtx.resume();
   const gr=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(x=>x.id===ID); _loadGridOntoBoard(gr);
   _nappeVoixId=son; const P=()=>{ _gridGuitarOn=false; _gridBassOn=false; _gridDrumsOn=false; _gridPhraseOn=false; _gridSoloOn=false; _gridNappeOn=true; _gridChoeurOn=false; };
   P(); toggleGridPlay(gr, document.createElement('button')); P();
   const a=audioCtx.__ana, a2=audioCtx.__ana2, buf=new Float32Array(2048); let s=0,s2=0,n=0; const T0=performance.now();
   await new Promise(res=>{ const iv=setInterval(()=>{ const t=(performance.now()-T0)/1000; if(t>=3){ a.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } a2.getFloatTimeDomainData(buf); for(const x of buf) s2+=x*x; } if(t>15){ clearInterval(iv); res(); } },25); });
   const eff=_nappeVoixCourante+(NAPP_ECH[_nappeVoixCourante]?("/"+((_nappEchTenue&&_nappEchTenue.voix.length)||0)+"v"):""); try{ stopGridPlay(true); }catch(e){} return [eff, +(10*Math.log10(s/n+1e-12)).toFixed(1), +(10*Math.log10(s2/n+1e-12)).toFixed(1)]; },[ID,son]);
  await p.close(); console.log(son.padEnd(9), 'joué:', String(r[0]).padEnd(8), 'tél.', r[1]+' dB', ' plein', r[2]+' dB'); }
 await b.close(); })();
