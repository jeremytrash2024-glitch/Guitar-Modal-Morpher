const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e)));
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
setTimeout(async ()=>{ const w=dom.window; const tick=ms=>new Promise(r=>setTimeout(r,ms));
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; toggleGridPlay=function(gr){ window.__joue=gr.id; };');
 let bad=[], n=0;
 for(const axe of ['style','lecon']){
  w.eval('_axe="'+axe+'"');
  const map=w.eval('EMO_GRILLES');
  for(const [emo,ids] of Object.entries(map)) for(const id of ids){
   w.__joue=null; w.eval('_emoJouerGrille("'+id+'")'); await tick(140); n++;
   const a=w.eval('_activeGrid&&_activeGrid.id');
   if(a!==id||w.__joue!==id) bad.push(axe+':'+emo+':'+id+'→'+a+'/'+w.__joue);
  }}
 console.log(n+' lancements, ratés : '+bad.length, bad.slice(0,5).join(' | '), 'erreurs JS : '+errs.length, errs.slice(0,2).join(' | '));
 process.exit(bad.length||errs.length?1:0); },3500);
