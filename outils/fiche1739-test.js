// v1739 — fiche 📋 : une grille à arpège fixé le dit en tête (« Arpèges choisis par la grille… ») et garde son arpège quel que soit « Arpège depuis » ;
// une grille sans arpège fixé garde la ligne « Arpèges : 4 notes depuis la … ».
// node outils/fiche1739-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['"Arpèges choisis par la grille (le réglage','"(le réglage'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1739.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1739.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]), out={};
   const lire=async(id,d)=>{ _fbArpDepuis=d; const gr=G.find(g=>g.id===id); _loadGridOntoBoard(gr); renderGridChords(gr); document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,120));
     return {dep:[...document.querySelectorAll("#grilleFiche .sf-depuis")].map(t=>t.textContent).join(" | "), arps:[...document.querySelectorAll("#grilleFiche .sf-arp .sf-titre-cel")].map(t=>t.textContent).join(",")}; };
   out.f0=await lire("fus-sixte-doigt",0); out.f6=await lire("fus-sixte-doigt",5); out.s2=await lire("fus-quartes-sowhat",2);
   out.l6=await lire("bossa-domineur",5); _fbArpDepuis=0; return out; });
  ok(/Arpèges choisis par la grille/.test(R.f0.dep) && !/4 notes depuis/.test(R.f0.dep), 'Le doigt qui descend : l\'en-tête dit « Arpèges choisis par la grille » ('+R.f0.dep+')');
  ok(R.f0.arps===R.f6.arps && /Fa# m7♭5/.test(R.f0.arps), 'Le doigt qui descend : le même arpège avec « depuis R » et « depuis la 6 » ('+R.f6.arps+')');
  ok(/Arpèges choisis par la grille/.test(R.s2.dep) && /Do maj7/.test(R.s2.arps), 'So What : arpège de la grille, dit en tête');
  ok(/4 notes depuis la 6 /.test(R.l6.dep) && !/choisis par la grille/.test(R.l6.dep), 'Bossa mineure (sans arpège fixé) : « 4 notes depuis la 6 »');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1739.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
