// v1709 — cadrage du portrait : jamais de manche vide ; dans tous les modes, toutes les notes différentes dessinées restent visibles (si elles tiennent en 7 cases).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('const vus=forts.length ? forts : tous;','const vus=[];'); fs.writeFileSync('/tmp/sab1709.html',h); F='file:///tmp/sab1709.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:851}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  const r=await p.evaluate(()=>{ const s=document.getElementById('board'); enterApp(); let cas=0, vide=null, manque=null, zooms=0;
    const vueBtn=document.querySelector('#npsVueP .nv-btn');
    for(const id of ["fus-quartes-sowhat","fus-quartes-glissent","fus-mineur-tiroirs-la","fus-quartes-basse"]){ const g=STYLE_FAMILIES.flatMap(f=>f.grids).find(x=>x.id===id); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g; _fbArp=null;
      for(const vue of [0,1]){ if(vue && vueBtn) vueBtn.click();
        for(const mode of [0,1,2]) for(let i=0;i<g.chords.length;i++){ _fbArpMode=mode; _gridAudibleIdx=i; _fbArp=null; renderFretboard(); cas++;
          const vb=s.getAttribute('viewBox').split(' ').map(Number), x0=vb[0], w=vb[2], zoom=s.classList.contains('board-zoom'); if(zoom) zooms++;
          const gs=[...s.querySelectorAll('g.note-hit')], forts=gs.filter(gg=>parseFloat(gg.getAttribute('opacity')||'1')>=0.9), L=forts.length?forts:gs;
          const cx=gg=>+gg.querySelector('circle').getAttribute('cx'), pc=gg=>((+gg.getAttribute('data-midi'))%12+12)%12;
          const dedans=L.filter(gg=>cx(gg)>=x0 && cx(gg)<=x0+w);
          if(zoom && L.length && !dedans.length && !vide) vide=id+' #'+i+' mode '+mode+' vue '+vue;
          const span=L.length ? (Math.max(...L.map(cx))-Math.min(...L.map(cx)))/(window._FW||50) : 0;
          if(zoom && span<=4 && dedans.length<L.length && !manque) manque=id+' #'+i+' mode '+mode+' vue '+vue+' : '+(L.length-dedans.length)+' pastilles coupées'; }
        if(vue && vueBtn) vueBtn.click(); } }
    return {cas, vide, manque, zooms}; });
  ok(r.zooms===r.cas,'le manche est cadré à chaque fois ('+r.zooms+'/'+r.cas+')');
  ok(r.cas>100 && !r.vide,'4 grilles × 3 modes × vue gamme/position × chaque accord : jamais de manche vide '+(r.vide||''));
  ok(!r.manque,'quand les pastilles tiennent en 7 cases, aucune n\'est coupée '+(r.manque||''));
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1709,'badge ≥ v1709');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
