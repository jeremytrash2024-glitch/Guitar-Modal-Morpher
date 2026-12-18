// v1729 — « So What en quartes » : shō en nappe par défaut, basse +4,9 dB (175 %), Solo −8 dB, sax −5 dB (après écoute de Jérémy).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ fs.writeFileSync('/tmp/sab1729.html', fs.readFileSync(process.argv[2],'utf8').replace('soloTour1Muet:true, nappe:"sho",','soloTour1Muet:true,')); F='file:///tmp/sab1729.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ const p=await b.newPage(); await p.goto(F); await p.waitForTimeout(2000);
  const r=await p.evaluate(()=>{ let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="fus-quartes-sowhat" && !gr) gr=x; })); return {n:_nappePour(gr,"fusion"), b:gr.basseDbSynth, s:gr.soloDb, p:gr.phraseDb}; });
  ok(r.n==="sho",'nappe par défaut : shō ('+r.n+')');
  ok(Math.abs(r.b-9.4)<1e-9,'basse +4,9 dB de plus qu\'en v1728 (175 %)');
  ok(r.s===1 && r.p===-1,'Solo −8 dB, sax −5 dB (mesuré : Solo −33,2, sax −30,1, rythmique −23,4, basse −26,4 dB)');
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
