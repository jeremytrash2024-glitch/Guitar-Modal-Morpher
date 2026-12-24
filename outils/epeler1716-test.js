// v1716 — outil Arpèges : une lettre par degré (Sol m9 : Si♭, pas La#), fondamentales Mi♭ La♭ Si♭.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('iv().map(s=>epeler(s)+" ("','iv().map(s=>ARP_FR[(note+s)%12]+" ("'); fs.writeFileSync('/tmp/sab1716.html',h); F='file:///tmp/sab1716.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); enterApp(); if(window._mt) _mt.choisir('arpeges'); document.getElementById('accArpeges').open=true; });
  const info=async(n,t)=>p.evaluate(([n,t])=>{ const a=document.getElementById('arpNote'), y=document.getElementById('arpType'); a.value=String(n); a.dispatchEvent(new Event('change')); y.value=t; y.dispatchEvent(new Event('change')); return document.getElementById('arpInfo').textContent; },[n,t]);
  const notes=s=>s.split(':')[1].split('·').map(x=>x.trim().split(' (')[0]).join(' ');
  let s=await info(7,'m7'); ok(notes(s)==="Sol Si♭ Ré Fa",'Sol m7 : '+s);
  s=await info(5,'7'); ok(notes(s)==="Fa La Do Mi♭",'Fa 7 : '+s);
  s=await info(10,'maj7'); ok(/^Si♭ maj7/.test(s) && notes(s)==="Si♭ Ré Fa La",'Si♭ maj7 : '+s);
  s=await info(4,'maj7'); ok(notes(s)==="Mi Sol# Si Ré#",'Mi maj7 : '+s);
  s=await info(0,'dim7'); ok(notes(s)==="Do Mi♭ Sol♭ Si♭♭",'Do dim7 : '+s);
  s=await info(6,'m7b5'); ok(notes(s)==="Fa# La Do Mi",'Fa# m7b5 : '+s);
  s=await info(8,'aug'); ok(/^La♭/.test(s) && notes(s)==="La♭ Do Mi",'La♭ aug : '+s);
  await info(7,'m'); await p.click('#arpEditer'); await p.click('#arpDegres .arp-deg[data-s="10"]'); await p.click('#arpDegres .arp-deg[data-s="2"]');
  s=await p.evaluate(()=>document.getElementById('arpInfo').textContent); ok(/^Sol m9/.test(s) && notes(s)==="Sol La Si♭ Ré Fa",'Sol m9 en édition : '+s);
  await p.click('#arpDegres .arp-deg[data-s="6"]'); s=await p.evaluate(()=>document.getElementById('arpInfo').textContent); ok(/Do# \(#11\)/.test(s),'#11 de Sol = Do# : '+s);
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
