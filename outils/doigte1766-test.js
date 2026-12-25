// v1766 — La maj7#5#11 prend le doigté choisi par Jérémy, 5-x-6-6-6-x. node outils/doigte1766-test.js essai/complet.html [sabotage1]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['"0,4,6,8,11":{f:[5,null,6,6,6,null], root:9}','"0,4,6,8,10":{f:[5,null,6,6,6,null], root:9}'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1766.html', h.split(a).join(b)); F='essai/_sab1766.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ const p=await b.newPage(); await p.goto('http://127.0.0.1:8766/'+F+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000);
  const r=await p.evaluate(()=>{ const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   const T=[40,45,50,55,59,64], s=f=>f.map(x=>x===null?"x":x).join("-"); appState.root="A";
   const M=_ebPlan([find("Lydien augmenté"),find("Ionien (Majeur)")])[0], d=_ebDoigte(M.A,null);
   return {nom:M.A.nom, f:d&&s(d.f), notes:d ? d.f.map((x,i)=>x===null?null:(T[i]+x)%12).filter(x=>x!==null).join(",") : null, badge:/v(?:1[89]\d\d|17(?:6[6-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML)}; });
  ok(r.nom==="Amaj7#5#11" && r.f==="5-x-6-6-6-x", 'La maj7#5#11 : 5-x-6-6-6-x ('+r.f+')');
  ok(r.notes==="9,8,1,5", 'il joue La Sol# Do# Fa ('+r.notes+')');
  ok(r.badge, 'badge ≥ v1766');
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1766.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
