// node outils/nitti1797-test.js <fichier> — « La basse qui monte » : basse aux doigts enregistrée, notes ENTENDUES à la hauteur écrite, la montée Do Mi Fa Fa# Sol La sans saut d'octave
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});const p=await b.newPage();const err=[];p.on('pageerror',e=>err.push(e.message));
await p.goto('http://127.0.0.1:8766/'+process.argv[2]+'?brut',{waitUntil:'load',timeout:120000});await p.waitForTimeout(2500);
const r=await p.evaluate(async()=>{initAudio();await audioCtx.resume();let gr=null;STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{if(x.id==='fus-nitti-basse-monte'&&!gr)gr=x}));
 const out=[],o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(t){const st=_bassEch.fingerReel;if(st&&st.bufs)for(const k in st.bufs)if(st.bufs[k]===this.buffer)out.push([t,Math.round(+k+12*Math.log2(this.playbackRate.value))]);return o.apply(this,arguments)};
 _loadGridOntoBoard(gr);toggleGridPlay(gr,document.createElement('button'));await new Promise(r=>setTimeout(r,25000));const m=_bassTimbre;try{stopGridPlay(true)}catch(e){}return {m,out:out.sort((a,b)=>a[0]-b[0]).map(x=>x[1])}});
const V=[36,48,43,39,40,52,48,42,41,53,48,43,42,54,48,44,43,55,48,44,45,57,52,37,38,50,45,30,31,43,38,35];let ko=0;const ok=(c,t)=>{console.log((c?'OK   ':'FAIL ')+t);if(!c)ko++};
ok(r.m==='fingerReel','son : '+r.m);ok(JSON.stringify(r.out.slice(0,32))===JSON.stringify(V),'notes entendues : '+r.out.slice(0,32).join(' '));ok(!err.length,'aucune erreur JS '+err.join());console.log(ko?'ROUGE':'VERT');await b.close();process.exit(ko?1:0)})();
