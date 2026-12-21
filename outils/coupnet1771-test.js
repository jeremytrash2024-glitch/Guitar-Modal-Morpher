// v1771 — « So What en quartes » : la guitare coupe net, un seul coup par mesure sonne ; les autres grilles ne changent pas.
// node outils/coupnet1771-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['const d=_coupNet ? Math.max(0.04, dur) : ','const d='], sabotage2:['tient=(beat===_cn.tient)','tient=false'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)){ console.log('sabotage introuvable'); process.exit(2); } F='essai/_sab1771.html'; fs.writeFileSync(F, h.split(a).join(b)); }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  // une mesure programmée à la main : chaque corde de la rythmique, son départ et sa fin (extinction de 0,06 s comprise)
  const r=await p.evaluate(async()=>{ initAudio(); await audioCtx.resume(); const out={}; const tous=STYLE_FAMILIES.flatMap(f=>f.grids||[]);
    for(const id of ["fus-quartes-sowhat","fus-sixte-doigt","fus-quartes-basse"]){ const gr=tous.find(x=>x.id===id); _loadGridOntoBoard(gr);
      _gridGuitarOn=true; _gridBassOn=_gridDrumsOn=_gridSoloOn=_gridPhraseOn=false; toggleGridPlay(gr, document.createElement('button')); _gridBassOn=_gridDrumsOn=_gridSoloOn=_gridPhraseOn=false; await new Promise(r=>setTimeout(r,2500));
      const L=[], o=_guitEchJouer; _guitEchJouer=function(i,m,t,d){ L.push([t,t+Math.max(0.04,d)+0.06]); return o.apply(this,arguments); };
      await new Promise(r=>setTimeout(r,9000)); _guitEchJouer=o; const bs=60/backingBpm; stopGridPlay(true); await new Promise(r=>setTimeout(r,600));
      L.sort((a,b)=>a[0]-b[0]); const C=[]; L.forEach(([a,z])=>{ const q=C[C.length-1]; if(q && a-q.a<0.11 && a-q.der<0.05){ q.z=Math.max(q.z,z); q.fmin=Math.min(q.fmin,z); q.der=a; } else C.push({a,z,fmin:z,der:a}); });
      out[id]={bs, C:C.slice(1,-1).map((x,i,T)=>({dur:x.z-x.a, etal:x.der-x.a, fin:x.z-x.fmin, trou:T[i+1]?T[i+1].a-x.z:1}))}; }
    return out; });
  const S=r["fus-quartes-sowhat"], secs=S.C.filter(c=>c.dur<=0.15), longs=S.C.filter(c=>c.dur>0.15);
  console.log('     durées (ms) : '+S.C.slice(0,14).map(c=>Math.round(c.dur*1000)).join(' '));
  ok(S.C.length>=12 && secs.length>=longs.length*4, 'coups secs ≤ 0,15 s : '+secs.length+' sur '+S.C.length);
  ok(longs.length>=2 && longs.every(c=>Math.abs(c.dur-0.64*S.bs)<0.03), 'un coup par mesure sonne (~0,4 s) : '+longs.length);
  ok(S.C.every(c=>c.trou>0.005), 'un silence entre chaque coup et le suivant (le plus court : '+Math.round(1000*Math.min(...S.C.map(c=>c.trou)))+' ms)');
  ok(S.C.every(c=>c.etal<0.04 && c.fin<0.005), 'les cordes partent ensemble et s\'arrêtent au même instant');
  ok(r["fus-sixte-doigt"].C.every(c=>c.dur>=0.23), 'Le doigt qui descend : inchangé');
  ok(r["fus-quartes-basse"].C.every(c=>c.dur>=0.45), 'Fusion droite : inchangée');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync(F); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
