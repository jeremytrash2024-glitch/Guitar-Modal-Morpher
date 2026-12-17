// v1700 — réglages des Rafales sous l'interrupteur de la grille : cachés sur non, visibles sur oui ; ils règlent la carte.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
let html=require('fs').readFileSync(process.argv[2],'utf8');
if(SAB) html=html.replace('R.palier=((R.palier||1)%3)+1;','R.palier=1;');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 w.eval('enterApp(); const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-sowhat"); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g; _gridRafOn=false;');
 const ids=["rfgMat","rfgPal","rfgSens"], el=ids.map(i=>d.getElementById(i));
 ok(el.every(Boolean),'trois réglages sous l\'interrupteur ⚡ Rafales');
 if(el.every(Boolean)){
  w.eval('_gridSyncToggles()'); ok(el.every(b=>b.style.display==="none"),'cachés quand Rafales est sur non');
  const br=[...d.querySelectorAll('.grid-toggle')].find(b=>/⚡ Rafales/.test(b.textContent)); br.click();
  ok(w.eval('_gridRafOn') && el.every(b=>b.style.display===""),'visibles dès que Rafales passe sur oui');
  ok(br.nextElementSibling===el[0],'juste après l\'interrupteur');
  const R=w._raf.etat; R.matiere="gamme"; R.palier=1; R.sens=1; w.eval('_gridSyncToggles()');
  el[0].click(); ok(R.matiere==="triade" && /Arpège triade/.test(el[0].textContent),'matière : Gamme → Arpège triade');
  el[0].click(); el[0].click(); ok(R.matiere==="gamme",'… → Arpège 7e → Gamme');
  el[1].click(); ok(R.palier===2 && /Palier 2 · 5 notes/.test(el[1].textContent),'palier : 1 → 2 (5 notes)');
  el[1].click(); el[1].click(); ok(R.palier===1,'… → 3 → 1');
  el[2].click(); ok(R.sens===-1 && /descend/.test(el[2].textContent),'sens : monte → descend');
  ok(JSON.parse(w.localStorage.getItem("gmmRF")).sens===-1,'gardé pour la carte Rafales');
 }
 ok(/v(1[7-9]\d\d) · /.test(d.body.innerHTML),'badge ≥ v1700');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
