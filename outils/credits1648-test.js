// v1648 — crédits visibles en bas de l'accueil (nom de Jérémy + FluidR3 GM / Frank Wen / CC BY 3.0, lien vers la licence),
// cachés quand une carte de l'accueil est ouverte. Servir la racine en http://127.0.0.1:8766/ puis node outils/credits1648-test.js essai/
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const U=process.argv[2]||'essai/'; let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
  const p=await b.newPage({viewport:{width:412,height:915},deviceScaleFactor:2,isMobile:true,hasTouch:true}); const err=[]; p.on('pageerror',e=>err.push(String(e)));
  await p.goto('http://127.0.0.1:8766/'+U,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
  const r=await p.evaluate(()=>{ const c=document.getElementById('homeCredits'); if(!c) return null; c.scrollIntoView({block:'center'});
    const vis=e=>!!e && getComputedStyle(e).display!=='none' && e.getBoundingClientRect().height>0; const a=c.querySelector('a');
    const o={txt:c.textContent, vis:vis(c), lien:a&&a.href, tailleTxt:parseFloat(getComputedStyle(c).fontSize), larg:c.getBoundingClientRect().width};
    document.getElementById('homeStyle').click(); o.apresCarte=vis(c);
    const t=[...document.querySelectorAll('[title]')].map(e=>e.title).join(' | '); o.vieuxTitres=/slap \(FluidR3|Rhodes et clavecin : notes enregistrées/.test(t); return o; });
  await p.screenshot({path:'/tmp/credits1648.png'});
  ok(r && r.vis,'crédits visibles sur l\'accueil');
  ok(r && /Jérémy Montély/.test(r.txt) && /tous droits réservés/.test(r.txt),'ton nom et « tous droits réservés »');
  ok(r && /FluidR3 GM/.test(r.txt) && /Frank Wen/.test(r.txt) && /CC BY 3\.0/.test(r.txt),'FluidR3 GM, Frank Wen, CC BY 3.0');
  ok(r && /creativecommons\.org\/licenses\/by\/3\.0/.test(r.lien||''),'lien vers la licence');
  ok(r && r.tailleTxt>=11 && r.larg<=412,'lisible sur le téléphone ('+(r&&r.tailleTxt)+' px)');
  ok(r && !r.apresCarte,'cachés quand une carte de l\'accueil est ouverte');
  ok(r && !r.vieuxTitres,'bulles d\'aide sans slap, Rhodes ni clavecin enregistrés');
  ok(!err.length,'aucune erreur JS '+err.slice(0,2));
  await b.close(); console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0); })();
