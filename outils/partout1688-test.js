// v1688 — Note en tête sur toutes les grilles : ligne au plus proche entre accords (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const o={}; const all=STYLE_FAMILIES.flatMap(f=>f.grids);
  if(typeof window._nt.deuxAccords!=="function") return {absent:true};
  if(SAB) window._nt.formeAccord=(c,g,bi)=>{ const A=window._nt.formesPour(c,g); return A?A[bi%A.length]:null; };   // sans la ligne : une forme par mesure, au hasard du compteur
  const G=all.filter(g=>new Set(g.chords.map(c=>c.name)).size>2);
  o.offert=G.filter(g=>window._nt.grilleOk(g)).length; o.multi=G.length;
  const D=[], meme=[]; G.filter(g=>window._nt.grilleOk(g)).forEach(g=>{ window._nt.reset(); let bi=0, prev=null;
    for(let tour=0;tour<2;tour++) g.chords.forEach(c=>{ const bars=Math.max(1,Math.ceil((c.beats||4)/4)); let pk=null;
      for(let k=0;k<bars;k++){ const f=window._nt.formeAccord(c,g,bi); if(f){ if(prev!==null && k===0) D.push(Math.abs(f.haut-prev)); if(k>0 && pk!==null) meme.push(f.haut!==pk); prev=f.haut; pk=f.haut; } bi++; } }); });
  o.pas=D.filter(x=>x<=2).length/D.length; D.sort((a,b)=>a-b); o.med=D[Math.floor(D.length/2)]; o.p90=D[Math.floor(D.length*0.9)]; o.n=D.length; o.bouge=meme.filter(Boolean).length/meme.length;
  const g=all.find(x=>x.id==="jz-montee-jazz"); window._nt.reset(); const a=window._nt.formeAccord(g.chords[0],g,0).haut; window._nt.formeAccord(g.chords[1],g,1); window._nt.reset(); o.repart=window._nt.formeAccord(g.chords[0],g,0).haut===a;
  return o; }, SAB);
 ok(!r.absent,'module de la ligne présent');
 ok(r.offert>250,'interrupteur proposé sur les grilles de plus de 2 accords ('+r.offert+'/'+r.multi+')');
 ok(r.med>=1 && r.med<=2 && r.p90<=2 && r.pas>0.9,'au changement d\'accord, la note du haut avance d\'un pas (médiane '+r.med+', '+Math.round(r.pas*100)+' % à 2 demi-tons ou moins, '+r.n+' changements)');
 ok(r.bouge>0.9,'sur un accord qui dure, elle avance d\'un degré par mesure ('+Math.round(r.bouge*100)+' %)');
 ok(r.repart,'la ligne repart à chaque lecture');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1688,'badge ≥ v1688');
 ok(!errs.length,'pas d\'erreur JS');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
