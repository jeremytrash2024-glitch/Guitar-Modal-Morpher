// v1703 — sur le grand manche, la rafale en cyan (pas le bleu des pastilles de la gamme), l'arrivée en jaune.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace('x.arr?"#f5c518":"#19e0ff"','x.arr?"#f5c518":"#2f7df6"');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 w.eval('enterApp(); const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-basse"); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g; _gridRafOn=true; renderFretboard();');
 w._rafG.montrer([{midi:69,corde:4,fret:10,lab:"6",arr:false},{midi:71,corde:4,fret:12,lab:"7",arr:false},{midi:74,corde:5,fret:10,lab:"3",arr:true}]);
 const pts=[...d.querySelectorAll('#rfgLayer circle.rfg-pt')]; const gamme=[...d.querySelectorAll('#board circle')].filter(c=>!c.closest('#rfgLayer')).map(c=>(c.getAttribute('fill')||'').toLowerCase());
 ok(pts.length===3,'3 pastilles de rafale sur le grand manche');
 const raf=pts.filter(c=>c.getAttribute('data-arr')==="0").map(c=>c.getAttribute('fill').toLowerCase()), arr=pts.filter(c=>c.getAttribute('data-arr')==="1").map(c=>c.getAttribute('fill').toLowerCase());
 ok(raf.every(f=>f==="#19e0ff"),'rafale en cyan ('+raf.join()+')'); ok(raf.every(f=>!gamme.includes(f)),'couleur que la gamme n\'utilise pas');
 ok(arr.length===1 && arr[0]==="#f5c518",'arrivée en jaune');
 ok(/v(170[3-9]|17[1-9]\d|1[89]\d\d) · /.test(d.body.innerHTML),'badge ≥ v1703');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
