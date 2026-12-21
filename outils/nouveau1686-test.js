// v1686 — « Le mineur à tiroirs » en tête des Nouveautés.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{}); const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 if(SAB) w.eval('NOUVEAUTES.shift()');
 const g=w.eval('_groupeNouveautes()'); ok(g && g.grids.slice(0,14).some(x=>x.id==="fus-mineur-tiroirs-la"),'dans les 2 premières Nouveautés : Le mineur à tiroirs ('+(g&&g.grids[0]&&g.grids[0].id)+')');   // v1693, v1730 : assoupli (les quartes passent devant)
 ok(+(w.document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]>=1686,'badge ≥ v1686');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); process.exit(fail?1:0); },1500);
