// v1764 — plein écran : La 7(♭9,#11) prend le doigté choisi par Jérémy, x-6-7-6-8-6, et La 7#9 reste à côté (x-x-7-6-8-8).
// node outils/doigte1764-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['"0,1,4,6,10":{f:[null,6,7,6,8,6], root:9}','"0,1,4,6,11":{f:[null,6,7,6,8,6], root:9}'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1764.html', h.split(a).join(b)); F='essai/_sab1764.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000);
  const r=await p.evaluate(()=>{ const R={}, find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   const T=[40,45,50,55,59,64], s=f=>f.map(x=>x===null?"x":x).join("-");
   const run=root=>{ appState.root=root; const M=_ebPlan([find("Ionien (Majeur)"),find("Diminuée (demi-ton)")])[1]; const dA=_ebDoigte(M.A,null), dB=_ebDoigte(M.B,dA?dA.moy:null);
     return {A:M.A.nom, B:M.B.nom, fA:dA&&s(dA.f), fB:dB&&s(dB.f), notesA:dA ? [...new Set(dA.f.map((x,i)=>x===null?null:(T[i]+x)%12).filter(x=>x!==null))].sort((a,b)=>a-b).join(",") : null}; };
   R.la=run("A"); R.do=run("C"); R.badge=/v(?:1[89]\d\d|17(?:6[4-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.la.A==="A7(b9,#11)" && r.la.fA==="x-6-7-6-8-6", 'La 7(♭9,#11) : x-6-7-6-8-6 ('+r.la.fA+')');
  ok(r.la.notesA==="1,3,7,9,10", 'il joue La Do# Ré# Sol Si♭');
  ok(r.la.B==="A7#9" && r.la.fB==="x-x-7-6-8-8", 'La 7#9 à côté : x-x-7-6-8-8 ('+r.la.fB+')');
  ok(r.do.fA==="x-9-10-9-11-9", 'transposé en Do : x-9-10-9-11-9 ('+r.do.fA+')');
  ok(r.badge, 'badge ≥ v1764'); ok(!errs.length, 'aucune erreur de page');
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1764.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
