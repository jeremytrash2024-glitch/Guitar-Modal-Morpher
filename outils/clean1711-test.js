// v1711 — manche cadré du portrait dessiné comme l'outil Arpèges : cases de 80 (au lieu de 50), 5 cases, pastilles r 17 ;
// en paysage ou sans grille, cases de 50 ; les calques (rafale, Note en tête) tombent sur les mêmes cases que les pastilles.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('_activeGrid.chords.length) ? 80 : 50;','_activeGrid.chords.length) ? 50 : 50;'); fs.writeFileSync('/tmp/sab1711.html',h); F='file:///tmp/sab1711.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:851}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  const r=await p.evaluate(()=>{ const s=document.getElementById('board'); enterApp(); _activeGrid=null; renderFretboard(); const sans=window._FW;
    const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(x=>x.id==="fus-quartes-sowhat"); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g; _fbArpMode=2; _gridAudibleIdx=0; renderFretboard();
    const vb=s.getAttribute('viewBox').split(' ').map(Number), nums=s.querySelectorAll('.bz-num').length, rr=getComputedStyle(s.querySelector('g.note-hit circle')).r;
    // calque rafale : même case que la pastille de la même note
    const gg=s.querySelector('g.note-hit'), c=gg.querySelector('circle'), midi=+gg.getAttribute('data-midi'), cx=+c.getAttribute('cx'), cy=+c.getAttribute('cy');
    const corde=5-Math.round((cy-26)/54), fret=midi-[40,45,50,55,59,64][corde];
    _gridRafOn=true; window._rafG.montrer([{midi, corde, fret, lab:"R", arr:false}]); const rc=+s.querySelector('#rfgLayer circle').getAttribute('cx'); window._rafG.effacer(); _gridRafOn=false;
    return {sans, avec:window._FW, w:vb[2], nums, rr, cx, rc}; });
  ok(r.sans===80,'sans grille : le manche en grand de l\'Étude modale (v1836)');
  ok(r.avec===80 && r.nums===5 && r.w<=46+5*80+10,'portrait avec grille : cases de 80, 5 cases (comme l\'outil Arpèges)');
  ok(r.rr==="17px",'pastilles r 17, comme l\'outil');
  ok(Math.abs(r.cx-r.rc)<0.5,'la rafale tombe sur la même case que la pastille');
  await p.setViewportSize({width:851,height:393}); await p.waitForTimeout(300);
  const L=await p.evaluate(()=>{ renderFretboard(); return [window._FW, document.getElementById('board').classList.contains('board-zoom')]; });
  ok(L[0]===50 && !L[1],'en paysage : cases de 50, manche entier');
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1711,'badge ≥ v1711');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
