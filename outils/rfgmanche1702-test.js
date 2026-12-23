// v1702 — la rafale se voit sur la grille : petit manche (portrait) et grand manche (paysage), rafale en bleu, arrivée en jaune, la note jouée s'allume.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('if(_gridRafOn && window._rafG) try{ window._rafG.programmer(','if(false && window._rafG) try{ window._rafG.programmer('); fs.writeFileSync('/tmp/sab1702.html',h); F='file:///tmp/sab1702.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ for(const [nom,vp] of [["portrait",{width:393,height:851}],["paysage",{width:851,height:393}]]){
  const p=await b.newPage({viewport:vp}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  const r=await p.evaluate(async(nom)=>{ const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-basse"); enterApp(); initAudio(); _loadGridOntoBoard(gr); renderGridChords(gr); _activeGrid=gr;
    _gridRafOn=true; window._raf.etat.palier=1; window._raf.etat.sens=1; window._raf.etat.matiere="gamme"; _gridSyncToggles();
    const vide=!!document.querySelector('#rfgManche .rfg-pt');   // v1804 : la prochaine rafale, plus de texte d'attente
    toggleGridPlay(gr, document.getElementById("gridPlayBtn")||document.createElement("button"));
    const vus=[]; let petit=0, grand=0, notes=null; for(let k=0;k<24;k++){ await new Promise(r=>setTimeout(r,500)); const j=document.querySelector('.rfg-pt.rf-joue'); vus.push(j?(j.getAttribute('data-arr')==="1"?"A":"r"):".");
      petit=Math.max(petit,document.querySelectorAll('#rfgManche .rfg-pt').length); grand=Math.max(grand,document.querySelectorAll('#rfgLayer .rfg-pt').length); if(window._rafG.etat()) notes=window._rafG.etat().notes; }
    stopGridPlay(); /* v1801 : un vrai Stop, la pause garde la rafale */ await new Promise(r=>setTimeout(r,300));
    return {vide, vus:vus.join(""), petit, grand, notes, apres:document.querySelectorAll('#rfgLayer .rfg-pt').length}; }, nom);
  ok(r.vide,nom+' : avant la 1re rafale, le petit manche montre déjà la prochaine');
  ok(/r/.test(r.vus) && /A/.test(r.vus),nom+' : les notes de la rafale puis l\'arrivée s\'allument en lecture ('+r.vus+')');
  ok(r.petit===4 && r.grand===4,nom+' : 3 notes + l\'arrivée sur le petit manche et sur le grand');
  ok(r.notes && r.notes.filter(n=>n.arr).length===1 && r.notes[r.notes.length-1].arr && r.notes.every(n=>n.fret>=1&&n.fret<=12),nom+' : une seule arrivée (en jaune), à la fin, cases 1 à 12');
  ok(r.notes && Math.max(...r.notes.map(n=>n.fret))-Math.min(...r.notes.map(n=>n.fret))<=4,nom+' : une position de main (5 cases)');
  ok(r.apres===0,nom+' : à l\'arrêt, le grand manche est nettoyé');
  await p.close(); }
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
