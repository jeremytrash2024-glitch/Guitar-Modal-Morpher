// v1756 — Étude modale : la guitare en croches toute la mesure (monte puis redescend), la nappe changée au toucher, nappe +3 dB.
// node outils/arp1756-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['const aller=[...Array(n).keys()], retour=aller.slice(1,-1).reverse()','const aller=[...Array(n).keys()], retour=[]'],   // l'arpège ne redescend plus
             sabotage2:['if(typeof _ebNappeTouche==="function") _ebNappeTouche();','if(false) _ebNappeTouche();'] };                        // la nappe attend la mesure suivante
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1756.html', h.split(a).join(b)); F='essai/_sab1756.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   try{ _ecranNappeSet("epb", null); }catch(e){}
   appState.root="A"; appState.chain=[{family:"major",idx:4},{family:"melodicMinor",idx:3},{family:"melodicMinor",idx:6}]; onChainChanged({resetMorph:true});
   const ts=document.getElementById("epTempo"); ts.value="80"; ts.dispatchEvent(new Event("input"));
   R.db=(typeof EB_DB!=="undefined") ? EB_DB.nappe : null;
   const ev=[], T=()=>audioCtx.currentTime;
   const g0=window.playGuitarMidi; window.playGuitarMidi=function(m,d,st,vel){ if(_gridGuitarTone!=="electric") ev.push({m, t:T()+(st||0)}); };
   const nv=[]; const v0=window._nappEchVoix; window._nappEchVoix=function(id,m,t,d,vel,sink){ const vx=v0.apply(this,arguments); nv.push({id, t, appel:T(), vx}); return vx; };
   document.getElementById("epBacking").click();
   const bar=4*60/backingBpm; await new Promise(r=>setTimeout(r,(2*bar+0.2+1.2)*1000));   // 2 mesures (+ l'attente des sons)
   const touche=T(); const bt=[...document.querySelectorAll("#nappeRacEtudeAcc button")].find(x=>x.textContent==="Orgue"); bt.click();
   await new Promise(r=>setTimeout(r,400));
   R.orgue=nv.filter(x=>x.id==="orgueE" && x.appel>=touche-0.01).map(x=>x.t-touche);
   R.chaudeAprès=nv.filter(x=>x.id==="chaudeE" && x.vx).map(x=>({deb:x.t, fin:x.vx.fin})).filter(x=>x.deb<touche+3*bar && x.fin>touche+0.3).length;
   R.chaudeAvant=nv.filter(x=>x.id==="chaudeE").length;
   stopBacking(); window.playGuitarMidi=g0; window._nappEchVoix=v0; R.ev=ev; R.bar=bar;
   R.badge=/v(?:1[89]\d\d|17(?:5[6-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.db===-3.5, 'nappe +3 dB ('+r.db+')');
  const ev=r.ev.sort((a,b)=>a.t-b.t), t0=ev.length?ev[0].t:0, bar=r.bar, e8=bar/8;
  const mes=[0,1].map(k=>ev.filter(e=>e.t>=t0+k*bar-0.01 && e.t<t0+(k+1)*bar-0.01));
  ok(mes.every(m=>m.length===8), 'guitare : 8 croches par mesure ('+mes.map(m=>m.length).join(", ")+')');
  ok(mes.every(m=>m.every((e,i)=>Math.abs(e.t-(m[0].t+i*e8))<0.02)), 'guitare : régulière, une croche après l\'autre');
  const m1=(mes[0]||[]).map(e=>e.m), haut=Math.max(...m1), ih=m1.indexOf(haut);
  ok(m1.length===8 && ih>0 && ih<7 && m1.slice(0,ih+1).every((v,i,a)=>i===0||v>a[i-1]) && m1[ih+1]<haut && m1[ih+2]<m1[ih+1], 'l\'arpège monte puis redescend ('+m1.join(" ")+')');
  ok(new Set(m1).size>=3, 'au moins 3 notes différentes');
  ok(r.orgue.length>=3 && Math.min(...r.orgue)<0.15, 'Orgue touché : la nappe change tout de suite ('+r.orgue.map(x=>x.toFixed(2)).join(" ")+' s)');
  ok(r.chaudeAvant>0 && r.chaudeAprès===0, 'l\'ancienne nappe (Chaude) s\'arrête ('+r.chaudeAprès+' voix encore tenues)');
  ok(r.badge, 'badge ≥ v1756'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1756.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
