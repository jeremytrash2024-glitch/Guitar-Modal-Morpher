// v1675 — « Un diminué, quatre sorties » : Mi m7 en x-7-5-7-8-x, comme dans la Méthode (5.2).
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const g=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="jz-diminue-quatre-sorties")');
 if(SAB) g.chords.find(c=>c.name==="Em7").voicing="x-7-9-7-8-x";
 const em=g.chords.filter(c=>c.name==="Em7");
 ok(em.length===1 && em[0].voicing==="x-7-5-7-8-x",'Mi m7 en x-7-5-7-8-x');
 ok(!g.chords.some(c=>c.voicing==="x-7-9-7-8-x"),'plus de x-7-9-7-8-x dans la grille');
 ok(g.chords.length===16 && g.chords.find(c=>c.name==="Dm7").voicing==="x-5-7-5-6-x",'le reste de la grille inchangé');
 ok(/v1675/.test(w.document.getElementById('versionBadge').textContent),'badge v1675');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); process.exit(fail?1:0); },1500);
