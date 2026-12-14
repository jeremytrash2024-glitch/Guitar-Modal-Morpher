// v1676 — en portrait, la flèche ← (appBackBtn) reste affichée : en haut de page, en descendant, et sur une page courte.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
let Y=0;
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{};
   Object.defineProperty(w,'innerHeight',{get:()=>800}); Object.defineProperty(w,'innerWidth',{get:()=>393}); Object.defineProperty(w,'scrollY',{get:()=>Y}); }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, B=w.document.body;
 B.classList.add('in-app'); B.classList.remove('fab-cache');
 if(SAB) w.eval('setInterval(()=>{ if(scrollY<40) document.body.classList.add("fab-cache"); },100)');
 setTimeout(()=>{
  ok(!B.classList.contains('fab-cache'),'portrait, tout en haut : le ← est affiché');
  Y=300; w.dispatchEvent(new w.Event('scroll')); 
  ok(!B.classList.contains('fab-cache'),'portrait, en descendant : le ← reste affiché');
  Y=0; w.dispatchEvent(new w.Event('scroll'));
  setTimeout(()=>{
   ok(!B.classList.contains('fab-cache'),'retour en haut : toujours affiché');
   ok(+(w.document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]>=1676,'badge ≥ v1676');
   console.log(fail?'ROUGE ('+fail+')':'VERT'); process.exit(fail?1:0);
  },900);
 },900);
},1500);
