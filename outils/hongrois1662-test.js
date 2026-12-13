// v1662 — détour hongrois : Mi(b13) en x-7-6-5-5-x (Mi Sol# Do), les 17 autres accords inchangés.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="prog-phrygien-hongrois")'); const C=gr.chords;
 if(SAB) C[0].voicing="x-x-2-4-1-4";
 ok(C.length===18,'18 accords');
 ok(C[0].name==='E(b13)' && C[0].voicing==='x-7-6-5-5-x','Mi(b13) en x-7-6-5-5-x');
 const T=[40,45,50,55,59,64], N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];
 const n=C[0].voicing.split('-').map((x,i)=>x==='x'?null:N[(T[i]+ +x)%12]).filter(Boolean);
 ok(n[0]==='E' && n.includes('G#') && n.includes('C') && !n.includes('F'),'Mi grave, Sol#, Do');
 const fr=C[0].voicing.split('-').filter(x=>x!=='x').map(Number); ok(Math.max(...fr)-Math.min(...fr)<=3,'écart de 3 cases au plus');
 ok(C[1].voicing==='x-0-0-9-6-8' && C[17].voicing==='x-x-2-1-0-1','les autres accords inchangés');
 ok(/v16(6[2-9]|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1662');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
