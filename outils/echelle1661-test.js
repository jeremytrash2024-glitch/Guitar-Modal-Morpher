// v1661 — « Échelle des modes 4/7 · La dorien » : Mi m7 en 0-2-2-0-3-0 (comme dans la Méthode), les trois autres accords inchangés.
// node outils/echelle1661-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="fk-echelle-dorien")'); const C=gr.chords;
 if(SAB) C[3].voicing="x-7-9-7-8-x";
 ok(C.length===4,'4 accords');
 ok(C[0].voicing==='5-x-5-5-5-x' && C[1].voicing==='3-x-4-4-3-x' && C[2].voicing==='2-x-2-2-1-x','La m7, Sol maj7, Fa# m7b5 inchangés');
 ok(C[3].name==='Em7' && C[3].voicing==='0-2-2-0-3-0','Mi m7 en 0-2-2-0-3-0');
 const T=[40,45,50,55,59,64], N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];
 const notes=v=>v.split('-').map((x,i)=>x==='x'?null:N[(T[i]+ +x)%12]).filter(Boolean);
 const n=notes(C[3].voicing); ok(new Set(n).size===4 && ['E','G','B','D'].every(x=>n.includes(x)) && n[0]==='E','Mi m7 = Mi Sol Si Ré, Mi à la basse');
 const ouv=C[3].voicing.split('-').filter(x=>x==='0').length; ok(ouv<=3,'au plus trois cordes à vide ('+ouv+')');
 ok(gr.desc.includes('Em7 (0-2-2-0-3-0)') && !gr.desc.includes('x-7-9-7-8-x'),'la description donne le nouveau doigté');
 ok(/v16(6[1-9]|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1661');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
