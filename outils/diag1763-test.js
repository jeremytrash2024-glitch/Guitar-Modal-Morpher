// v1763 — plein écran : les diagrammes des deux accords du mode, tirés des doigtés des grilles, celui qui sonne en surbrillance.
// node outils/diag1763-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['if(f.includes(0) || f.filter(x=>x!==null).length<3) continue;','if(f.filter(x=>x!==null).length<3) continue;'],   // les cordes à vide entrent dans la réserve
             sabotage2:['if(perfActive) _ebPerfSurbrillance();   // v1763',''] };                                                        // la surbrillance ne suit plus
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1763.html', h.split(a).join(b)); F='essai/_sab1763.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   appState.root="A"; appState.chain=[{family:"major",idx:4},{family:"melodicMinor",idx:3},{family:"melodicMinor",idx:6}]; onChainChanged({resetMorph:true});
   const ts=document.getElementById("epTempo"); ts.value="200"; ts.dispatchEvent(new Event("input")); const bar=4*60/backingBpm, att=ms=>new Promise(r=>setTimeout(r,ms));
   // toutes les cases de la réserve : aucune corde à vide, main dans 4 cases, au moins 3 notes
   const res=_ebReserveDoigtes(); R.res=res.length; R.resMauvais=res.filter(d=>{ const n=d.f.filter(x=>x!==null); return d.f.includes(0) || Math.max(...n)-Math.min(...n)>3 || n.length<3; }).length;
   const pb=[...document.querySelectorAll('#epJouer button')].find(x=>/Plein/.test(x.textContent)); pb.click(); await att(300);
   document.getElementById("perfNextBtn").click(); await att(300);   // Lydien dominant
   const lire=()=>[...document.querySelectorAll("#perfDiagram .perf-acc")].map(c=>({nom:c.querySelector(".perf-acc-nom").textContent, svg:!!c.querySelector("svg"), joue:c.classList.contains("joue")}));
   R.arret=lire(); R.titreArret=document.getElementById("perfChordNow").textContent;
   const T=[40,45,50,55,59,64], d=_ebDoigte(_ebPlan(appState.chain)[1].A,null); R.notesA=d ? [...new Set(d.f.map((x,i)=>x===null?null:(T[i]+x)%12).filter(x=>x!==null))].sort((a,b)=>a-b) : null; R.fA=d && d.f;
   document.getElementById("perfBackingBtn").click(); await att((0.5*bar+0.3)*1000); R.m1=lire(); R.t1=document.getElementById("perfChordNow").textContent;
   await att(bar*1000); R.m2=lire(); R.t2=document.getElementById("perfChordNow").textContent;
   document.getElementById("perfBackingBtn").click(); exitPerf();
   R.badge=/v(?:1[89]\d\d|17(?:6[3-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.res>100 && r.resMauvais===0, 'réserve : '+r.res+' doigtés des grilles, aucune corde à vide, main dans 4 cases ('+r.resMauvais+' de travers)');
  ok(r.arret.length===2 && r.arret[0].nom==="La 7#11" && r.arret[1].nom==="Si/La" && r.arret.every(x=>x.svg), 'Lydien dominant : La 7#11 et Si/La, avec leurs diagrammes ('+r.arret.map(x=>x.nom+(x.svg?"✓":"—")).join(", ")+')');
  ok(r.notesA && r.notesA.join(",")===[1,7,3,9].sort((a,b)=>a-b).join(","), 'le doigté de La 7#11 joue La Do# Ré# Sol ('+(r.fA||[]).map(x=>x===null?"x":x).join("-")+')');
  ok(r.titreArret==="La 7#11", 'à l\'arrêt, le titre dit le 1er accord ('+r.titreArret+')');
  ok(r.m1[0].joue && !r.m1[1].joue && r.t1==="La 7#11" && r.m2[1].joue && !r.m2[0].joue && r.t2==="Si/La", 'en lecture : l\'accord qui sonne s\'allume et passe dans le titre ('+r.t1+' → '+r.t2+')');
  ok(r.badge, 'badge ≥ v1763'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1763.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
