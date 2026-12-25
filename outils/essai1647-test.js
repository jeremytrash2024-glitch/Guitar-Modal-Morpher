// v1647 — deux adresses : essai/ (badge orange, manifeste « Morpher essai ») et racine stable (badge bleu).
// Servir la racine du dépôt en http://127.0.0.1:8766/ puis node outils/essai1647-test.js
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
  async function lire(u){ const p=await b.newPage(); const err=[], ko=[]; p.on('pageerror',e=>err.push(String(e))); p.on('response',r=>{ if(r.status()>=400) ko.push(r.status()+' '+r.url()); });
    await p.goto('http://127.0.0.1:8766/'+u+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
    const r=await p.evaluate(async()=>{ const vb=document.getElementById('versionBadge'); const lk=document.querySelector('link[rel=manifest]');
      const man=await (await fetch(lk.href)).json(); vb.click(); const diag=document.getElementById('panneBox').textContent;
      return {txt:vb.textContent, col:getComputedStyle(vb).color, man:man.short_name, icone:await fetch(new URL(man.icons[0].src,lk.href)).then(r=>r.status), diag:diag.split('\n')[0],
        sons:window._SONS?new URL(window._SONS.SOUF_ECH_SAX,location.href).pathname:''}; });
    r.err=err; r.ko=ko.filter(x=>!/cdnjs|favicon/.test(x)); await p.close(); return r; }
  const e=await lire('essai/'), s=await lire('');
  ok(/ · ESSAI$/.test(e.txt) && e.col==='rgb(255, 152, 0)','essai : badge orange « '+e.txt+' »');
  ok(!/ESSAI/.test(s.txt) && s.col==='rgb(77, 130, 232)','stable : badge bleu « '+s.txt+' »');
  ok(e.man==='Morpher essai' && s.man==='Morpher','manifestes : « '+e.man+' » / « '+s.man+' »');
  ok(e.icone===200 && s.icone===200,'icônes présentes des deux côtés');
  ok(/^v\d+ — generee le /.test(e.diag) && !/v\? /.test(e.diag),'essai : le diagnostic du badge lit toujours le numéro (« '+e.diag+' »)');
  ok(e.sons.startsWith('/essai/sons/') && s.sons.startsWith('/sons/'),'chaque version a ses propres sons ('+e.sons+' / '+s.sons+')');
  ok(!e.err.length && !s.err.length && !e.ko.length && !s.ko.length,'aucune erreur JS ni fichier manquant '+e.err.concat(s.err,e.ko,s.ko).slice(0,3));
  await b.close(); console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
})();
