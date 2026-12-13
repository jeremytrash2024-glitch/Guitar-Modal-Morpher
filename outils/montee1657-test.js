// v1657 — « Montée jazz » : Do m(maj7) 8-x-9-8-8-x sur les mêmes cordes que Do m6 8-x-7-8-8-x ; seule la corde de Ré bouge.
// node outils/montee1657-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="jz-montee-jazz")'); const C=gr.chords;
 if(SAB) C[6].voicing="8-10-9-8-8-8";
 const f=v=>v.split('-');
 [[2,3],[6,7]].forEach(([a,b])=>{
   ok(C[a].name==='CmMaj7' && C[a].voicing==='8-x-9-8-8-x','accord '+(a+1)+' : Do m(maj7) en 8-x-9-8-8-x');
   const A=f(C[a].voicing), B=f(C[b].voicing), diff=A.map((x,i)=>x!==B[i]?i:-1).filter(i=>i>=0);
   ok(diff.length===1 && diff[0]===2 && A[2]==='9' && B[2]==='7','accords '+(a+1)+'→'+(b+1)+' : seule la corde de Ré bouge, case 9 → 7');
 });
 // les notes : Do Si Mi♭ Sol (R 7 b3 5)
 const T=[40,45,50,55,59,64], N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];
 const notes=v=>f(v).map((x,i)=>x==='x'?null:N[(T[i]+ +x)%12]).filter(Boolean).join(' ');
 ok(notes(C[2].voicing)==='C B D# G' && notes(C[6].voicing)==='C B D# G','Do m(maj7) = Do Si Mi♭ Sol');
 ok(notes(C[3].voicing)==='C A D# G','Do m6 = Do La Mi♭ Sol (inchangé)');
 ok(/v16(5[7-9]|[6-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1657');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
