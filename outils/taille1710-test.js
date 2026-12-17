// v1710 — manche cadré du portrait : pastilles de la taille de l'outil Arpèges, numéros de case et nom sous la dernière corde.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('svg#board.board-zoom g.note-hit circle{r:19px;}',''); fs.writeFileSync('/tmp/sab1710.html',h); F='file:///tmp/sab1710.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:851}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  const r=await p.evaluate(()=>{ const s=document.getElementById('board'); enterApp(); const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(x=>x.id==="fus-quartes-sowhat"); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g; _fbArpMode=2; _gridAudibleIdx=0; renderFretboard();
    const c=s.querySelector('g.note-hit circle').getBoundingClientRect(); const yb=Math.max(...[...s.querySelectorAll('line')].filter(l=>l.getAttribute('y1')===l.getAttribute('y2')).map(l=>+l.getAttribute('y1')));
    const nums=[...s.querySelectorAll('.bz-num')].map(t=>+t.getAttribute('y')); const nom=[...s.querySelectorAll('text')].find(t=>/^Arpège/.test(t.textContent));
    const vb=s.getAttribute('viewBox').split(' ').map(Number);
    return {d:c.width, h:s.getBoundingClientRect().height, yb, nums, nomY:nom?+nom.getAttribute('y'):0, vbH:vb[3]}; });
  ok(r.d>=27,'pastilles de ~30 px de diamètre, comme l\'outil Arpèges ('+r.d.toFixed(1)+' px)');
  ok(r.nums.length===5 && r.nums.every(y=>y>r.yb+10),'numéros de case sous la dernière corde');
  ok(r.nomY>Math.max(...r.nums) && r.nomY<=r.vbH,'nom de l\'arpège sous les numéros, dans le cadre');
  ok(r.h<=340,'pas plus haut que l\'outil Arpèges (v1711)');
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1710,'badge ≥ v1710');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
