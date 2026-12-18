// v1727 — outil Arpèges, posé sur un degré : un seul arpège de 4 notes (celui de la gamme), en bleu ; plus de base affichée.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('return supIv().slice().sort((a,b)=>a-b); };','return [...new Set(iv().concat(supIv()))].sort((a,b)=>a-b); };'); fs.writeFileSync('/tmp/sab1727.html',h); F='file:///tmp/sab1727.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); localStorage.removeItem('gmmArpOutil'); enterApp(); document.getElementById('accArpeges').open=true; });
  const regle=(n,t,d)=>p.evaluate(([n,t,d])=>{ const set=(id,v)=>{ const e=document.getElementById(id); e.value=String(v); e.dispatchEvent(new Event('change')); }; set('arpNote',n); set('arpType',t); set('arpDepuis',d);
    const g=[...document.querySelectorAll('#arpBoard g[data-midi]')]; return {info:document.getElementById('arpInfo').textContent, pcs:[...new Set(g.map(x=>+x.dataset.midi%12))].sort((a,b)=>a-b), bleus:g.every(x=>x.querySelector('circle').getAttribute('fill')==='#4d82e8' && x.querySelector('circle').getAttribute('r')==='17')}; },[n,t,d]);
  let r=await regle(2,'m7','3'); ok(r.info==='Fa maj7 sur Ré m7 : Fa (b3) · La (5) · Do (b7) · Mi (9)','nom : '+r.info);
  ok(r.pcs.join()==='0,4,5,9','manche : seulement Fa La Do Mi — '+r.pcs.join(',')); ok(r.bleus,'tout en bleu, taille normale');
  r=await regle(7,'m7','6'); ok(r.info==='Mi m7♭5 sur Sol m7 : Mi (13) · Sol (R) · Si♭ (b3) · Ré (5)' && r.pcs.join()==='2,4,7,10','Sol m7 sur la 6 : Mi m7♭5, 4 notes — '+r.info);
  await regle(2,'m7','3');
  const M=await p.evaluate(()=>new Promise(res=>{ const o=window.playGuitarMidi, M=[]; window.playGuitarMidi=m=>M.push(m%12); document.getElementById('arpJouer').click(); setTimeout(()=>{ document.getElementById('arpJouer').click(); window.playGuitarMidi=o; res(M); },60); }));
  ok(M.length && M[0]===5 && M.every(x=>[5,9,0,4].includes(x)),'▶ Jouer : Fa maj7 seul, depuis le Fa — '+M.join(','));
  r=await regle(2,'m7','R'); ok(r.info.startsWith('Ré m7 : ') && r.pcs.join()==='0,2,5,9','depuis R : Ré m7, comme avant');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
