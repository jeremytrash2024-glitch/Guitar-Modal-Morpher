// v1692 — panneau 🎚 du paysage : « Note en tête » et « 📖 Formes » en tête, en rose, seulement sur les grilles concernées (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage({viewport:{width:851,height:393}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate(async(SAB)=>{ const o={}; const G=STYLE_FAMILIES.flatMap(f=>f.grids); const gr=G.find(g=>g.id==="fus-sol-immobile-neosoul"), sans=G.find(g=>!window._nt.grilleOk(g));
  enterApp(); _loadGridOntoBoard(gr); renderGridChords(gr); _activeGrid=gr; _gridNtOn=false;
  if(typeof _couchesInit==="function") _couchesInit(); if(window._couchesOuvrir) window._couchesOuvrir(true); await new Promise(r=>setTimeout(r,200));
  const nb=document.getElementById("cpNoteTete"), fb=document.getElementById("cpFormes"); o.la=!!(nb&&fb); if(!o.la) return o;
  if(SAB) nb.classList.remove("nt-rose");
  const R=nb.parentNode; o.tete=R.children[0]===nb && R.children[1]===fb; o.rose=getComputedStyle(nb).color==="rgb(255, 111, 174)";
  nb.click(); o.on=_gridNtOn && nb.classList.contains("on");
  _activeGrid=sans; _gridSyncToggles(); o.cache=nb.style.display==="none" && fb.style.display==="none"; o.sans=sans.id;
  _activeGrid=gr; _gridSyncToggles(); fb.click(); const P=document.getElementById("ntGuide"); o.guide=!!(P && !P.classList.contains("hidden"));
  return o; }, SAB);
 ok(r.la,'les deux boutons sont dans le panneau 🎚');
 ok(r.tete,'en tête des interrupteurs'); ok(r.rose,'en rose');
 ok(r.on,'Note en tête s\'allume au toucher'); ok(r.cache,'cachés sur une grille sans Note en tête ('+r.sans+')'); ok(r.guide,'📖 Formes ouvre le guide');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1692,'badge ≥ v1692');
 ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
