// v1775 — « La forme à deux noms » refaite (nylon qui coupe net, basse, sax et Solo écrits) ; les trois autres reviennent comme avant v1774.
// node outils/deuxnoms1775-test.js essai/complet.html [sabotage1|sabotage2]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['["E5",22.5,1.5,"vib"]]','["F5",22.5,1.5,"vib"]]'], sabotage2:['nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", rythmeDb:-9','phraseAuto:true, soloAuto:true, soloGuitare:"acoustic", rythmeDb:-9'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)){ console.log('sabotage introuvable'); process.exit(2); } F='essai/_sab1775.html'; fs.writeFileSync(F, h.split(a).join(b)); }
const N={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11}, midi=n=>N[n.slice(0,-1)]+12*(+n.slice(-1)+1), OPEN=[40,45,50,55,59,64];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const tous=STYLE_FAMILIES.flatMap(f=>f.grids||[]), g=tous.find(x=>x.id==="fus-carlton-triton"), avant=["fus-stern-trois-notes-lam","fus-carlton-blues","fus-side-slip-la"], nv=_groupeNouveautes().grids.map(x=>x.id);
    const R={gr:JSON.parse(JSON.stringify(g)), net:avant.map(i=>!!tous.find(x=>x.id===i).coupsNets), nv0:nv[0], nvAvant:avant.filter(i=>nv.slice(0,12).includes(i))};
    initAudio(); await audioCtx.resume(); const E={}, B=[], oE=_guitEchJouer, oB=_playGridBass; _guitEchJouer=function(i){ E[i]=(E[i]||0)+1; return oE.apply(this,arguments); }; _playGridBass=function(m){ B.push(Math.round(m)); return oB.apply(this,arguments); };
    _loadGridOntoBoard(g); _gridSoloOn=true; _gridPhraseOn=true; _gridBassOn=true; toggleGridPlay(g, document.createElement('button')); await new Promise(r=>setTimeout(r,22000)); stopGridPlay(true); R.E=E; R.B=B; return R; });
  const g=r.gr, C=g.chords, V=C.map(c=>c.voicing.split('-').map((x,i)=>x==='x'?null:OPEN[i]+ +x).filter(x=>x!==null));
  const T=[1,2].map(t=>({sax:(t===1?g.phrase:g.phrase2).map(n=>[midi(n[0]),n[1],n[2]]), sol:C.flatMap((c,i)=>((t===1?c.soloEcrit:c.soloEcrit2)||[]).map(n=>[midi(n[1]),i*4+n[0],n[2]]))}));
  const frott=[], chev=[];
  T.forEach((t,k)=>{ for(const [m,d,l] of t.sax.concat(t.sol)) if(l>=1) for(let q=0;q<8;q++){ const re=Math.min(d+l,q*4+4)-Math.max(d,q*4); if(re>=0.75) for(const v of V[q]){ const e=((m-v)%12+12)%12; if(e===1||(m===v+11)) frott.push('tour '+(k+1)+' accord '+(q+1)+' '+m+'/'+v); } }
    for(const a of t.sax) for(const z of t.sol) if(a[1]<z[1]+z[2]-1e-6 && z[1]<a[1]+a[2]-1e-6) chev.push([a,z]); });
  ok(!frott.length,'aucune note tenue à un demi-ton ou une 7M de la guitare '+frott.join(' ; '));
  ok(!chev.length && T.every(t=>t.sax.length>8 && t.sol.length>8),'sax et guitare se répondent, jamais ensemble, sur les deux tours');
  ok(C[1].voicing===C[5].voicing && C[1].name==="G13" && C[5].name==="Db7#9",'Sol 13 et Réb 7#9 : la même main');
  ok(V.every(v=>v.includes(64)||v.includes(62)),'en haut des accords : Mi, puis Ré sur le Do maj9');
  ok(g.voix==="nylon" && r.E.nylon>40 && !r.E.acier,'rythmique nylon, plus de folk acier ('+JSON.stringify(r.E)+')');
  const R={Dm9:2,G13:7,Cmaj9:0,"Db7#9":1}; ok(C.every((c,i)=>{ const a=R[c.name]+c.basseLigne2[5][1], d=((R[C[(i+1)%8].name]-a)%12+12)%12; return d===1||d===11; }),'basse : approche d\'un demi-ton vers l\'accord suivant au 2e tour');
  ok(r.B.length>15 && Math.min(...r.B)>=23 && Math.max(...r.B)<=57,'registre de la basse : '+Math.min(...r.B)+' à '+Math.max(...r.B));
  ok(r.nv0==="fus-carlton-triton" && !r.net.some(x=>x) && !r.nvAvant.length,'en tête des Nouveautés ; les trois autres comme avant');
  ok(!errs.length,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync(F); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
