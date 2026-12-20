// v1737 — fiche 📋 : l'écran montre les pages du PDF (accord · arpège · gamme côte à côte, même en portrait) ; toucher une page l'agrandit, toucher encore la remet.
// node outils/fiche1737-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['ap.addEventListener("click",()=>{ ap.classList.toggle("zoom"); });',''],            // plus d'agrandissement
             sabotage2:['_sfPages(gr).forEach(svg=>{ const ap=','_sfPages(gr).slice(0,1).forEach(svg=>{ const ap='] };   // une seule page
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1737.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1737.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  for(const id of ["fus-quartes-sowhat","jz-tierce-dessous"]){
   const r=await p.evaluate(async(id)=>{ enterApp(); const gr=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id===id); _loadGridOntoBoard(gr); renderGridChords(gr);
    document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,150));
    const ov=document.getElementById("grilleFiche"), ap=[...ov.querySelectorAll(".sf-apercu")], txt=el=>[...el.querySelectorAll("text")].map(t=>t.textContent).join("|");
    const pdf=_sfPages(gr), ecran=ap.map(a=>txt(a.querySelector("svg"))), attendu=pdf.map(txt);
    const w0=ap[0].querySelector("svg").getBoundingClientRect().width; ap[0].click(); await new Promise(r=>setTimeout(r,80));
    const w1=ap[0].querySelector("svg").getBoundingClientRect().width; ap[0].click(); await new Promise(r=>setTimeout(r,80));
    const w2=ap[0].querySelector("svg").getBoundingClientRect().width;
    const bl=ov.querySelector(".sf-bloc"), cel=[...bl.querySelectorAll(".sf-cel")].map(c=>c.getBoundingClientRect());
    return {n:ap.length, nPdf:pdf.length, meme:JSON.stringify(ecran)===JSON.stringify(attendu), vieux:!!ov.querySelector(".sf-cols, .sf-entete"), w0, w1, w2, vw:innerWidth,
     cote:cel.length===3 && Math.abs(cel[0].top-cel[1].top)<1 && Math.abs(cel[1].top-cel[2].top)<1 && cel[0].left<cel[1].left && cel[1].left<cel[2].left, fond:getComputedStyle(ap[0]).backgroundColor};
   }, id);
   ok(r.n===r.nPdf && r.meme, id+' : l\'écran montre les '+r.nPdf+' page(s) du PDF, à l\'identique');
   ok(!r.vieux && r.cote, id+' : en portrait, accord · arpège · gamme côte à côte (plus de version empilée)');
   ok(r.w0<=r.vw && r.w1>r.vw*1.8 && Math.abs(r.w2-r.w0)<1, id+' : toucher agrandit la page ('+Math.round(r.w0)+' → '+Math.round(r.w1)+' px), toucher encore la remet ('+Math.round(r.w2)+')');
  }
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1737.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
