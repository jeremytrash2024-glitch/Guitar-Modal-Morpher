// v1742 — fiche 📋 : un accord par rangée, partout ; chaque accord a sa rangée (une seule fois) ; diagramme en grand (28 mm de large).
// node outils/fiche1742-test.js essai/complet.html [sabotage1]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['if(!g || g.cle!==cle || g.accords.length>=1){','if(!g || g.cle!==cle || g.accords.length>=2){'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1742.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1742.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]); let plus=0, manque=0, doubl=0;
   G.forEach(gr=>{ const GG=_sfGroupes(gr); GG.forEach(g=>{ if(g.accords.length!==1) plus++; });
    const k=GG.map(g=>g.accords[0].name+'|'+g.accords[0].voicing+'|'+g.cle); doubl+=k.length-new Set(k).size;
    const vus=new Set(GG.flatMap(g=>g.accords.map(a=>a.name+'|'+a.voicing))); gr.chords.forEach(c=>{ if(!vus.has(c.name+'|'+c.voicing)) manque++; }); });
   const gr=G.find(g=>g.id==="fus-quartes-glissent"); _loadGridOntoBoard(gr); renderGridChords(gr); document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,150));
   const larg=[...document.querySelectorAll("#grilleFiche .sf-accord .fiche-diag")].map(d=>{ const V=[...d.querySelectorAll("line")].filter(l=>l.getAttribute("x1")===l.getAttribute("x2")).map(l=>+l.getAttribute("x1")); return Math.max(...V)-Math.min(...V); });
   const titres=[...document.querySelectorAll("#grilleFiche .sf-titre-bloc")].map(t=>t.textContent);
   return {plus, manque, doubl, larg, titres}; });
  ok(R.plus===0, 'un accord par rangée sur toutes les grilles ('+R.plus+' rangées à plusieurs)');
  ok(R.manque===0 && R.doubl===0, 'chaque accord a sa rangée, une seule fois ('+R.manque+' manquants, '+R.doubl+' en double)');
  ok(R.larg.length===R.titres.length && R.larg.every(w=>w>18), 'Le Mi ne bouge pas : '+R.titres.length+' rangées, diagrammes de '+Math.min(...R.larg).toFixed(1)+' mm de large ('+R.titres.join(' | ')+')');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1742.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
