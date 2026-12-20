// v1740 — fiche 📋 : une rangée a au plus 2 accords, qui tiennent dans 5 cases (Le Mi ne bouge pas en avait 5, cases 7 à 16) ; diagrammes lisibles.
// node outils/fiche1740-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['g.accords.length>=2 || _sfCadre(g.accords.concat([c])).n>5','false'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1740.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1740.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]); let trop=[], large=[], manque=[];
   for(const d of [0,5]){ _fbArpDepuis=d; G.forEach(gr=>{ const GG=_sfGroupes(gr);
    GG.forEach(g=>{ if(g.accords.length>2) trop.push(gr.id+' '+g.accords.length); const c=_sfCadre(g.accords); if(g.accords.length>1 && c.n>5) large.push(gr.id+' '+c.f0+'+'+c.n); });
    const vus=new Set(GG.flatMap(g=>g.accords.map(a=>a.name+'|'+a.voicing))); gr.chords.forEach(c=>{ if(!vus.has(c.name+'|'+c.voicing)) manque.push(gr.id+' '+c.name); }); }); }
   _fbArpDepuis=0; const gr=G.find(g=>g.id==="fus-quartes-glissent"); _loadGridOntoBoard(gr); renderGridChords(gr); document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,150));
   const pas=[...document.querySelectorAll("#grilleFiche .sf-accord .fiche-diag")].map(d=>{ const V=[...d.querySelectorAll("line")].filter(l=>l.getAttribute("x1")===l.getAttribute("x2")).map(l=>+l.getAttribute("x1")).sort((a,b)=>a-b); return V[1]-V[0]; });
   const rangs=[...document.querySelectorAll("#grilleFiche .sf-bloc")].map(b=>b.querySelectorAll(".sf-accord").length);
   return {trop:trop.slice(0,5), nTrop:trop.length, large:large.slice(0,5), nLarge:large.length, manque:manque.slice(0,5), pasMin:Math.min(...pas), rangs}; });
  ok(R.nTrop===0, 'jamais plus de 2 accords sur une rangée ('+R.nTrop+') '+R.trop.join(' | '));
  ok(R.nLarge===0, 'deux accords d\'une rangée tiennent dans 5 cases ('+R.nLarge+') '+R.large.join(' | '));
  ok(R.manque.length===0, 'chaque accord de chaque grille a sa rangée '+R.manque.join(' | '));
  ok(R.rangs.every(n=>n<=2) && R.pasMin>=3, 'Le Mi ne bouge pas : rangées de '+R.rangs.join(', ')+' accords, cordes espacées de '+R.pasMin.toFixed(2)+' mm au moins');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1740.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
