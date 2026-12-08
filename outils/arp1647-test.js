// v1647 — Arpèges : ‹ Position › sur une même ligne, flèches collées, texte entier ; ▶ Jouer dessous. Écran 412 px (Honor).
// Servir la racine en http://127.0.0.1:8766/ puis node outils/arp1647-test.js essai/
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const U=process.argv[2]||'essai/'; let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
  const p=await b.newPage({viewport:{width:412,height:915},deviceScaleFactor:2,isMobile:true,hasTouch:true}); const err=[]; p.on('pageerror',e=>err.push(String(e)));
  await p.goto('http://127.0.0.1:8766/'+U,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
  const r=await p.evaluate(()=>{ const d=document.getElementById('accArpeges'); d.open=true; d.scrollIntoView();
    document.getElementById('arpSuiv').click();
    const R=id=>document.getElementById(id).getBoundingClientRect(); const a=R('arpPrec'), v=R('arpVue'), s=R('arpSuiv'), j=R('arpJouer'); const ve=document.getElementById('arpVue');
    return {a,v,s,j, txt:ve.textContent, coupe:ve.scrollWidth>ve.clientWidth}; });
  await p.screenshot({path:'/tmp/arp1647.png',clip:{x:0,y:Math.max(0,r.a.top-40),width:412,height:220}});
  const ligne=(x,y)=>Math.abs((x.top+x.bottom)/2-(y.top+y.bottom)/2)<4;
  ok(ligne(r.a,r.v)&&ligne(r.v,r.s),'‹ Position › sur la même ligne');
  ok(r.a.right<=r.v.left && r.v.left-r.a.right<=8 && r.s.left-r.v.right<=8 && r.s.left>=r.v.right,'flèches collées à la position ('+Math.round(r.v.left-r.a.right)+' / '+Math.round(r.s.left-r.v.right)+' px)');
  ok(r.j.top>=r.v.bottom,'▶ Jouer en dessous');
  ok(/^Position 2 \/ \d+ \(cases/.test(r.txt) && !r.coupe,'texte entier : « '+r.txt+' »');
  ok(r.a.width>=44 && r.s.width>=44,'flèches assez grandes pour le doigt ('+Math.round(r.a.width)+' px)');
  ok(!err.length,'aucune erreur JS '+err.slice(0,2));
  await b.close(); console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0); })();
