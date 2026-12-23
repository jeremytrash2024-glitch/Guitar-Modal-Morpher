// v1770 — Étude en paysage : chaque menu de « Pour aller plus loin » montre son contenu (avant : fond noir de ep-pays par-dessus) ;
// « ← Parcours » ramène les deux colonnes. node outils/loin1770-test.js essai/complet.html [sabotage1]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['body.ep-sv details.acc.tab-active:not(#accBoard){display:block !important;}',''] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1770.html', h.split(a).join(b)); F='essai/_sab1770.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:919,height:411},isMobile:true,hasTouch:true}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
  const r=await p.evaluate(async()=>{ const att=ms=>new Promise(r=>setTimeout(r,ms)); document.documentElement.style.fontSize="130%"; document.getElementById("homeStudy").click(); await att(800);
   applyHomeChoice("study"); await att(500);
   document.querySelector('#epRail button[data-n="2"]').click(); await att(300);
   const R={pays0:document.body.classList.contains("ep-pays"), menus:[]};
   const n=document.querySelectorAll("#epLoin button").length;
   for(let i=0;i<n;i++){
     const bt=document.querySelectorAll("#epLoin button")[i], nom=bt.textContent.trim().slice(0,30); bt.click(); await att(500);
     const ouverts=[...document.querySelectorAll(".acc.tab-active")].filter(a=>a.id!=="accBoard");
     let vu=false; for(const a of ouverts){ const q=a.getBoundingClientRect(); if(q.width<20||q.height<20) continue; window.scrollTo(0, scrollY+q.top-20); await att(150); const q2=a.getBoundingClientRect();
       const x=Math.min(innerWidth-5,q2.left+q2.width/2), y=Math.min(innerHeight-5,Math.max(5,q2.top+20)); const e=document.elementFromPoint(x,y); if(e && a.contains(e)) vu=true; }
     R.menus.push({nom, n:ouverts.length, vu, pays:document.body.classList.contains("ep-pays")});
     document.getElementById("etudeRetour").click(); await att(500);
   }
   R.pays1=document.body.classList.contains("ep-pays"); R.badge=/v(?:1[89]\d\d|17(?:7\d|[89]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.pays0, 'paysage : deux colonnes au départ');
  ok(r.menus.length>=4, r.menus.length+' menus dans « Pour aller plus loin »');
  for(const m of r.menus) ok(m.n>0 && m.vu && !m.pays, '« '+m.nom+' » : son contenu se voit');
  ok(r.pays1, '« ← Parcours » ramène les deux colonnes');
  ok(r.badge, 'badge ≥ v1770'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1770.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
