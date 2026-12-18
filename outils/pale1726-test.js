// v1726 — outil Arpèges, posé : l'arpège orange en pastilles pleines (notes communes comprises), la base seule en cercles bleus pâles.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('const pale=pose() && n.b && !n.o,','const pale=false,'); fs.writeFileSync('/tmp/sab1726.html',h); F='file:///tmp/sab1726.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); localStorage.removeItem('gmmArpOutil'); enterApp(); document.getElementById('accArpeges').open=true;
    const set=(id,v)=>{ const e=document.getElementById(id); e.value=String(v); e.dispatchEvent(new Event('change')); }; set('arpNote',7); set('arpType','m7'); set('arpDepuis','6'); });
  const G=()=>p.evaluate(()=>[...document.querySelectorAll('#arpBoard g[data-midi]')].map(x=>{ const c=x.querySelector('circle'); return {sup:!!x.dataset.sup, base:!!x.dataset.base, f:c.getAttribute('fill'), op:c.getAttribute('fill-opacity'), r:+c.getAttribute('r'), t:x.querySelector('text').textContent, moit:!!x.querySelector('.arp-moitie')}; }));
  let g=await G();
  ok(g.filter(x=>x.sup).length>0 && g.filter(x=>x.sup).every(x=>x.f==='#f08a24' && x.op==='1' && x.r===17),'Mi m7♭5 : toutes ses notes en orange plein, Sol et Si♭ compris');
  ok(g.some(x=>x.sup && x.base && x.t==='R') && !g.some(x=>x.moit),'notes communes en orange plein, plus de moitié-moitié');
  const pa=g.filter(x=>x.base && !x.sup); ok(pa.length>0 && pa.every(x=>x.op==='.18' && x.r===14 && x.t==='b7'),'le Fa (b7), seul à Sol m7, en petit cercle pâle');
  await p.evaluate(()=>new Promise(r=>{ const o=window.playGuitarMidi; window.playGuitarMidi=()=>{}; document.getElementById('arpJouer').click(); setTimeout(()=>{ document.getElementById('arpJouer').click(); window.playGuitarMidi=o; r(); },60); }));
  g=await G(); ok(g.filter(x=>x.base&&!x.sup).every(x=>x.op==='.18') && g.filter(x=>x.sup).every(x=>x.op==='1' && x.f==='#f08a24'),'après ▶ Jouer, les pâles redeviennent pâles');
  await p.evaluate(()=>{ const e=document.getElementById('arpDepuis'); e.value='R'; e.dispatchEvent(new Event('change')); });
  g=await G(); ok(g.every(x=>x.f==='#4d82e8' && x.op==='1' && x.r===17),'depuis R : un seul arpège bleu, comme avant');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
