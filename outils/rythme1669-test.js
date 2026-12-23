// v1669 — rythmique +5 ; v1668 — « Deux notes changent de pays » : niveaux (basse −21, Phrase +4, Solo +3,5, koto +4) et kotoDb lu par le koto.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-byzantin-koto")');
 if(SAB) gr.rythmeDb=0;
 ok(gr.basseDb===-21,'basse −21 dB (mesuré : −26,3 dB RMS seule, comme la rythmique)');
 ok(gr.phraseDb===4 && gr.soloDb===3.5 && gr.kotoDb>=4,'flûte +4, shamisen +3,5, koto +4'); ok(gr.rythmeDb===5,'rythmique +5 (mesurée seule −21,3 dB, devant le koto)');
 // le koto lit kotoDb : on capte le gain posé
 const g=w.eval(`(()=>{ const ac=audioCtx; let gain=null; const fake={currentTime:0, createBufferSource(){ return {buffer:null, playbackRate:{setValueAtTime(){},exponentialRampToValueAtTime(){}}, connect(){}, start(){}}; }, createGain(){ const n={gain:{value:1}, connect(){}}; gain=n; return n; }};
   audioCtx=fake; const kb=_kotoBuffer, ks=_kotoSortie; _kotoBuffer=()=>({b:{},rate:1}); _kotoSortie=()=>({}); const ag=_activeGrid;
   _activeGrid=STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-byzantin-koto"); _kotoNoteGrille(64,0,1); const a=gain.gain.value;
   _activeGrid=STYLE_FAMILIES.find(f=>f.id==="prog").grids[0]; _kotoNoteGrille(64,0,1); const b=gain.gain.value;
   _kotoBuffer=kb; _kotoSortie=ks; _activeGrid=ag; audioCtx=ac; return [a,b]; })()`);
 ok(Math.abs(20*Math.log10(g[0]/g[1])-gr.kotoDb)<0.01,'kotoDb appliqué au koto ('+(20*Math.log10(g[0]/g[1])).toFixed(2)+' dB)');
 ok(/v1(669|6[7-9]\d|[7-9]\d\d) · /.test(w.document.body.innerHTML),'badge ≥ v1669');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
