// v1750 — paysage : rien ne s'écrit sous la bascule « Gamme | Accords » (Magic et grille, deux vues) ; portrait inchangé (Playwright).
// node outils/titre1750-test.js essai/complet.html [sabotage]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]||'';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const errs=[];
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 const ouvre=async(vp,cas,vue)=>{ const p=await b.newPage({viewport:vp}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1200);
  const r=await p.evaluate(async([cas,vue,SAB])=>{ const w=ms=>new Promise(r=>setTimeout(r,ms)); document.documentElement.style.fontSize="130%";
   if(SAB){ const st=document.createElement("style"); st.textContent="html body.in-app.grid-mode details#accChords > summary{display:flex !important}"; document.head.appendChild(st); }
   if(cas==="magic") applyHomeChoice("magic"); else { const gr=STYLE_FAMILIES.flatMap(f=>f.grids)[5]; enterApp(); _loadGridOntoBoard(gr); renderGridChords(gr); _activeGrid=gr; document.body.classList.add("in-app","grid-mode"); }
   await w(400); if(vue){ _paysageVue=vue; _paysageAppliquer(); await w(300); }
   const pb=document.getElementById("paysageBascule"), pr=pb.getBoundingClientRect();
   const sous=[...document.querySelectorAll("summary")].filter(e=>{ const r=e.getBoundingClientRect(); return r.width>0 && r.height>0 && r.top<pr.bottom && r.bottom>pr.top && r.left<pr.right && r.right>pr.left; }).map(e=>e.textContent.trim().slice(0,20));
   const s=document.querySelector("#accChords > summary"), vu=s.getBoundingClientRect().height>0;
   return {sous, vu}; },[cas,vue,SAB]);
  await p.close(); return r; };
 try{
  for(const cas of ["magic","grille"]) for(const vue of ["accords","gamme"]){
   const r=await ouvre({width:877,height:393},cas,vue);
   ok(r.sous.length===0, `paysage ${cas} vue ${vue} : rien sous « Gamme | Accords » (${r.sous.join(', ')||'—'})`);
  }
  const q=await ouvre({width:393,height:851},"magic",null);
  ok(q.vu,'portrait : l\'en-tête « 🎹 » de la section des accords reste là');
  const p=await b.newPage(); await p.goto(F); await p.waitForTimeout(800);
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1750,'badge ≥ v1750');
  ok(!errs.length,'pas d\'erreur JS '+errs.join(' | '));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
