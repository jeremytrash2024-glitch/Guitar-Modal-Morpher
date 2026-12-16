// v1689 — Note en tête : la rythmique joue deux coups qui tiennent (1 et 2½ en 4/4) ; les autres accords gardent leur motif (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); const p=await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ initAudio(); const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-mineur-tiroirs-la"), ch=gr.chords[1], bs=0.6;
  const coups=(subst)=>{ _gridRhythmVoice="guitar"; _gridNtOn=subst; const t=audioCtx.currentTime+0.5; const m=_ntMesure(gr,ch,0,[45,52,55,60,64],t); if(SAB) _ntSubst=false;
    _scheduleGuitarBar(t,null,null,m,"funk",0,ch,4,bs,0,4); const h=window._ntDerniersCoups; return {debuts:h?h.map(x=>x[0]):[], durMin:h?Math.min(...h.map(x=>x[1]))*bs:0, mode:_dernierModeGuitare, subst:!!h}; };
  return {nt:coups(true), sans:coups(false)}; }, SAB);
 ok(r.nt.debuts.length===2 && r.nt.debuts[1]===2.5,'Note en tête : deux coups, sur le 1 et le 2½ ('+r.nt.debuts.join(", ")+')');
 ok(r.nt.durMin>=0.89,'chaque coup tient jusqu\'au suivant (≥ 1,5 temps ; ici '+r.nt.durMin.toFixed(2)+' s)');
 ok(!r.sans.subst,'sans Note en tête : le motif de la grille ('+r.sans.mode+')');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1689,'badge ≥ v1689');
 ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
