// v1755 — Étude modale : l'accompagnement refait pour entendre la couleur.
// Vérifie sur La mixolydien → La lydien dominant → La altéré : les deux accords de chaque mode (La 7 ↔ Sol/La, La 7#11 ↔ Si/La,
// La 7(♭9,♭13) ↔ La 7#9), 4 mesures par mode, la basse toujours sur La, la guitare dans l'accord de la mesure, la même phrase
// de part et d'autre de chaque changement (seule la note qui change bouge), pas de batterie, le manche qui suit, la carte 4.
// node outils/etude1755-test.js essai/complet.html [sabotage1|sabotage2|sabotage3]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['if((x===6 || (x===8 && sq.s===10)) && sq.t===4','if(false && sq.t===4'],   // la #11 ne chasse plus la quinte : La 7 en lydien dominant
             sabotage2:['phrase2:_ebPhrase(ref, next).X','phrase2:_ebPhrase(prev, ref).Y'],               // la phrase qui part n'est plus celle du mode suivant
             sabotage3:['const pm=28+((M.root-4+12)%12);','const pm=28+((M.root-4+12)%12)+(j===2?7:0);'] };   // la basse quitte la tonique
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1755.html', h.split(a).join(b)); F='essai/_sab1755.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; document.documentElement.style.fontSize="130%"; initAudio(); await audioCtx.resume();
   try{ document.getElementById("homeStudy").click(); }catch(e){} await new Promise(r=>setTimeout(r,800));
   appState.root="A"; appState.chain=[{family:"major",idx:4},{family:"melodicMinor",idx:3},{family:"melodicMinor",idx:6}]; appState.chainStep=0;
   onChainChanged({resetMorph:true}); const ts=document.getElementById("epTempo"); if(ts){ ts.value="200"; ts.dispatchEvent(new Event("input")); }
   R.bpm=backingBpm;
   R.plan=(typeof _ebPlan==="function") ? _ebPlan(appState.chain).map(M=>M.A.nom+" | "+M.B.nom) : null;
   if(typeof _ebCarte==="function") _ebCarte(); const v=document.getElementById("epVamp"); R.carte=v ? [...v.querySelectorAll(".ep-vamp")].map(x=>x.textContent) : null;
   R.carteDans4=!!(v && v.closest("#epC4"));
   // espions
   const ev=[]; const T=()=>audioCtx.currentTime;
   const g0=window.playGuitarMidi; window.playGuitarMidi=function(m,d,st,vel){ ev.push({k:_gridGuitarTone==="electric"?"phrase":"guit", m, t:T()+Math.max(0.08,st||0)}); };
   const b0=window._playGridBass; window._playGridBass=function(m,d,rel,vel){ ev.push({k:"basse", m, t:T()+rel}); };
   const n0=window.playNappeEchNote; window.playNappeEchNote=function(id,m,t,d,v){ ev.push({k:"nappe", m, t}); };
   const pd=window.playPadNote; window.playPadNote=function(m,t,d){ ev.push({k:"nappe", m, t}); };
   let tambours=0; const d0=window.startDrums; window.startDrums=function(){ tambours++; };
   const etapes=[];
   const btn=document.getElementById("epBacking")||document.getElementById("backingBtn"); btn.click();
   const t0=performance.now(); const bar=4*60/backingBpm;
   await new Promise(res=>{ const iv=setInterval(()=>{ etapes.push([audioCtx.currentTime, appState.chainStep, Math.round(appState.morphProgress||0), document.querySelector("#epVamp .ep-vamp.on .ep-vamp-m") ? document.querySelector("#epVamp .ep-vamp.on .ep-vamp-m").textContent : ""]); if(performance.now()-t0 > (12*bar+0.6)*1000){ clearInterval(iv); res(); } },100); });
   const stop=document.getElementById("epBacking")||document.getElementById("backingBtn"); stop.click();
   window.playGuitarMidi=g0; window._playGridBass=b0; window.playNappeEchNote=n0; window.playPadNote=pd; window.startDrums=d0;
   R.ev=ev; R.tambours=tambours; R.etapes=etapes; R.bar=bar;
   R.badge=/v(?:1[89]\d\d|17(?:5[5-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.bpm===200, 'tempo réglé à 200 ('+r.bpm+')');
  const att=["A7 | G/A","A7#11 | B/A","A7(b9,b13) | A7#9"];
  ok(r.plan && r.plan.join(" ; ")===att.join(" ; "), 'vamps : '+(r.plan?r.plan.join(" ; "):"aucun"));
  ok(r.carte && r.carte.length===3 && r.carte[0].includes("La 7↔Sol/La") && r.carte[1].includes("La 7#11↔Si/La") && r.carte[2].includes("La 7(♭9,♭13)↔La 7#9") && r.carteDans4, 'carte 4 : '+(r.carte?r.carte.join(" / "):"absente"));
  const ev=r.ev||[]; const basses=ev.filter(e=>e.k==="basse");
  ok(basses.length>=12 && basses.every(e=>e.m===33), 'basse : '+basses.length+' mesures, toujours La1 ('+[...new Set(basses.map(e=>e.m))].join(",")+')');
  ok(r.tambours===0, 'pas de batterie');
  if(basses.length>=12){
   const t0=basses[0].t, bar=r.bar, mes=e=>Math.floor((e.t-t0)/bar+1e-3);
   const accords=[[9,1,4,7],[9,7,11,2],[9,1,4,7,3],[9,11,3,6],[9,1,7,10,5],[9,1,7,0]];   // A7, G/A, A7#11, B/A, A7(b9,b13), A7#9
   const parMesure=i=>{ const k=Math.floor(i/4), j=i%4; return accords[k*2+(j%2)]; };
   let mauvais=[]; ev.filter(e=>e.k==="guit" || e.k==="nappe").forEach(e=>{ const i=mes(e); if(i<0||i>11) return; if(!parMesure(i).includes(e.m%12)) mauvais.push(e.k+" "+e.m+" mesure "+(i+1)); });
   ok(!mauvais.length, 'guitare et nappe dans l\'accord de chaque mesure'+(mauvais.length?' : '+mauvais.slice(0,4).join(", "):''));
   const mesG=[...new Set(ev.filter(e=>e.k==="guit").map(mes))].filter(i=>i>=0 && i<12);
   ok(mesG.length===12, 'la guitare égrène sur les 12 mesures ('+mesG.length+')');
   const ph=ev.filter(e=>e.k==="phrase"), seg=(a,b)=>ph.filter(e=>mes(e)>=a && mes(e)<=b).map(e=>e.m);
   const mixoOut=seg(2,3), lydIn=seg(4,5), lydOut=seg(6,7), altIn=seg(8,9);
   const diff=(x,y)=>x.length===y.length ? x.map((v,i)=>v!==y[i]?1:0).reduce((a,c)=>a+c,0) : 99;
   const changeOk=(x,y,pcX,pcY)=>x.length===y.length && x.every((v,i)=>v===y[i] || (pcX.includes(v%12) && pcY.includes(y[i]%12) && Math.abs(v-y[i])<=2));
   ok(mixoOut.length>=4 && changeOk(mixoOut,lydIn,[2],[3]) && diff(mixoOut,lydIn)>=1, 'même phrase mixolydien → lydien dominant, seul le Ré devient Ré# ('+mixoOut.join(" ")+' / '+lydIn.join(" ")+')');
   ok(lydOut.length>=4 && changeOk(lydOut,altIn,[11,4,6],[10,5,0]) && diff(lydOut,altIn)>=1, 'même phrase lydien dominant → altéré, seules les notes qui changent bougent ('+lydOut.join(" ")+' / '+altIn.join(" ")+')');
   ok(ph.every(e=>e.m>=60 && e.m<=79), 'phrase entre Do4 et Sol5');
  }
  const et=r.etapes||[], T0=((r.ev||[]).find(e=>e.k==="basse")||{t:0}).t, at=t=>et.filter(x=>x[0]>=T0+t*r.bar).slice(0,1)[0]||[];
  const e1=at(0.5), e2=at(4.5), e3=at(8.5), e4=at(3.7);
  ok(e1[1]===0 && e1[2]===0 && e2[1]===1 && e2[2]===0 && e3[1]===1 && e3[2]===100, 'manche : mode 1, puis 2, puis 3 ('+[e1,e2,e3].map(x=>x.slice(1,3).join("/")).join(" ; ")+')');
  ok(e4[1]===0 && e4[2]>50 && e4[2]<100, 'manche : la 4e mesure glisse vers le mode suivant ('+e4.slice(1,3).join("/")+')');
  ok(/Mixolydien/.test(e1[3]||"") && /Lydien dominant/.test(e2[3]||"") && /Superlocrien/.test(e3[3]||""), 'carte 4 : le mode qui joue est allumé ('+[e1[3],e2[3],e3[3]].join(" ; ")+')');
  ok(r.badge, 'badge ≥ v1755');
  ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(" | "):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1755.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
