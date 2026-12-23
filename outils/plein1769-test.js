// v1769 — plein écran, téléphone couché : manche à gauche (rien ne déborde ni ne se pose dessus), colonne à droite (mode, les 2 diagrammes
// en grand, ‹ ▶ › ✕), plus de grandes flèches ni de noms sur les côtés, plus de grand nom en double ; portrait inchangé.
// node outils/plein1769-test.js essai/complet.html [sabotage1]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['.perf-overlay.active{ display:grid;','.perf-overlay.active{ display:flex;'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1769.html', h.split(a).join(b)); F='essai/_sab1769.html'; }
const entrer=async(p,modes)=>p.evaluate(async(modes)=>{ document.documentElement.style.fontSize="130%"; initAudio(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
  const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
  appState.root="A"; appState.chain=modes.map(find); onChainChanged({resetMorph:true}); applyHomeChoice("study"); await new Promise(r=>setTimeout(r,500));
  document.getElementById("perfBtn").click(); await new Promise(r=>setTimeout(r,800));
  const R=id=>{ const e=document.getElementById(id); const q=e.getBoundingClientRect(); return {l:q.left,r:q.right,t:q.top,b:q.bottom,w:q.width,h:q.height,vis:getComputedStyle(e).display!=="none"&&q.width>0}; };
  const svg=document.querySelector("#perfBoardWrap svg").getBoundingClientRect();
  const accs=[...document.querySelectorAll("#perfDiagram .perf-acc")].map(e=>{const q=e.getBoundingClientRect(); return {l:q.left,r:q.right,w:q.width,b:q.bottom}; });
  return { W:innerWidth,H:innerHeight, svg:{l:svg.left,r:svg.right,t:svg.top,b:svg.bottom}, mode:R("perfModeNow"), now:R("perfChordNow"), side:R("perfSidePrev"), prev:R("perfPrev"),
           diag:R("perfDiagram"), play:R("perfBackingBtn"), exit:R("perfExitBtn"), pb:R("perfPrevBtn"), nb:R("perfNextBtn"), accs }; }, modes);
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ for(const modes of [["Mineur mélodique","Ionien (Majeur)"],["Diminuée (demi-ton)","Hirajoshi"]]){
  const p=await b.newPage({viewport:{width:919,height:411},isMobile:true,hasTouch:true}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
  const r=await entrer(p,modes), m=modes[0];
  ok(r.svg.t>=0 && r.svg.b<=r.H+1 && r.svg.l>=0, m+' : le manche tient dans l\'écran ('+Math.round(r.svg.t)+' → '+Math.round(r.svg.b)+' / '+r.H+')');
  ok(r.mode.vis && r.mode.t>=0 && r.mode.l>=r.svg.r, m+' : nom du mode visible, à droite du manche');
  const col=[r.diag,r.play,r.exit,r.pb,r.nb];
  ok(col.every(x=>x.vis && x.l>=r.svg.r-1 && x.r<=r.W+1 && x.b<=r.H+1), m+' : diagrammes et ‹ ▶ › ✕ dans la colonne de droite, rien sur le manche');
  ok(r.accs.length===2 && r.accs.every(a=>a.w>=110 && a.r<=r.W+1) && r.diag.b<=r.play.t, m+' : 2 diagrammes en grand ('+r.accs.map(a=>Math.round(a.w)).join(", ")+' px), au-dessus des boutons');
  ok(!r.side.vis && !r.prev.vis && !r.now.vis, m+' : plus de grandes flèches, de noms sur les côtés ni de grand nom en double');
  await p.close(); }
  const q=await b.newPage({viewport:{width:393,height:850},isMobile:true,hasTouch:true}); q.on('pageerror',e=>errs.push(e.message));
  await q.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await q.waitForTimeout(1500);
  const s=await entrer(q,["Mineur mélodique","Ionien (Majeur)"]);
  ok(s.side.vis && s.now.vis, 'portrait inchangé (grandes flèches et nom de l\'accord)');
  const badge=await q.evaluate(()=>/v(?:1[89]\d\d|17(?:69|[7-9]\d)) · /.test(document.documentElement.innerHTML)); ok(badge,'badge ≥ v1769');
  ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1769.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
