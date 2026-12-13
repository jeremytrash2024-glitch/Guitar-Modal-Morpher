// v1663 — palier 4 de la Méthode : Mi m7 x-7-5-7-8-x (substitution tritonique) et 0-2-2-0-3-0 (note qui frotte).
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const T=[40,45,50,55,59,64], N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];
const notes=v=>v.split('-').map((x,i)=>x==='x'?null:N[(T[i]+ +x)%12]).filter(Boolean);
setTimeout(()=>{ const w=dom.window; try{
 const G=id=>w.eval(`STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="${id}")`);
 const A=G('jz-substitution-triton').chords, B=G('jz-notes-qui-frottent').chords;
 if(SAB){ A[8].voicing="x-7-9-7-8-x"; }
 ok(A.length===16,'substitution : 16 accords');
 const em=A.filter(c=>c.name==='Em7'); ok(em.length===2 && em.every(c=>c.voicing==='x-7-5-7-8-x'),'substitution : les deux Mi m7 en x-7-5-7-8-x');
 const n=notes('x-7-5-7-8-x'); ok(n[0]==='E'&&n.includes('G')&&n.includes('D'),'Mi grave, Sol, Ré');
 ok(A.filter(c=>c.name==='Dm7').every(c=>c.voicing==='x-5-3-5-6-x'),'Ré m7 inchangé (même forme deux cases plus bas)');
 ok(B.length===7 && B[5].name==='Em7' && B[5].voicing==='0-2-2-0-3-0','note qui frotte : Mi m7 en 0-2-2-0-3-0');
 ok(B.every(c=>c.voicing.split('-').filter(x=>x==='0').length<=3),'note qui frotte : trois cordes à vide au plus');
 ok(B[6].voicing==='x-3-2-0-0-2' && B[0].voicing==='x-x-0-2-1-1','les autres accords inchangés');
 ok(/v16(6[3-9]|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1663');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
