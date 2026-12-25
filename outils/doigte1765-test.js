// v1765 — La m6(maj7) prend le doigté choisi par Jérémy, 5-x-4-5-5-4. node outils/doigte1765-test.js essai/complet.html [sabotage1]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['"0,3,7,9,11":{f:[5,null,4,5,5,4], root:9}','"0,3,7,9,10":{f:[5,null,4,5,5,4], root:9}'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1765.html', h.split(a).join(b)); F='essai/_sab1765.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ const p=await b.newPage(); await p.goto('http://127.0.0.1:8766/'+F+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000);
  const r=await p.evaluate(()=>{ const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   const T=[40,45,50,55,59,64], s=f=>f.map(x=>x===null?"x":x).join("-"); appState.root="A";
   const M=_ebPlan([find("Mineur mélodique"),find("Ionien (Majeur)")])[0], d=_ebDoigte(M.A,null);
   return {nom:M.A.nom, f:d&&s(d.f), notes:d ? d.f.map((x,i)=>x===null?null:(T[i]+x)%12).filter(x=>x!==null).join(",") : null, badge:/v(?:1[89]\d\d|17(?:6[5-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML)}; });
  ok(r.nom==="Am6(maj7)" && r.f==="5-x-4-5-5-4", 'La m6(maj7) : 5-x-4-5-5-4 ('+r.f+')');
  ok(r.notes==="9,6,0,4,8", 'il joue La Fa# Do Mi Sol# ('+r.notes+')');
  ok(r.badge, 'badge ≥ v1765');
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1765.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
