// v1741 — « 📋 » seul, du même gabarit que 🛑 et 🖨️ ; « ▶ Jouer la grille » garde sa place (texte agrandi : police 130 %).
// node outils/bouton1741-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['sfBtn.innerHTML="📋";','sfBtn.innerHTML="📋 Fiche";'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1741.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1741.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(()=>{ document.documentElement.style.fontSize="130%"; enterApp(); const gr=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="fus-sixte-doigt"); _loadGridOntoBoard(gr); renderGridChords(gr);
   const R=id=>{ const e=document.getElementById(id); const x=e.getBoundingClientRect(); return {w:x.width, h:x.height, fs:parseFloat(getComputedStyle(e).fontSize), t:e.textContent.trim()}; };
   return {play:R("gridPlayBtn"), stop:R("gridStopBtn"), print:R("gridFicheBtn"), fiche:R("gridFicheArpBtn")}; });
  ok(r.fiche.t==="📋" && Math.abs(r.fiche.fs-r.print.fs)<0.5 && Math.abs(r.fiche.w-r.print.w)<8, '📋 a le gabarit de 🖨️ ('+Math.round(r.fiche.w)+' / '+Math.round(r.print.w)+' px)');
  ok(r.play.w>=130 && r.play.h<=80, '« Jouer la grille » retrouve sa place ('+Math.round(r.play.w)+'×'+Math.round(r.play.h)+' px ; 163×73 avant le 📋)');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1741.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
