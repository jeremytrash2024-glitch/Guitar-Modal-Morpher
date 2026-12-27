// v1646 — sons à la demande (version GitHub). Sabotages vérifiés (rouges) : sans attente des banques en route,
// sans préchargement, préchauffage muet qui télécharge ; et l'index.html de la v1645 (tout chargé à l'ouverture). Lancer : servir la racine du dépôt en http://127.0.0.1:8766/ puis
//   node outils/sons1646-test.js index.html complet.html
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const [L,C]=process.argv.slice(2);
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const nomDe=u=>(u.match(/sons\/([A-Z_]+)\.js/)||[])[1];
async function ouvrir(b,f,opt={}){
  const p=await (await b.newContext({serviceWorkers:'block'})).newPage(); const err=[], req=[];   // v1872 : l'enregistrement « sans réseau » a son propre test (hors1872)
  const t0=Date.now();
  p.on('pageerror',e=>err.push(String(e)));
  if(opt.coupe) await p.route('**/sons/**',r=>r.abort());
  p.on('request',r=>{ const n=nomDe(r.url()); if(n) req.push({n,t:Date.now()}); });
  await p.goto('http://127.0.0.1:8766/'+f+'?brut',{waitUntil:'load',timeout:120000});
  await p.waitForTimeout(2500);
  return {p,err,req};
}
async function jouer(o,grille){   // lance, attend le vrai départ ; renvoie ce qui était prêt à ce moment-là
  const {p}=o; const tClic=Date.now();
  await p.evaluate(g=>{ window.__msgVu=false; const mo=new MutationObserver(()=>{ if(document.getElementById('sonsAttente')) window.__msgVu=true; }); mo.observe(document.body,{childList:true}); _emoJouerGrille(g); },grille);
  const r=await p.evaluate(()=>new Promise(res=>{ const t=Date.now(); const iv=setInterval(()=>{ if(_gridSchedTimer || Date.now()-t>20000){ clearInterval(iv);
      const etat=o=>Object.keys(o).map(k=>k+':'+(o[k].fini?'prêt':'en cours'));
      res({demarre:!!_gridSchedTimer, attente:Date.now()-t, msgVu:window.__msgVu, msgReste:!!document.getElementById('sonsAttente'), guit:etat(_guitEch), basse:etat(_bassEch), timbre:_bassTimbre}); } },30); }));
  r.tDepart=Date.now(); r.tClic=tClic; return r;
}
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
  // 1. Ouverture : rien ne se télécharge
  const a=await ouvrir(b,L);
  const vide=await a.p.evaluate(()=>Object.keys(window._SONS||{}).filter(n=>window[n]).length);
  ok(a.req.length===0 && vide===0, 'ouverture : aucune banque téléchargée ('+a.req.map(x=>x.n)+')');
  ok(a.err.length===0,'ouverture : aucune erreur JS '+a.err.slice(0,2));
  // 2. Référence : ce dont la grille a besoin, d'après complet.html
  const c=await ouvrir(b,C); const rc=await jouer(c,'jz-basse-marche');
  ok(rc.demarre && !rc.msgVu && c.req.length===0,'complet.html : départ sans message ni téléchargement ('+rc.attente+' ms)');
  const besoin=rc.guit.concat(rc.basse).map(x=>x.split(':')[0]).sort();
  // 3. Version légère : attend les sons, avec message
  const r=await jouer(a,'jz-basse-marche');
  ok(r.demarre,'légère : la grille démarre ('+r.attente+' ms d\'attente)');
  ok(r.msgVu && !r.msgReste,'légère : « Chargement des sons… » affiché puis effacé');
  ok(r.guit.concat(r.basse).every(x=>/prêt/.test(x)) && r.guit.length+r.basse.length>0,'légère : au départ tout est décodé '+JSON.stringify(r.guit.concat(r.basse)));
  // complet.html décode aussi les sons du préchauffage muet (le piano ici) ; la légère ne les télécharge pas.
  const eux=r.guit.concat(r.basse).map(x=>x.split(':')[0]).sort();
  ok(eux.every(x=>besoin.includes(x)),'légère : rien de plus que complet.html ('+eux+' ⊂ '+besoin+')');
  const avant=new Set(a.req.filter(x=>x.t<=r.tDepart).map(x=>x.n));
  ok(!avant.has('CLAV_ECH_PIANO'),'légère : le préchauffage muet ne télécharge rien (pas de piano pour cette grille)');
  ok([...avant].filter(n=>n!=='BATT_ECH_KITS').length===eux.length && avant.size<10,'légère : seulement les banques de la grille avant le départ ('+[...avant]+')');
  await a.p.waitForTimeout(5000);
  const rates=a.req.filter(x=>x.t>r.tDepart && x.t<r.tDepart+5000 && !avant.has(x.n)).map(x=>x.n);
  ok(rates.length===0,'légère : aucune banque oubliée pendant les 5 premières secondes ('+rates+')');
  await a.p.waitForTimeout(22000);
  const tous=await a.p.evaluate(()=>Object.keys(window._SONS).filter(n=>window[n]).length);
  ok(tous<=9,'v1926 : pendant la lecture, seules les banques des grilles jouées sont en mémoire ('+tous+'/18)');
  const r2=await jouer(a,'jz-tierce-dessous').catch(e=>({}));
  ok(a.err.length===0,'légère : aucune erreur JS '+a.err.slice(0,2));
  // 4. Grille suivante après préchargement : départ sans attente réseau
  await a.p.evaluate(()=>stopGridPlay()); await a.p.waitForTimeout(500);
  const r3=await jouer(a,'jz-basse-marche'); ok(r3.demarre && !r3.msgVu,'après préchargement : départ sans message ('+r3.attente+' ms)');
  // 5. Contrebasse : bonne banque
  const u=await ouvrir(b,L); const ru=await jouer(u,'jz-tierce-dessous');
  ok(ru.demarre && u.req.some(x=>x.n==='BASS_ECH_UPRIGHT'),'contrebasse demandée pour « La tierce en dessous » ('+ru.timbre+')');
  // 6. Réseau coupé : la grille part quand même, au synthé, sans erreur
  const k=await ouvrir(b,L,{coupe:true}); const rk=await jouer(k,'jz-basse-marche');
  ok(rk.demarre && rk.attente<3000 && !rk.msgReste,'réseau coupé : départ au synthé sans attendre ('+rk.attente+' ms)');
  ok(k.err.length===0,'réseau coupé : aucune erreur JS '+k.err.slice(0,2));
  await b.close(); console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
})();
