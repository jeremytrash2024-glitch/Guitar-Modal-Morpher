// v1725 — outil Arpèges, « Posé sur le degré » : deux arpèges à la fois (base bleue, orange = l'arpège de la gamme posé sur le degré).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('const g=ARP_GAMME_TYPE[type]; if(g) return ARP_GAMMES[g];','const g=null;'); fs.writeFileSync('/tmp/sab1725.html',h); F='file:///tmp/sab1725.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); localStorage.removeItem('gmmArpOutil'); enterApp(); if(window._mt) _mt.choisir('arpeges'); document.getElementById('accArpeges').open=true; });
  const regle=(n,t,d)=>p.evaluate(([n,t,d])=>{ const set=(id,v)=>{ const e=document.getElementById(id); e.value=String(v); e.dispatchEvent(new Event('change')); }; set('arpNote',n); set('arpType',t); set('arpDepuis',d); return document.getElementById('arpInfo').textContent; },[n,t,d]);
  const info=[]; for(const [n,t,d,att] of [[2,'m7','3','🔵 Ré m7 + 🟠 Fa maj7 : Fa (b3) · La (5) · Do (b7) · Mi (9)'],[2,'m7','5','🔵 Ré m7 + 🟠 La m7 : La (5) · Do (b7) · Mi (9) · Sol (11)'],
     [2,'m7','6','🔵 Ré m7 + 🟠 Si m7♭5 : Si (13) · Ré (R) · Fa (b3) · La (5)'],[2,'m7','7','🔵 Ré m7 + 🟠 Do maj7 : Do (b7) · Mi (9) · Sol (11) · Si (13)'],
     [7,'maj7','3','🔵 Sol maj7 + 🟠 Si m7 : Si (3) · Ré (5) · Fa# (7) · La (9)'],[0,'7','5','🔵 Do 7 + 🟠 Sol m7 : Sol (5) · Si♭ (b7) · Ré (9) · Fa (11)']]){
    const s=await regle(n,t,d); ok(s===att,'gamme du type : '+s); }
  await regle(2,'m7','3');
  const g=await p.evaluate(()=>[...document.querySelectorAll('#arpBoard g[data-midi]')].map(x=>({f:x.querySelector('circle').getAttribute('fill'), sup:!!x.dataset.sup, base:!!x.dataset.base, moit:!!x.querySelector('.arp-moitie'), t:x.querySelector('text').textContent})));
  ok(g.some(x=>x.sup&&!x.base&&x.f==='#f08a24'&&x.t==='9'),'le Mi (9), seul à Fa maj7, en orange');
  ok(g.some(x=>x.base&&!x.sup&&x.f==='#4d82e8'&&x.t==='R'),'le Ré (R), seul à Ré m7, en bleu');
  ok(g.filter(x=>x.moit).every(x=>x.base&&x.sup) && g.some(x=>x.moit&&x.t==='b3'),'notes communes moitié bleu, moitié orange (Fa = b3)');
  const seq=await p.evaluate(()=>new Promise(r=>{ const o=window.playGuitarMidi, M=[]; window.playGuitarMidi=(m,d,t)=>{ M.push([m%12,t]); }; document.getElementById('arpJouer').click(); setTimeout(()=>{ document.getElementById('arpJouer').click(); window.playGuitarMidi=o; r(M); },60); }));
  const pcs=seq.map(x=>x[0]); const k=pcs.findIndex(x=>x===4); const steps=seq.slice(1).map((x,i)=>+(x[1]-seq[i][1]).toFixed(4)); const pas=Math.min(...steps);
  ok(pcs.slice(0,k>0?k:pcs.length).every(x=>[2,5,9,0].includes(x)),'▶ Jouer : d\'abord Ré m7 seul');
  ok(k>0 && pcs.slice(k).includes(4),'puis Fa maj7 (le Mi arrive)');
  ok(steps.some(s=>Math.abs(s-2*pas)<1e-6),'un silence entre les deux');
  const apres=pcs.slice(steps.findIndex(s=>Math.abs(s-2*pas)<1e-6)+1); ok(apres[0]===5 && apres.every(x=>[5,9,0,4].includes(x)),'le 2e arpège part du Fa et ne joue que Fa La Do Mi');
  ok(await p.evaluate(()=>[...document.querySelectorAll('#arpBoard g[data-midi]')].every(x=>x.querySelector('circle').getAttribute('fill')===x.dataset.fill)),'à l\'arrêt, chaque pastille retrouve sa couleur');
  await p.click('#arpDepMode'); ok(await p.evaluate(()=>!document.querySelector('#arpBoard g[data-sup]') && /^Ré m7 depuis la 3 : Fa/.test(document.getElementById('arpInfo').textContent)),'« Part du degré » : inchangé, un seul arpège');
  await p.click('#arpDepMode');
  ok(/^🔵 Do dim7 \+ 🟠 Mi♭ dim7/.test(await regle(0,'dim7','3')),'dim7 (sans gamme) : le même type posé');
  ok(/^Ré m7 : /.test(await regle(2,'m7','R')),'depuis R : un seul arpège, comme avant');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
