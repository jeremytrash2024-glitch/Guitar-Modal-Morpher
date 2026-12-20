// v1743 — fiche 📋 : une seule place par hauteur (arpège et gamme), le chemin le plus confortable ; Do# m7 cases 14-18 : le Do#5 sur la corde de Sol, case 18.
// node outils/chemin1743-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['cad, _sfChemin(N), L.arp, h, "sf-arp"); }','cad, N, L.arp, h, "sf-arp"); }'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1743.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1743.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]), tun=_sfTun(); let doublA=0, doublG=0, manqueA=0, rangs=0, recul=0;
   _fbArpDepuis=5;
   G.forEach(gr=>{ _sfPages(gr).forEach(pg=>pg.querySelectorAll(".sf-bloc").forEach(bl=>{ rangs++;
    for(const [sel,inc] of [[".sf-arp",1],[".sf-gamme",2]]){ const N=[...bl.querySelectorAll(sel+" .sf-note")].map(c=>({m:+c.dataset.midi, s:+c.dataset.s, f:+c.dataset.f}));
     const M=N.map(n=>n.m); if(new Set(M).size!==M.length){ if(inc===1) doublA++; else doublG++; }
     N.sort((a,b)=>a.m-b.m); for(let i=1;i<N.length;i++) if(N[i].s<N[i-1].s) { recul++; break; } } })); });
   const gr=G.find(g=>g.id==="fus-quartes-glissent"); let csd=null;
   _sfPages(gr).forEach(pg=>pg.querySelectorAll(".sf-bloc").forEach(bl=>{ const cases=[...bl.querySelectorAll(".sf-arp .sf-case")].map(t=>+t.textContent);
     if(cases[0]===14) csd=[...bl.querySelectorAll(".sf-arp .sf-note")].filter(c=>+c.dataset.midi===73).map(c=>c.dataset.s+':'+c.dataset.f); }));
   _fbArpDepuis=0; return {doublA, doublG, recul, rangs, csd}; });
  ok(R.doublA===0 && R.doublG===0, 'aucune hauteur deux fois, sur '+R.rangs+' rangées de toutes les grilles (arpège '+R.doublA+', gamme '+R.doublG+')');
  ok(R.recul===0, 'en montant, le chemin ne redescend jamais de corde ('+R.recul+')');
  ok(JSON.stringify(R.csd)==='["3:18"]', 'Le Mi ne bouge pas, Do# m7 cases 14-18 : Do#5 sur la corde de Sol, case 18 ('+JSON.stringify(R.csd)+')');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1743.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
