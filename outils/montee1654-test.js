// v1654 — Montée jazz : le m7 du début est x-R-5-b7-b3-x (Rém7 x-5-7-5-6-x en Do), le reste de la grille ne bouge pas.
// node outils/montee1654-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8'); const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 if(SAB) w.eval('MODAL_COLOR_PROGS.find(p=>p.name==="Montée jazz").steps[0].voicing="x-5-x-5-6-5"');
 const v=w.eval('MODAL_COLOR_PROGS.find(p=>p.name==="Montée jazz").steps.map(s=>s.voicing)');
 ok(v[0]==='x-5-7-5-6-x','Rém7 = x-5-7-5-6-x (en La : Sim7 x-2-4-2-3-x) — '+v[0]);
 const T=[40,45,50,55,59,64], pcs=v[0].split('-').map((x,i)=>x==='x'?null:(T[i]+ +x)%12).filter(x=>x!==null);
 ok(pcs[0]===2,'fondamentale (Ré) en basse');
 ok([...new Set(pcs)].sort((a,b)=>a-b).join(',')==='0,2,5,9','Ré Fa La Do, rien d\'autre');
 ok(v.slice(1).join(' ')==='3-x-3-4-3-x 8-10-9-8-8-8 8-x-7-8-8-x','les trois autres accords ne bougent pas');
 const tot=w.eval('MODAL_COLOR_PROGS.reduce((a,p)=>a+p.steps.length,0)'); ok(tot===119,'119 accords en tout ('+tot+')');
 ok(w.document.body.innerHTML.includes('v1654 · 13/12'),'badge v1654 · 13/12');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
