const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8'); const errs=[]; const vc=new VirtualConsole(); vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,160)));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',beforeParse(w){
 w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{};
 const P=()=>new Proxy(function(){},{get:(t,k)=>k==='currentTime'?(Date.now()/1000):k==='value'?0:k==='sampleRate'?44100:k===Symbol.toPrimitive?()=>0:P(),apply:()=>P(),construct:()=>P()});
 w.AudioContext=w.webkitAudioContext=function(){ return P(); };
}});
const w=dom.window,d=w.document;
setTimeout(()=>{ const n0=errs.length; d.getElementById('homePaires').click();
 const played=[]; const vf=w.eval('voiceFn'); w.eval('voiceFn=function(v){ return (m,t,du)=>{ window.__n=(window.__n||0)+1; }; }');
 ['tqEcouter','tqMonter','tqQuartes','tqEnchainer'].forEach(id=>{ const b=d.getElementById(id); if(!b){console.log('absent',id);return;} b.click(); console.log(id, b.textContent, 'notes', w.__n); w.__n=0; b.click(); console.log('  stop ->', b.textContent); });
 setTimeout(()=>{ console.log('erreurs nouvelles:', errs.slice(n0)); process.exit(0); },800);
},2500);
