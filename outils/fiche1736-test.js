// v1736 — fiche 📋 : le nom de la progression en tête (titre, sous-titre, famille, tempo, suite des accords), à l'écran et sur chaque page du PDF.
// node outils/fiche1736-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['_ficheLignes(E.titre+(suite?" (suite)":"")','_ficheLignes((suite?" (suite)":"Fiche")'],   // v1737 : l'écran est la page du PDF
             sabotage2:['_ficheLignes(E.titre+(suite?" (suite)":"")','_ficheLignes((suite?" (suite)":"Fiche")'] };   // le PDF ne dit plus le nom
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1736.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1736.html'; }
const IDS=["fus-quartes-sowhat","jz-mineur-devient-dominante","jz-tierce-dessous","fus-sixte-doigt"];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async(ids)=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]), out={};
   for(const id of ids){ const gr=G.find(g=>g.id===id); _loadGridOntoBoard(gr); renderGridChords(gr); document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,120));
    const q=s=>{ const e=document.querySelector("#grilleFiche "+s); return e ? e.textContent : null; };
    const pages=_sfPages(gr), txt=pg=>[...pg.querySelectorAll("text")].map(t=>t.textContent);
    out[id]={titre:gr.name.split(" — ")[0], sous:gr.name.split(" — ").slice(1).join(" — "), accords:gr.chords.map(c=>_accFr(c.name)),
      nom:q(".sf-titre-page"), sousE:q(".sf-sous-page"), grille:[...document.querySelector("#grilleFiche .sf-apercu").querySelectorAll(".sf-grille-page")].map(t=>t.textContent).join(" "), info:q(".sf-info-page"),
      p1:txt(pages[0]), suite:pages.slice(1).map(pg=>[...pg.querySelectorAll(".sf-titre-page")].map(t=>t.textContent).join(" ")),
      avant:(()=>{ const en=document.querySelector("#grilleFiche .sf-titre-page"), bl=document.querySelector("#grilleFiche .sf-bloc"); return !!(en && bl && (en.compareDocumentPosition(bl) & Node.DOCUMENT_POSITION_FOLLOWING)); })() }; }
   return out; }, IDS);
  for(const id of IDS){ const r=R[id];
   ok(r.nom && r.nom.trim()===r.titre.trim() && r.avant, id+' : à l\'écran, le nom « '+r.nom+' » en tête, avant les rangées');
   ok(!r.sous || (r.sousE && r.sousE.length>2), id+' : le sous-titre ('+r.sousE+')');
   ok(r.grille && r.accords.every(a=>r.grille.includes(a)) && /tempo \d+/.test(r.info||''), id+' : la suite des accords et le tempo ('+r.grille+' · '+r.info+')');
   ok(r.p1.some(t=>t.trim()===r.titre.trim()) && r.p1.some(t=>/^La grille : /.test(t)), id+' : le PDF écrit le nom et la grille en page 1');
   ok(r.suite.every(t=>t.includes(r.titre) && /suite/.test(t)), id+' : les pages suivantes rappellent le nom ('+r.suite.length+')'); }
  ok(R["jz-mineur-devient-dominante"].p1.some(t=>/La m6 = Ré 9/.test(t)), 'PDF : le sous-titre en français (La m6 = Ré 9)');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1736.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
