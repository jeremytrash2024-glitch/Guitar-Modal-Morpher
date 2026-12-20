// v1745 — fiche 📋 : les pastilles de l'arpège disent les degrés sur l'accord de la rangée (Fa# m7♭5 sur La m7 = 13 · R · b3 · 5), couleurs de rôle de l'accord.
// node outils/fiche1745-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['N.push({s:st, f, pc, lab:lb, fill:rc.coul}); }','N.push({s:st, f, pc, lab:_ficheRole(iv, ivA).lab, fill:rc.coul}); }'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1745.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1745.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]); _fbArpDepuis=5; let faux=[], n=0, rangs=0, ligneOk=0;
   G.forEach(gr=>{ const GG=_sfGroupes(gr); let i=0; _sfPages(gr).forEach(pg=>pg.querySelectorAll(".sf-bloc").forEach(bl=>{ const g=GG[i++], a=g.accords[0], q=_sfAcc(a); if(!q) return; rangs++;
     const L=[...bl.querySelectorAll(".sf-arp .sf-ligne")].map(t=>t.textContent).find(t=>/→/.test(t))||"", attendus=L.split('→ ')[1] ? L.split('→ ')[1].split(' · ') : null;
     const labs=[...bl.querySelectorAll(".sf-arp .sf-note")].map(c=>c.dataset.lab);
     if(attendus && labs.every(x=>attendus.includes(x)) && attendus.every(x=>labs.includes(x))) ligneOk++;
     [...bl.querySelectorAll(".sf-arp .sf-note")].forEach(c=>{ n++; const iv=((+c.dataset.pc-q.root)%12+12)%12, att=_sfDegSur(iv, q.iv, a.name); if(c.dataset.lab!==att && faux.length<5) faux.push(gr.id+' '+a.name+' '+c.dataset.lab+'≠'+att); }); })); });
   const gr=G.find(g=>g.id==="fus-mineur-tiroirs-la"), bl=_sfPages(gr)[0].querySelector(".sf-bloc"), N=[...bl.querySelectorAll(".sf-arp .sf-note")];
   const tir={labs:[...new Set(N.map(c=>c.dataset.lab))].sort().join(','), or:N.filter(c=>c.dataset.lab==="R").every(c=>c.getAttribute("fill")==="#c8960c") && _sfPages(gr)[0].querySelectorAll(".sf-bloc")[1].querySelectorAll('.sf-arp .sf-note[data-lab="b13"]').length>0 && [..._sfPages(gr)[0].querySelectorAll(".sf-bloc")[1].querySelectorAll('.sf-arp .sf-note[data-lab="b13"]')].every(c=>c.getAttribute("fill")==="#1f2430"), sous:bl.querySelector(".sf-arp").textContent.includes("degrés sur La m7")};
   _fbArpDepuis=0; return {faux, n, rangs, ligneOk, tir}; });
  ok(R.faux.length===0 && R.n>10000, R.n+' pastilles d\'arpège, toutes en degrés sur l\'accord '+R.faux.join(' | '));
  ok(R.ligneOk>=R.rangs*0.97, 'les pastilles et la ligne « → … » disent les mêmes degrés ('+R.ligneOk+'/'+R.rangs+' rangées)');
  ok(R.tir.labs==='13,5,R,b3' && R.tir.or && R.tir.sous, 'Le mineur à tiroirs, Fa# m7♭5 sur La m7 : '+R.tir.labs+', R en or, b13 en encre (éolien), « degrés sur La m7 »');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1745.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
