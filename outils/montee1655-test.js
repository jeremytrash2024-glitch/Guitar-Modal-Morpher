// v1655 — Montée jazz : Sol7 10-x-9-10-8-x (Mi7 7-x-6-7-5-x en La) ; la main ne redescend plus en case 3.
// node outils/montee1655-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8'); const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 if(SAB) w.eval('MODAL_COLOR_PROGS.find(p=>p.name==="Montée jazz").steps[1].voicing="3-x-3-4-3-x"');
 const v=w.eval('MODAL_COLOR_PROGS.find(p=>p.name==="Montée jazz").steps.map(s=>s.voicing)');
 ok(v[1]==='10-x-9-10-8-x','Sol7 = 10-x-9-10-8-x (en La : Mi7 7-x-6-7-5-x) — '+v[1]);
 const T=[40,45,50,55,59,64], pcs=v[1].split('-').map((x,i)=>x==='x'?null:(T[i]+ +x)%12).filter(x=>x!==null);
 ok([...new Set(pcs)].sort((a,b)=>a-b).join(',')==='2,5,7,11','Sol Si Ré Fa, rien d\'autre');
 ok([v[0],v[2],v[3]].join(' ')==='x-5-7-5-6-x 8-10-9-8-8-8 8-x-7-8-8-x','les trois autres accords ne bougent pas');
 const c=x=>{ const n=x.split('-').filter(y=>y!=='x').map(Number); return n.reduce((a,b)=>a+b,0)/n.length; };
 let saut=0; for(let i=1;i<4;i++) saut=Math.max(saut,Math.abs(c(v[i])-c(v[i-1]))); ok(saut<=4,'la main ne fait plus de grand saut ('+saut.toFixed(1)+' case au plus)');
 const tot=w.eval('MODAL_COLOR_PROGS.reduce((a,p)=>a+p.steps.length,0)'); ok(tot===119,'119 accords en tout ('+tot+')');
 ok(w.document.body.innerHTML.includes('v1655 · 13/12'),'badge v1655 · 13/12');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
