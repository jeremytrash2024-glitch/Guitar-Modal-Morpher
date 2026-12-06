// OBSOLÈTE depuis v1640 : la légende du bas n’écrit plus de nom de gamme (voir legende1640-test.js).
// v1639 — la légende sous le manche (« Ré mixolydien ») suit la gamme affichée quand on feuillette à l'arrêt
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(async ()=>{ const w=dom.window, d=w.document, tick=ms=>new Promise(r=>setTimeout(r,ms||0));
 w.eval('initAudio=()=>{}; toggleGridPlay=function(){};'); w.eval('_emoJouerGrille("jz-basse-marche")'); await tick(400);
 w.eval('_paysPause=0; _paysAfficher(_activeGrid.chords[2]);');   // la lecture vient d'annoncer Ré 7
 const lab=()=>(d.getElementById('paysLabel')||{}).textContent||'';
 ok(lab()==='Ré mixolydien','en lecture, Ré 7 annonce « Ré mixolydien »');
 w.eval('_paysAfficher(null)');   // arrêt
 const vus=[]; let accord=true;
 for(let k=0;k<6;k++){ w.eval('_gammeVoir(1)'); await tick(); const h=d.getElementById('gridScaleNow').textContent.replace('🎯 ',''); const att=h.split(' ')[0]+' '+h.slice(h.indexOf(' ')+1).replace(/^./,c=>c.toLowerCase()); vus.push(lab()); if(lab()!==att) accord=false; }
 ok(accord,'‹ › six fois : la légende du bas suit chaque gamme du bandeau');
 ok(vus.includes('Si phrygien dominant') && !vus.includes('Ré mixolydien') || vus.filter(x=>x==='Ré mixolydien').length===1,'… dont Si phrygien dominant ('+vus.join(' / ')+')');
 w.eval('_gridMontrerGamme(_activeGrid.chords[1])'); await tick();
 ok(lab()==='La dorien','carte La m7 touchée à l\'arrêt : « '+lab()+' »');
 w.eval('_paysAfficher(_activeGrid.chords[4])'); ok(lab()==='Do lydien','la lecture reprend : la légende s\'annonce toujours au changement d\'accord');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
},1500);
