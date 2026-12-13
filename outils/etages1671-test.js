// v1671 — « Deux notes changent de pays » : chacun son étage et son moment.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const T=[40,45,50,55,59,64];
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-byzantin-koto")'), M=n=>w.eval(`_phraseMidi("${n}")`);
 if(SAB) gr.phrase.push(["B4",1,1]);
 const K=[...gr.kotoMotif,...gr.kotoMotif2].map(c=>M(c[1])), G=gr.chords.flatMap(c=>c.voicing.split('-').map((x,i)=>x==='x'?null:T[i]+ +x).filter(x=>x!==null));
 ok(Math.min(...K)===76 && Math.max(...K)===88,'koto entre Mi 5 et Mi 6');
 ok(Math.max(...G)<Math.min(...K),'la guitare reste sous le koto (aigu '+Math.max(...G)+' < '+Math.min(...K)+')');
 const sc=c=>typeof c.scale==='string'?c.scale:c.scale.family; const byz=gr.chords.map(c=>/hungarian/.test(sc(c)));
 const barOf=b=>Math.floor(b/5);
 ok(gr.phrase.every(n=>byz[barOf(n[1])] && barOf(n[1]+n[2]-0.01)===barOf(n[1])),'la flûte ne joue que sur les accords byzantins');
 ok(gr.chords.every((c,i)=>byz[i] ? !c.soloEcrit : (Array.isArray(c.soloEcrit)&&c.soloEcrit.length>0)),'le shamisen écrit sur les 5 accords japonais, rien sur les byzantins');
 ok(gr.chords.every(c=>!c.soloEcrit || c.soloEcrit.every(e=>e[0]+e[2]<=5)),'les phrases du shamisen tiennent dans leur mesure');
 ok(gr.phrase.some(n=>n[0]==='G#4') && gr.phrase.some(n=>n[0]==='D#5'),'la flûte porte le Sol# et le Ré#');
 ok(gr.kotoDb===6,'koto +6 (mesuré −30,4 dB RMS en haut à +4)');
 ok(/v16(7[1-9]|[8-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1671');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
