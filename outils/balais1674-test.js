// v1674 — le kit Balais sort 3 dB plus bas que le niveau calculé ; les autres kits ne bougent pas.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 if(SAB) w.eval('BATT_KIT_DB.brush=0');
 // faux contexte : buffers de même énergie, pour isoler le réglage par kit
 w.eval(`(function(){ const mk=()=>({getChannelData:()=>new Float32Array(4800).fill(0.1),sampleRate:48000,numberOfChannels:1,length:4800});
   var fake={}; audioCtx=fake; _battEchOn=true; _renderDrumBuffer=function(){return mk();};
   _battEch={ctx:fake,bufs:new Proxy({},{get:()=>mk()}),gains:{}}; })()`);
 const g=(t,k,gr)=>{ const r=w.eval(`_battEchBuf("${t}","${k}","${gr}")`); return r?r.g:null; };
 const db=x=>20*Math.log10(x);
 ok(Math.abs(db(g("snare","acoustic","bossa"))+3)<0.01,'bossa (balais) : −3 dB');
 ok(Math.abs(db(g("kick","acoustic","pompe"))+3)<0.01,'manouche (balais) : −3 dB');
 ok(Math.abs(db(g("snare","acoustic","prog5")))<0.01 && Math.abs(db(g("kick","jazz","jazz")))<0.01 && Math.abs(db(g("kick","rock","rock")))<0.01,'Room, Jazz, Rock : inchangés');
 ok(+(w.document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]>=1674,'badge ≥ v1674');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); process.exit(fail?1:0); },1500);
