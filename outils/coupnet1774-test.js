// v1774 — la guitare qui coupe net sur 6 grilles de plus, en tête des Nouveautés ; les autres ne changent pas.
// node outils/coupnet1774-test.js essai/complet.html [sabotage1|sabotage2]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['(_cn.part||0.24)','0.24'], sabotage2:['tient=(beat===_cn.tient)','tient=false'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)){ console.log('sabotage introuvable'); process.exit(2); } F='essai/_sab1774.html'; fs.writeFileSync(F, h.split(a).join(b)); }
// coups courts (max, s), coup long (temps), coups par mesure
const NET={"fus-stern-trois-notes-lam":[.165,.8,4],"fus-carlton-blues":[.145,.85,3],"fus-carlton-triton":[.145,.85,3],"fus-side-slip-la":[.165,.8,4],"jz-blues-fa":[.145,.8,4],"jz-wes-solmineur":[.145,.8,4]};
const AVANT=["fus-carlton-seule-dominante","fus-carlton-sans-fondamentale","jz-autumn"];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async ids=>{ initAudio(); await audioCtx.resume(); const out={}; const tous=STYLE_FAMILIES.flatMap(f=>f.grids||[]);
    for(const id of ids){ const gr=tous.find(x=>x.id===id); _loadGridOntoBoard(gr); const seule=()=>{ _gridGuitarOn=true; _gridBassOn=_gridDrumsOn=_gridSoloOn=_gridPhraseOn=false; };
      seule(); toggleGridPlay(gr, document.createElement('button')); seule(); await new Promise(r=>setTimeout(r,2500));
      const L=[], o=_guitEchJouer; _guitEchJouer=function(i,m,t,d){ L.push([t,t+Math.max(0.04,d)+0.06]); return o.apply(this,arguments); };
      await new Promise(r=>setTimeout(r,9000)); _guitEchJouer=o; const bs=60/backingBpm; stopGridPlay(true); await new Promise(r=>setTimeout(r,600));
      L.sort((a,b)=>a[0]-b[0]); const C=[]; L.forEach(([a,z])=>{ const q=C[C.length-1]; if(q && a-q.der<0.05){ q.z=Math.max(q.z,z); q.der=a; } else C.push({a,z,der:a}); });
      out[id]={bs, C:C.slice(1,-1).map((x,i,T)=>({dur:x.z-x.a, trou:T[i+1]?T[i+1].a-x.z:1}))}; }
    return out; }, Object.keys(NET).concat(AVANT));
  for(const [id,[sec,temps,n]] of Object.entries(NET)){ const S=r[id], lo=S.C.filter(c=>c.dur>sec), part=lo.length/S.C.length;
    ok(S.C.length>=6 && lo.length>=1 && part>=1/n-0.17 && part<0.6 && S.C.every(c=>c.dur>0.125) && lo.every(c=>Math.abs(c.dur-temps*S.bs)<0.03) && S.C.every(c=>c.trou>0.005), id+' : '+S.C.slice(0,6).map(c=>Math.round(c.dur*1000)).join(' ')+' ms, silence min '+Math.round(1000*Math.min(...S.C.map(c=>c.trou)))+' ms'); }
  for(const id of AVANT) ok(r[id].C.length>=5 && r[id].C.every(c=>c.dur>0.26), id+' : inchangée');
  const nv=await p.evaluate(()=>_groupeNouveautes().grids.slice(0,6).map(g=>g.id)); ok(JSON.stringify(nv)===JSON.stringify(Object.keys(NET)),'les six en tête des Nouveautés');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync(F); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
