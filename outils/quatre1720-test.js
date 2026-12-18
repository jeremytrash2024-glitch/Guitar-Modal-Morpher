// v1721 (nom) — v1720 — outil Arpèges, « Posé sur le degré » : 4 notes au plus (R 3 5 7 du type), même pour un ★ de 5 notes.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
const SAB2=process.argv[3]==='sabotage2'; if(SAB2){ const h=fs.readFileSync(process.argv[2],'utf8').replace('(estPerso(type)?qual4(coeur()):tn)','tn'); fs.writeFileSync('/tmp/sab1721.html',h); F='file:///tmp/sab1721.html'; }
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('.sort((a,b)=>k(a)-k(b)).slice(0,4)','.sort((a,b)=>k(a)-k(b))'); fs.writeFileSync('/tmp/sab1720.html',h); F='file:///tmp/sab1720.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message));
  await p.addInitScript(()=>{ if(!sessionStorage.getItem('x')){ sessionStorage.setItem('x','1'); localStorage.setItem('gmmArpPerso',JSON.stringify([{k:'p1',nom:'m9',iv:[0,2,3,7,10]},{k:'p2',nom:'13',iv:[0,2,4,7,9,10]}])); localStorage.removeItem('gmmArpOutil'); } });
  await p.goto(F); await p.waitForTimeout(1300);
  const regle=async(n,t,d)=>p.evaluate(([n,t,d])=>{ enterApp(); document.getElementById('accArpeges').open=true; const set=(id,v)=>{ const e=document.getElementById(id); e.value=String(v); e.dispatchEvent(new Event('change')); }; set('arpNote',n); set('arpType',t); set('arpDepuis',d);
    if(document.getElementById('arpDepMode').textContent!=="Posé sur le degré") document.getElementById('arpDepMode').click(); return document.getElementById('arpInfo').textContent; },[n,t,d]);
  const notes=s=>s.split(':')[1].split('·').map(x=>x.trim().split(' (')[0]).join(' ');
  let s=await regle(7,'p1','6'); ok(notes(s)==="Mi Sol Si Ré",'★ m9 de Sol posé sur la 6 : 4 notes, Mi m7 — '+s); ok(/^Mi m7 sur Sol :/.test(s),'nom : « Mi m7 sur Sol » (sans ★ ni m9)');
  ok(await p.evaluate(()=>new Set([...document.querySelectorAll('#arpBoard g[data-midi] text')].map(t=>t.textContent)).size===4),'manche : 4 degrés seulement');
  s=await regle(7,'p1','3'); ok(notes(s)==="Si♭ Ré♭ Fa La♭",'★ m9 posé sur sa b3 : Si♭ m7, 4 notes — '+s);
  s=await regle(0,'p2','5'); ok(notes(s)==="Sol Si Ré Fa" && /^Sol 7 sur Do :/.test(s),'★ 13 de Do posé sur la 5 : « Sol 7 sur Do » — '+s);
  s=await regle(7,'m7','6'); ok(notes(s)==="Mi Sol Si Ré",'type de 4 notes : inchangé — '+s);
  s=await regle(7,'p1','R'); ok(notes(s)==="Sol La Si♭ Ré Fa" && /^Sol m9 :/.test(s),'depuis R : « Sol m9 », entier (5 notes) — '+s);
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
