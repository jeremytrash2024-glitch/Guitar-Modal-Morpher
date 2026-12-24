// v1722 — outil Arpèges : bouton du sens de ▶ Jouer (↗ / ↘ / ↗↘ / 1·3·2·4).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('seq.push(monte[i],monte[i+2],monte[i+1],monte[i+3])','seq.push(monte[i],monte[i+1],monte[i+2],monte[i+3])'); fs.writeFileSync('/tmp/sab1722.html',h); F='file:///tmp/sab1722.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); localStorage.removeItem('gmmArpOutil'); enterApp(); if(window._mt) _mt.choisir('arpeges'); document.getElementById('accArpeges').open=true; });
  ok(await p.evaluate(()=>!!document.getElementById('arpSens')),'bouton du sens présent');
  if(!(await p.evaluate(()=>!!document.getElementById('arpSens')))) throw new Error('pas de bouton');
  const regle=async(n,t,d)=>p.evaluate(([n,t,d])=>{ const set=(id,v)=>{ const e=document.getElementById(id); e.value=String(v); e.dispatchEvent(new Event('change')); }; set('arpNote',n); set('arpType',t); set('arpDepuis',d); },[n,t,d]);
  const joue=()=>p.evaluate(()=>new Promise(r=>{ const o=window.playGuitarMidi, M=[]; window.playGuitarMidi=(m)=>{ M.push(m); }; document.getElementById('arpJouer').click(); setTimeout(()=>{ document.getElementById('arpJouer').click(); window.playGuitarMidi=o; r(M); },60); }));
  const txt=()=>p.evaluate(()=>document.getElementById('arpSens').textContent);
  await p.evaluate(()=>{ if(document.getElementById('arpVue').textContent==="Tout le manche") document.getElementById('arpVue').click(); });   // une position
  await regle(2,'m7','R');   // Ré m7
  ok(await txt()==="↗↘",'par défaut ↗↘ (comme avant)');
  let A=await joue(); const n=(A.length+1)/2; ok(A.length>4 && A.slice(0,n).every((m,i,a)=>!i||m>a[i-1]) && A.slice(n-1).every((m,i,a)=>!i||m<a[i-1]),'↗↘ : monte puis redescend — '+A.join(','));
  const asc=A.slice(0,n);
  await p.click('#arpSens'); ok(await txt()==="↗",'1 toucher → ↗');
  let M=await joue(); ok(M.join()===asc.join(),'↗ : la montée seule — '+M.join(','));
  await p.click('#arpSens'); ok(await txt()==="↘",'2e toucher → ↘');
  let D=await joue(); ok(D.join()===asc.slice().reverse().join(),'↘ (R) : du plus haut jusqu\'en bas — '+D.join(','));
  await regle(2,'m7','7');   // Ré m7 qui part de la 7 (Do)
  await p.evaluate(()=>{ if(document.getElementById('arpDepMode').textContent!=="Part du degré") document.getElementById('arpDepMode').click(); });
  D=await joue(); ok(D.length>1 && D[0]%12===0 && D.every((m,i,a)=>!i||m<a[i-1]),'↘ depuis la 7 : part du Do le plus aigu — '+D.join(','));
  await p.click('#arpSens'); ok(await txt()==="1·3·2·4",'4e état : 1·3·2·4');
  await regle(2,'m7','R'); const S=await joue(); const e=[]; for(let i=0;i+3<asc.length;i++) e.push(asc[i],asc[i+2],asc[i+1],asc[i+3]);
  ok(S.length && S.join()===e.join(),'1·3·2·4 : 1 3 2 4, 2 4 3 5… — '+S.join(','));
  ok(S[0]%12===2 || asc[0]===S[0],'commence sur la 1re note de la montée');
  await p.click('#arpSens'); ok(await txt()==="↗↘",'puis on revient à ↗↘');
  await p.click('#arpSens'); ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('gmmArpOutil')).sens==="m"),'sens gardé au rechargement');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
