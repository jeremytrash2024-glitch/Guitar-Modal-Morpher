// v1670 — « Deux notes changent de pays » : rythmique en électrique claire (plus la nylon).
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-byzantin-koto")');
 if(SAB) gr.voix="nylon";
 ok(gr.voix!=="nylon" && gr.guitare==="electric",'rythmique en électrique claire');
 ok(gr.rythmeDb===5 && gr.basseDb===-21 && gr.kotoDb===4,'niveaux v1668-1669 gardés (claire mesurée seule −20,8 dB)');
 ok(/v16(7\d|[8-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1670');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
