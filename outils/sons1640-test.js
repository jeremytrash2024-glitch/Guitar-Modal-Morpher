// OBSOLÈTE depuis v1646 : index.html ne charge plus les banques à l'ouverture (sons à la demande). Voir outils/sons1646-test.js.
// Compare la version légère (index.html + sons/) et la complète dans un vrai Chrome.
// Lancer : python3 -m http.server 8765 --bind 127.0.0.1 (racine du dépôt), puis node outils/sons1640-test.js index.html complet.html
// Sabotage vérifié : une banque mal découpée (regex de commentaire trop gourmande) → ROUGE (BASS_ECH_PICK absent, SyntaxError).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const NOMS=['BASS_ECH_PICK','BASS_ECH_FINGER','BASS_ECH_FRETLESS','BASS_ECH_UPRIGHT','GUIT_ECH_ACIER','GUIT_ECH_CLAIRE','GUIT_ECH_SATUREE','GUIT_ECH_NYLON','CLAV_ECH_PIANO','SOUF_ECH_SAX'];
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
  const res={};
  for(const page of process.argv.slice(2)){
    const p=await b.newPage(); const err=[]; const ko=[];
    p.on('pageerror',e=>err.push(String(e)));
    p.on('requestfailed',r=>ko.push(r.url()));
    p.on('response',r=>{ if(r.status()>=400) ko.push(r.status()+' '+r.url()); });
    await p.goto('http://127.0.0.1:8765/'+page,{waitUntil:'load',timeout:120000});
    await p.waitForTimeout(1500);
    res[page]=await p.evaluate(async(NOMS)=>{
      const o={};
      for(const n of NOMS){ const v=window[n]; o[n]=v?Object.keys(v).map(k=>k+':'+v[k].length).join(','):null; }
      // un son se décode vraiment
      const ctx=new (window.OfflineAudioContext)(1,44100,44100);
      const b64=window.SOUF_ECH_SAX[Object.keys(window.SOUF_ECH_SAX)[0]];
      const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0));
      try{ const buf=await ctx.decodeAudioData(bin.buffer); o._decode=buf.duration.toFixed(2)+' s'; }catch(e){ o._decode='ECHEC '+e; }
      o._boiteErreur=[...document.querySelectorAll('div')].some(d=>d.style.background==='rgb(58, 20, 20)');
      o._badge=(document.body.innerText.match(/v1[0-9]{3}[^\n]{0,30}/)||[''])[0];
      return o;
    },NOMS);
    res[page]._erreurs=err; res[page]._echecsReseau=ko;
    await p.close();
  }
  await b.close();
  const [a,c]=process.argv.slice(2);
  let ok=true;
  for(const n of NOMS){ const same=res[a][n]!==null && res[a][n]===res[c][n]; if(!same) ok=false; console.log(same?'  =':'  ≠',n, res[a][n]?res[a][n].split(',').length+' notes':'ABSENT'); }
  for(const pg of [a,c]) console.log(pg,'décodage:',res[pg]._decode,'| boîte erreur:',res[pg]._boiteErreur,'| erreurs JS:',res[pg]._erreurs.length,res[pg]._erreurs.slice(0,3),'| réseau KO:',res[pg]._echecsReseau.filter(u=>!/cdnjs/.test(u)),'| badge:',res[pg]._badge);
  ok = ok && [a,c].every(pg=>!res[pg]._boiteErreur && res[pg]._erreurs.length===0 && !/ECHEC/.test(res[pg]._decode));
  console.log(ok?'VERT':'ROUGE');
})();
