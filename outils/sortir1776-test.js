// v1776 — « Sortir d'un demi-ton » refaite. node outils/sortir1776-test.js essai/complet.html [sabotage1|sabotage2]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['["G#5",9,0.5]','["G5",9,0.5]'], sabotage2:['soloGuitare:"electric", soloSon:"claire", rythmeDb:-7','soloGuitare:"acoustic", rythmeDb:-7'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)){ console.log('sabotage introuvable'); process.exit(2); } F='essai/_sab1776.html'; fs.writeFileSync(F, h.split(a).join(b)); }
const N={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11}, midi=n=>N[n.slice(0,-1)]+12*(+n.slice(-1)+1), OPEN=[40,45,50,55,59,64];
const GAM={"A:4":[9,11,1,2,4,6,7],"A#:4":[10,0,2,3,5,7,8],"D:1":[2,4,5,7,9,11,0],"D#:1":[3,5,6,8,10,0,1]};
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const g=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(x=>x.id==="fus-side-slip-la"); const R={gr:JSON.parse(JSON.stringify(g)), nv0:_groupeNouveautes().grids[0].id};
    initAudio(); await audioCtx.resume(); const E={}, B=[], oE=_guitEchJouer, oB=_playGridBass; _guitEchJouer=function(i){ E[i]=(E[i]||0)+1; return oE.apply(this,arguments); }; _playGridBass=function(m){ B.push(Math.round(m)); return oB.apply(this,arguments); };
    _loadGridOntoBoard(g); _gridSoloOn=_gridPhraseOn=_gridBassOn=true; toggleGridPlay(g, document.createElement('button')); await new Promise(r=>setTimeout(r,55000)); stopGridPlay(true); R.E=E; R.B=B; return R; });
  const g=r.gr, C=g.chords, par=[0,1].map(t=>C.map((c,i)=>{ const x=((t?g.phrase2:g.phrase)||[]).filter(n=>n[1]>=8*i&&n[1]<8*i+8).map(n=>[midi(n[0]),n[1]-8*i,n[2]]), y=((t?c.soloEcrit2:c.soloEcrit)||[]).map(n=>[midi(n[1]),n[0],n[2]]); return {qui:x.length?'sax':'gui', deux:!!(x.length&&y.length), n:x.length?x:y}; }));
  ok(par.every(t=>t.every(e=>e.n.length>4&&!e.deux)),'huit phrases par tour, sax ou guitare, jamais les deux');
  ok(par[0].every((e,i)=>e.qui!==par[1][i].qui),'au 2e tour, ils échangent leurs places');
  ok(par.every(t=>[1,4].every(i=>t[i].qui===t[i-1].qui && t[i].n.every((n,k)=>n[0]===t[i-1].n[k][0]+1 && n[1]===t[i-1].n[k][1]))),'dehors : la même phrase, une case plus haut, par le même instrument');
  ok(par.every(t=>t.every((e,i)=>e.n.every(n=>GAM[typeof C[i].scale==="string"?C[i].scale:C[i].scale.root+":"+C[i].scale.idx].includes(n[0]%12)))),'chaque note dans la gamme affichée');
  const fr=[]; par.forEach((t,k)=>t.forEach((e,i)=>{ if(C[i].slip) return; const V=C[i].voicing.split('-').map((x,s)=>x==='x'?null:OPEN[s]+ +x).filter(x=>x!==null); e.n.forEach(n=>{ if(n[2]>=1) V.forEach(v=>{ if((n[0]-v+120)%12===1||n[0]===v+11) fr.push([k+1,i+1,n[0],v].join('/')); }); }); }));
  ok(!fr.length,'dedans : aucune note tenue à un demi-ton ou une 7M de la guitare '+fr.join(' '));
  ok(par.every(t=>t.every((e,i)=>e.n.every(n=>n[1]+n[2]<=8))),'aucune phrase ne déborde sur la suivante');
  ok(r.E.nylon>100 && r.E.claire>0 && !r.E.acier,'nylon, électrique claire, pas de folk acier ('+JSON.stringify(r.E)+')');
  ok(r.B.length>50 && Math.min(...r.B)>=23 && Math.max(...r.B)<=57,'registre de la basse : '+Math.min(...r.B)+' à '+Math.max(...r.B));
  const R={A7:9,Dm9:2}; ok(C.every((c,i)=>{ const L=c.basseLigne2,a=R[c.name]+L[L.length-1][1], d=((R[C[(i+1)%8].name]-a)%12+12)%12; return d===1||d===11; }),'basse : approche d\'un demi-ton au 2e tour');
  ok(r.nv0==="fus-side-slip-la",'en tête des Nouveautés'); ok(!errs.length,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync(F); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
