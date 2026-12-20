// v1749 — Magic : refermer le panneau des drops sans rien toucher, la carte prend quand même la position montrée (Playwright).
// node outils/toujours1749-test.js essai/complet.html [sabotage]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]||'';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const errs=[];
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{
 for(const [nom,vp,pays] of [["paysage",{width:851,height:393},true],["portrait",{width:393,height:851},false]]){
  const p=await b.newPage({viewport:vp}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1200);
  const r=await p.evaluate(async([pays,SAB])=>{ const w=ms=>new Promise(r=>setTimeout(r,ms));
   let joue=null; window.playMidiNotes=function(m){ joue=[...m].sort((a,b)=>a-b).join(","); };
   applyHomeChoice("magic"); await w(400); if(pays){ _paysageVue="accords"; _paysageAppliquer(); await w(300); }
   const cs=[...document.querySelectorAll("#chordGrid .chord-card")].filter(c=>c.querySelector(".magic-drop-chev"));
   const c=cs[0], pn=c.querySelector(".magic-drop-panel"), tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();
   c.click(); const midi0=joue;
   c.querySelector(".magic-drop-chev").click(); await w(150);
   const montre=[...voicingToMidi(pn._cur.voicing,tun)].sort((a,b)=>a-b).join(",");
   if(SAB){ const g=c._mgGarder; c._mgGarder=()=>{}; }
   if(pays) cs[3].querySelector(".magic-drop-chev").click(); else c.querySelector(".magic-drop-chev").click();
   await w(200); c.click();
   const dep=c.querySelector(".mg-depart");
   return {differe:montre!==midi0, garde:joue===montre, dep:!!dep && getComputedStyle(dep).display!=="none"}; },[pays,SAB]);
  ok(r.differe, nom+' : la position du panneau diffère du doigté de départ (cas du La 7)');
  ok(r.garde, nom+' : refermé sans rien toucher, la carte joue la position que montrait le panneau');
  ok(r.dep, nom+' : ↺ visible pour revenir');
  await p.close();
 }
 const p=await b.newPage(); await p.goto(F); await p.waitForTimeout(800);
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1749,'badge ≥ v1749');
 ok(!errs.length,'pas d\'erreur JS '+errs.join(' | '));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
