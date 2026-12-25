// v1641 — grille sans étapes : la ligne sous le manche est rendue au manche ; grille à étapes : rien ne change.
// Lancer : servir le dossier en http://127.0.0.1:8766/ puis node outils/manche1641-test.js fichier.html [fichier-de-reference.html]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const [F,REF]=process.argv.slice(2);
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
async function mesure(b,f,grille,fn){
  const p=await b.newPage({viewport:{width:1206,height:540},deviceScaleFactor:2,isMobile:true,hasTouch:true});
  const err=[]; p.on('pageerror',e=>{ if(!/createGain/.test(String(e))) err.push(String(e)); });   // createGain : audio coupé par le test (initAudio neutralisé)
  await p.goto('http://127.0.0.1:8766/'+f+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1200);
  await p.evaluate(g=>{ initAudio=()=>{}; _emoJouerGrille(g); },grille); await p.waitForTimeout(1500);
  const r=await p.evaluate(()=>{ const b=document.getElementById('board').getBoundingClientRect(); const l=document.getElementById('paysLabel');
    return {h:Math.round(b.height), bas:Math.round(b.bottom), cls:document.body.classList.contains('sans-etapes'), lab:l?l.textContent:'', labVisible:l?getComputedStyle(l).display!=='none':false}; });
  if(fn) r.extra=await fn(p);
  r.err=err; await p.close(); return r;
}
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
  const a=await mesure(b,F,'jz-basse-marche',async p=>{ await p.evaluate(()=>_landChangerGrille(1)); await p.waitForTimeout(500);
      const pendant=await p.evaluate(()=>{const l=document.getElementById('paysLabel'); return {t:l.textContent, vis:getComputedStyle(l).display!=='none', fond:getComputedStyle(l).backgroundColor};});
      await p.waitForTimeout(2800); const apres=await p.evaluate(()=>document.getElementById('paysLabel').textContent); return {pendant,apres}; });
  const e=await mesure(b,F,'cin-tour-du-monde-mi');
  ok(a.cls && !e.cls,'classe sans-etapes : grille sans étapes oui, grille à étapes non');
  ok(a.err.length===0 && e.err.length===0,'aucune erreur JS ('+a.err.concat(e.err).slice(0,2)+')');
  if(REF){ const a0=await mesure(b,REF,'jz-basse-marche'), e0=await mesure(b,REF,'cin-tour-du-monde-mi');
    ok(a.h>a0.h,'sans étapes : le manche grandit ('+a0.h+' → '+a.h+' px)');
    ok(e.h===e0.h,'à étapes : le manche ne bouge pas ('+e0.h+' → '+e.h+' px)'); }
  ok(a.bas<=540,'le manche reste dans l\'écran (bas à '+a.bas+' px sur 540)');
  ok(a.extra.pendant.vis && a.extra.pendant.t.length>0 && a.extra.pendant.fond!=='rgba(0, 0, 0, 0)','changement de grille : le nom s\'affiche en bandeau (« '+a.extra.pendant.t+' »)');
  ok(a.extra.apres==='','2,6 s plus tard, le bandeau disparaît (« '+a.extra.apres+' »)');
  await b.close(); console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
})();
