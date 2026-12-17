// v1712 — manche cadré, « arpège seul » : dans les 5 cases montrées, toutes les cases de l'arpège sur toutes les cordes (comme l'outil).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace("(window._FW||50)!==80) ? (()=>{   // v1712","true) ? (()=>{   // v1712"); fs.writeFileSync('/tmp/sab1712.html',h); F='file:///tmp/sab1712.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:851}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  const r=await p.evaluate(()=>{ const s=document.getElementById('board'); enterApp(); let manque=null, cas=0; const TUN=[64,59,55,50,45,40];
    for(const id of ["fus-quartes-sowhat","fus-quartes-glissent","fus-mineur-tiroirs-la"]){ const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(x=>x.id===id); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g;
      for(const ext of [3,4,5]) for(let i=0;i<g.chords.length;i++){ _fbArpMode=2; _fbArpExt=ext; _gridAudibleIdx=i; _fbArp=null; renderFretboard(); cas++;
        const vb=s.getAttribute('viewBox').split(' ').map(Number), FW=window._FW, a=Math.round((vb[0]+3-46)/FW)+1; const pcs=window._fbArpCourant().pcs;
        const vus=new Set([...s.querySelectorAll('g.note-hit')].map(gg=>{ const c=gg.querySelector('circle'); return Math.round((+c.getAttribute('cy')-26)/54)+':'+Math.round((+c.getAttribute('cx')-46)/FW+0.5); }));
        for(let c=0;c<6;c++) for(let f=Math.max(1,a);f<=a+4;f++){ if(pcs.has((TUN[c]+f)%12) && !vus.has(c+':'+f) && !manque) manque=id+' #'+i+' '+ext+' : corde '+c+' case '+f; } } }
    return {cas, manque}; });
  ok(r.cas>30 && !r.manque,'3 grilles × triade/7e/9e × chaque accord : toutes les cases de l\'arpège dans le cadre '+(r.manque||''));
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1712,'badge ≥ v1712');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
