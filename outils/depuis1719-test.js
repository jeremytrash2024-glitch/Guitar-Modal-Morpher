// v1719 — outil Arpèges : « Depuis : R 3 5 6 7 » + interrupteur « Posé sur le degré » / « Part du degré ».
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('const ivAff=()=>{ if(!pose()) return iv();','const ivAff=()=>{ return iv();'); fs.writeFileSync('/tmp/sab1719.html',h); F='file:///tmp/sab1719.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); localStorage.removeItem('gmmArpOutil'); enterApp(); if(window._mt) _mt.choisir('arpeges'); document.getElementById('accArpeges').open=true; });
  const regle=async(n,t,d)=>p.evaluate(([n,t,d])=>{ const set=(id,v)=>{ const e=document.getElementById(id); e.value=String(v); e.dispatchEvent(new Event('change')); }; set('arpNote',n); set('arpType',t); set('arpDepuis',d); return document.getElementById('arpInfo').textContent; },[n,t,d]);
  ok(await p.evaluate(()=>[...document.getElementById('arpDepuis').options].map(o=>o.value).join(' ')==="R 3 5 6 7"),'menu Depuis : R 3 5 6 7');
  let s=await regle(7,'m7','R'); ok(/^Sol m7 : Sol \(R\)/.test(s),'R : comme avant — '+s);
  ok(await p.evaluate(()=>document.getElementById('arpDepMode').disabled),'sur R, l\'interrupteur est grisé');
  s=await regle(7,'m7','6'); ok(s==="Mi m7 sur Sol : Mi (13) · Sol (R) · Si (3) · Ré (5)",'posé sur la 6 : '+s);
  ok(await p.evaluate(()=>{ const t=[...document.querySelectorAll('#arpBoard g[data-midi] text')].map(x=>x.textContent); return t.includes("13") && t.includes("3") && !t.includes("b3"); }),'manche : 13 R 3 5');
  ok(await p.evaluate(()=>{ const g=document.querySelector('#arpBoard g[data-depart="1"] circle'); return g && g.getAttribute('stroke')==="#19e0ff"; }),'la note de départ cerclée de cyan');
  s=await regle(7,'maj7','3'); ok(s==="Si maj7 sur Sol : Si (3) · Ré# (#5) · Fa# (7) · La# (#9)",'Sol maj7 posé sur la 3 (même type) : '+s);
  await p.click('#arpDepMode'); s=await p.evaluate(()=>document.getElementById('arpInfo').textContent);
  ok(/^Sol maj7 depuis la 3 : Si \(3\) · Ré \(5\) · Fa# \(7\) · Sol \(R\)/.test(s) && await p.evaluate(()=>document.getElementById('arpDepMode').textContent==="Part du degré"),'interrupteur → part du degré : '+s);
  s=await regle(7,'m6','6'); ok(/^Sol m6 depuis la 6 : Mi \(6\) · Sol \(R\) · Si♭ \(b3\) · Ré \(5\)/.test(s),'Sol m6 part de la 6 : '+s);
  // ▶ Jouer part du Mi
  const prem=await p.evaluate(()=>new Promise(r=>{ const o=window.playGuitarMidi, M=[]; window.playGuitarMidi=(m,...a)=>{ M.push(m); }; document.getElementById('arpVue').click(); document.getElementById('arpJouer').click(); setTimeout(()=>{ document.getElementById('arpJouer').click(); window.playGuitarMidi=o; r(M.slice(0,3)); },60); }));
  ok(prem.length && prem[0]%12===4,'▶ Jouer commence par le Mi (la 6) — '+prem.join(','));
  ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('gmmArpOutil')).dep==="6" && JSON.parse(localStorage.getItem('gmmArpOutil')).depMode==="part"),'gardé au rechargement');
  await p.click('#arpEditer'); ok(await p.evaluate(()=>document.getElementById('arpDepRow').style.display==="none" && /^Sol [^:]*: Sol \(R\)/.test(document.getElementById('arpInfo').textContent) && !/depuis|sur/.test(document.getElementById('arpInfo').textContent)),'en édition : réglage caché, l\'arpège depuis R');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
