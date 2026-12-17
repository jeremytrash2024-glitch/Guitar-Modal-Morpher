// v1706 — manche cadré du portrait : taille de l'outil Arpèges (270 px de haut), et toutes les pastilles affichées restent dans le cadre.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('const sc=ob*1000+pcs*100+v.length','const sc=-a'); fs.writeFileSync('/tmp/sab1706.html',h); F='file:///tmp/sab1706.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:851}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  const r=await p.evaluate(()=>{ const s=document.getElementById('board'); enterApp();
    const res=[]; let pire=null;
    for(const id of ["fus-quartes-sowhat","fus-quartes-glissent","fus-mineur-tiroirs-la","fus-sol-immobile-neosoul"]){ const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(x=>x.id===id); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g;
      for(const mode of [1,2]) for(let i=0;i<g.chords.length;i++){ _fbArpMode=mode; _gridAudibleIdx=i; renderFretboard();
        const [x0,,w]=s.getAttribute('viewBox').split(' ').map(Number);
        const gs=[...s.querySelectorAll('g.note-hit')].filter(gg=>!gg.getAttribute('opacity')); const pc=gg=>((+gg.getAttribute('data-midi'))%12+12)%12;
        const toutes=new Set(gs.map(pc)), vues=new Set(gs.filter(gg=>{ const x=+gg.querySelector('circle').getAttribute('cx'); return x>=x0&&x<=x0+w; }).map(pc));
        const manque=[...toutes].filter(p=>!vues.has(p)).length; if(manque && !pire) pire=id+' #'+i+' mode '+mode+' : '+manque+' notes absentes'; res.push(manque); } }
    // ⚡ une rafale ailleurs sur le manche : le cadre garde aussi les pastilles de l'arpège
    _gridRafOn=true; window._rafG.montrer([{midi:49,corde:0,fret:9,lab:"R",arr:false},{midi:52,corde:0,fret:12,lab:"b3",arr:true}]); _fbArpMode=2; _gridAudibleIdx=0; renderFretboard();
    const [x0,,w]=s.getAttribute('viewBox').split(' ').map(Number); const raf=[...s.querySelectorAll('#rfgLayer circle')].map(c=>+c.getAttribute('cx')).every(x=>x>=x0&&x<=x0+w); window._rafG.effacer(); _gridRafOn=false; _fbArpMode=0;
    const R=s.getBoundingClientRect(); return {pire, n:res.length, raf, h:R.height, w:R.width}; });
  ok(r.n>30 && !r.pire,'4 grilles, chaque accord, gamme + arpège et arpège seul : chaque note de l\'arpège au moins une fois dans le cadre '+(r.pire||''));
  ok(r.raf,'⚡ rafale ailleurs sur le manche : la rafale reste entière dans le cadre');
  ok(r.h<=340 && r.w<=393,'la taille de l\'outil Arpèges (v1711 : pleine largeur, hauteur auto) ('+Math.round(r.w)+'×'+Math.round(r.h)+')');
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1706,'badge ≥ v1706');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
