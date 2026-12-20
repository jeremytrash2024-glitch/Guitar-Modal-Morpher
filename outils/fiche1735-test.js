// v1735 — fiche 📋 : diagrammes d'accords à 6 cordes, cases carrées (moins hauts) ; l'arpège dit où il est bâti par
// rapport à chaque accord (« une tierce mineure au-dessus », « un ton en dessous »… puis « bâti sur la b3 → b3 · 5 · b7 · 9 »).
// node outils/fiche1735-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['_ficheDiag(ca, x+(cw-dw)/2, 17, dw, hA, V, q.root, tun,','_ficheDiag(ca, x+(cw-dw)/2, 17, dw, 41, V ? V.filter(v=>v.fret!=null) : V, q.root, tun,'],   // trop haut, cordes jouées seulement
             sabotage2:['"une tierce mineure au-dessus","une tierce majeure au-dessus"','"une tierce au-dessus","une tierce au-dessus"'] };   // plus de précision
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1735.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1735.html'; }
const CAS=[["fus-quartes-sowhat",0,["Ré m11 : un ton en dessous","bâti sur la b7 → b7 · 9 · 11 · 13"]],["fus-quartes-sowhat",1,["Mi m11 : une tierce majeure en dessous","bâti sur la b6 (b13) → b13 · R · b3 · 5"]],
 ["jz-arpege-tierce",0,["La m7 : une tierce mineure au-dessus","bâti sur la b3 → b3 · 5 · b7 · 9"]],
 ["jz-arpege-tierce",3,["Do maj7 : une tierce majeure au-dessus","bâti sur la 3 → 3 · 5 · 7 · 9"]],
 ["jz-tierce-dessous",0,["Ré m7 : une tierce mineure en dessous","bâti sur la 6 (13) → 13 · R · b3 · 5"]],
 ["jz-arpege-immobile",1,["La m7 : une quinte au-dessus","bâti sur la 5 → 5 · b7 · 9 · 11"]],
 ["jz-arpege-immobile",5,["Mi m7 : l'arpège de l'accord","→ R · b3 · 5 · b7"]],
 ["fus-sixte-doigt",0,["La m7 : une tierce mineure en dessous","bâti sur la 6 (13) → 13 · R · b3 · 5"]],["fus-sixte-doigt",1,["La m6 : une tierce mineure en dessous","bâti sur la 6 → 6 · R · b3 · 5"]]];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async(ids)=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]), out={};
   for(const id of ids){ const gr=G.find(g=>g.id===id); _loadGridOntoBoard(gr); renderGridChords(gr); document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,80));
    out[id]=[...document.querySelectorAll("#grilleFiche .sf-bloc")].map(bl=>({
     lignes:[...bl.querySelectorAll(".sf-arp .sf-ligne")].map(t=>t.textContent),
     rel:[...bl.querySelectorAll(".sf-arp .sf-rel")].map(t=>t.textContent),
     diags:[...bl.querySelectorAll(".sf-accord")].map(a=>{ const d=a.querySelector(".fiche-diag"), L=[...d.querySelectorAll("line")], V=L.filter(l=>l.getAttribute("x1")===l.getAttribute("x2")), H=L.filter(l=>l.getAttribute("y1")===l.getAttribute("y2"));
       const ys=V.map(l=>+l.getAttribute("y2")-+l.getAttribute("y1")), xs=V.map(l=>+l.getAttribute("x1")).sort((a,b)=>a-b);
       return {cordes:V.length, haut:Math.max(...ys), pas:xs[1]-xs[0], case:ys[0]/(H.length-1)}; }) })); }
   return out; }, [...new Set([...CAS.map(c=>c[0]),"jz-tierce-trois-positions","jz-saut-quarte","jz-triton-change-de-nom"])]);
  for(const [id,i,att] of CAS){ const bl=(R[id]||[])[i]; ok(bl && att.every(x=>bl.lignes.includes(x)), id+' rangée '+(i+1)+' : '+(bl?bl.lignes.slice(1).join(' / '):'absente')); }
  const tous=Object.values(R).flat(), D=tous.flatMap(x=>x.diags);
  ok(D.length>0 && D.every(d=>d.cordes===6), 'chaque diagramme a ses 6 cordes ('+D.length+' diagrammes ; '+[...new Set(D.map(d=>d.cordes))].join(',')+' cordes)');
  ok(D.every(d=>d.haut<=31 && Math.abs(d.case-d.pas)<0.4), 'diagrammes moins hauts, cases carrées (hauteur max '+Math.max(...D.map(d=>d.haut)).toFixed(1)+' ; case '+D[0].case.toFixed(2)+' × '+D[0].pas.toFixed(2)+')');
  ok(tous.every(x=>x.rel.length>0 && x.rel.every(t=>/ : (un|une|l'arpège|sur la même)/.test(t))), 'chaque rangée dit où l\'arpège est bâti ('+tous.length+' rangées)');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1735.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
