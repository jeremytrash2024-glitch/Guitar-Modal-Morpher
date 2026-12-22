// v1779 — « Trois notes suffisent » (Stern) refaite. node outils/stern1779-test.js essai/complet.html [sabotage1|sabotage2]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['["B4",20,2,"vib"]','["C5",20,2,"vib"]'], sabotage2:['soloGuitare:"electric", soloSon:"claire", rythmeDb:-7, basseDbSynth:12.6, basseSortieDb:4, soloDb:0','soloGuitare:"acoustic", rythmeDb:-7, basseDbSynth:12.6, basseSortieDb:4, soloDb:0'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)){ console.log('sabotage introuvable'); process.exit(2); } F='essai/_sab1779.html'; fs.writeFileSync(F, h.split(a).join(b)); }
const N={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11}, midi=n=>N[n.slice(0,-1)]+12*(+n.slice(-1)+1), OPEN=[40,45,50,55,59,64];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const T=STYLE_FAMILIES.flatMap(f=>f.grids||[]), g=T.find(x=>x.id==="fus-stern-trois-notes-lam"); const R={gr:JSON.parse(JSON.stringify(g)), G:DRUM_GROOVES[g.groove], nv0:_groupeNouveautes().grids[0].id, bas:["jz-blues-fa","jz-wes-solmineur"].map(i=>T.find(x=>x.id===i).basseSortieDb)};
    initAudio(); await audioCtx.resume(); const E={}, B=[], L=[], oE=_guitEchJouer, oB=_playGridBass; _guitEchJouer=function(i,m,t,d){ E[i]=(E[i]||0)+1; if(i==="nylon") L.push([t,t+Math.max(.04,d)+.06]); return oE.apply(this,arguments); }; _playGridBass=function(m){ B.push(Math.round(m)); return oB.apply(this,arguments); };
    _loadGridOntoBoard(g); _gridSoloOn=_gridPhraseOn=_gridBassOn=true; toggleGridPlay(g, document.createElement('button')); await new Promise(r=>setTimeout(r,38000)); R.g=window._bassSortie&&window._bassSortie.gain.value; stopGridPlay(true); R.E=E; R.B=B;
    L.sort((a,b)=>a[0]-b[0]); const C=[]; L.forEach(([a,z])=>{ const q=C[C.length-1]; if(q&&a-q.a<.05) q.z=Math.max(q.z,z); else C.push({a,z}); }); R.C=C.slice(0,-1).map((c,i)=>({d:c.z-c.a,t:C[i+1].a-c.z})); return R; });
  const g=r.gr,C=g.chords; let t0=0; const deb=C.map(c=>{ const x=t0; t0+=c.beats; return x; });
  ok(t0===32 && g.groove==="funkFusion" && C.slice(0,4).every((c,i)=>c.voicing===C[i+4].voicing && c.voicing.split('-').filter(x=>x!=='x').length===3),'huit mesures, les mêmes formes de trois notes');
  const s=r.C.filter(c=>c.d<.15), l=r.C.filter(c=>c.d>=.15); ok(s.length>l.length*3 && l.length>=5 && r.C.every(c=>c.t>.008),'coups nets : '+s.length+' secs, '+l.length+' qui sonnent, silence min '+Math.round(1000*Math.min(...r.C.map(c=>c.t)))+' ms');
  const fr=[], ch=[]; [0,1].forEach(k=>{ const sax=((k?g.phrase2:g.phrase)||[]).map(n=>[midi(n[0]),n[1],n[2]]), sol=C.flatMap((c,i)=>((k?c.soloEcrit2:c.soloEcrit)||[]).map(n=>[midi(n[1]),deb[i]+n[0],n[2]]));
    if(sax.length<15||sol.length<15) ch.push('vide'); for(const a of sax) for(const z of sol) if(a[1]<z[1]+z[2]-1e-6&&z[1]<a[1]+a[2]-1e-6) ch.push(a[1]);
    for(const n of sax.concat(sol)) if(n[2]>=1) C.forEach((c,i)=>{ if(Math.min(n[1]+n[2],deb[i]+c.beats)-Math.max(n[1],deb[i])<.75) return; c.voicing.split('-').forEach((x,q)=>{ if(x==='x') return; const v=OPEN[q]+ +x; if((n[0]-v+120)%12===1||n[0]===v+11) fr.push([k+1,n[1],n[0],v].join('/')); }); }); });
  ok(!ch.length,'sax et guitare se répondent, jamais ensemble '+ch); ok(!fr.length,'aucune note tenue à un demi-ton ou une 7M de la guitare '+fr);
  ok(r.E.nylon>100 && r.E.claire>10 && !r.E.acier,'nylon et électrique claire ('+JSON.stringify(r.E)+')');
  const R={Am7:9,D7:2,Gmaj7:7,Cmaj7:0}; ok(C.every((c,i)=>{ const L=c.basseLigne2,a=R[c.name]+L[L.length-1][1],d=((R[C[(i+1)%8].name]-a)%12+12)%12; return d===1||d===11; }),'basse : approche d\'un demi-ton au 2e tour');
  ok(r.B.length>30&&Math.min(...r.B)>=23&&Math.max(...r.B)<=57,'registre de la basse : '+Math.min(...r.B)+' à '+Math.max(...r.B)); ok(r.g>1,'basse montée');
  ok(r.nv0==="fus-stern-trois-notes-lam",'en tête des Nouveautés'); ok(!errs.length,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync(F); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
