// v1666 — « Deux noms, un seul accord » : Sol m9 en x-10-8-10-10-x, avec le Sib.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const T=[40,45,50,55,59,64], N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];
setTimeout(()=>{ const w=dom.window; try{
 const C=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="jz-deux-noms-un-accord")').chords;
 if(SAB) C[2].voicing="x-10-x-10-10-10";
 ok(C.length===5,'5 accords');
 const g=C.filter(c=>c.name==='Gm9'); ok(g.length===2 && g.every(c=>c.voicing==='x-10-8-10-10-x'),'les deux Sol m9 en x-10-8-10-10-x');
 g.forEach(c=>{ const n=c.voicing.split('-').map((x,i)=>x==='x'?null:N[(T[i]+ +x)%12]).filter(Boolean); ok(n[0]==='G'&&n.includes('A#')&&n.includes('F')&&n.includes('A'),'Sol, Sib, Fa, La'); });
 ok(C[0].voicing==='x-x-7-8-8-8'&&C[3].voicing==='x-x-7-8-8-8'&&C[1].voicing==='10-x-10-11-11-11','La m7b5, Ré 7alt, Do m6 inchangés');
 ok(w.document.body.innerHTML.split('x-10-x-10-10-10').length-1===3,'les autres grilles gardent leur x-10-x-10-10-10');
 ok(/v16(6[6-9]|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1666');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
