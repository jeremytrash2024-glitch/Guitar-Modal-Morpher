// v1664 — gamme altérée : degrés R b9 #9 3 #11 b13 b7, formule inchangée, manche cohérent.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const M=w.eval('SCALES.melodicMinor.modes[6]');
 if(SAB) M.intervals[3]="b4";
 ok(/Altéré/.test(M.name),'mode 7 du mineur mélodique = altérée');
 ok(JSON.stringify(M.formula)==='[0,1,3,4,6,8,10]','formule inchangée');
 ok(JSON.stringify(M.intervals)==='["R","b9","#9","3","#11","b13","b7"]','degrés écrits en dominante');
 ok(w.eval('_degLabelFromScale(4, SCALES.melodicMinor.modes[6])')==='3' && w.eval('_degLabelFromScale(8, SCALES.melodicMinor.modes[6])')==='b13','Si = 3, Ré# = b13 pour Sol');
 const svg=w.eval('buildFullScaleFretboardSVG("G", SCALES.melodicMinor.modes[6].formula, SCALES.melodicMinor.modes[6].intervals)');
 const lab=[...svg.querySelectorAll('text')].map(t=>t.textContent);
 ok(lab.includes('3') && lab.includes('#11') && !lab.includes('b4') && !lab.includes('b6'),'le manche affiche 3 et #11, plus b4 ni b6');
 ok(JSON.stringify(w.eval('SCALES.harmonicMinor.modes[6].intervals'))==='["R","b2","b3","b4","b5","b6","bb7"]','ultralocrien inchangé');
 ok(/v16(6[4-9]|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1664');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
