// v1746 — Magic en paysage : panneaux des drops fermés en arrivant, un seul ouvert, le drop lisible et entier ; « Drop 2 / Drop 3 » (Playwright).
// node outils/magicpaysage1746-test.js essai/complet.html [sabotage|sabotage2]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]||'';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const errs=[];
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{
 // paysage, texte agrandi comme chez Jérémy
 const p=await b.newPage({viewport:{width:851,height:393}}); p.on('pageerror',e=>errs.push(e.message));
 await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate(async(SAB)=>{ const w=ms=>new Promise(r=>setTimeout(r,ms));
   document.documentElement.style.fontSize="130%";
   if(SAB==='sabotage'){ const st=document.createElement("style"); st.textContent="html body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .chord-diagram-wrap{display:flex !important}"; document.head.appendChild(st); }
   if(SAB==='sabotage2') window._magicDropFermer=()=>{};
   applyHomeChoice("magic"); await w(400);
   const cartes=()=>[...document.querySelectorAll("#chordGrid .chord-card")].filter(c=>c.querySelector(":scope > .magic-drop-chev"));
   // ouverts avant d'arriver en vue Accords
   cartes()[0].querySelector(":scope > .magic-drop-chev").click(); cartes()[1].querySelector(":scope > .magic-drop-chev").click(); await w(100);
   _paysageVue="accords"; _paysageAppliquer(); await w(400);
   const ouverts=()=>cartes().filter(c=>c.querySelector(":scope > .magic-drop-panel").style.display!=="none").length;
   const o0=ouverts();
   const hFerme=cartes()[2].querySelector(".chord-diagram-wrap svg").getBoundingClientRect().height;
   cartes()[0].querySelector(":scope > .magic-drop-chev").click(); await w(100);
   cartes()[1].querySelector(":scope > .magic-drop-chev").click(); await w(300);
   const o1=ouverts();
   const c=cartes()[1], cr=c.getBoundingClientRect(), ds=c.querySelector(".magic-drop-panel > svg"), d=ds?ds.getBoundingClientRect():{height:0,top:0,bottom:1e9};
   const main=c.querySelector(":scope > .chord-diagram-wrap").getBoundingClientRect().height;
   const lab=[...c.querySelectorAll(".magic-drop-panel button")].slice(0,2).map(x=>x.textContent);
   const aj=c.querySelector(".magic-drop-panel button[title^='Ajouter']"), ajout=aj?aj.getBoundingClientRect():{right:1e9};
   return {o0,o1,hFerme,hDrop:d.height,dedans:d.bottom<=cr.bottom+1 && d.top>=cr.top, main, lab, ajoutDedans:ajout.right<=cr.right+1}; }, SAB);
 ok(r.o0===0,'en arrivant en vue Accords, panneaux fermés ('+r.o0+' ouverts)');
 ok(r.o1===1,'en paysage, un seul panneau ouvert ('+r.o1+')');
 ok(r.main===0,'carte ouverte : le diagramme de la carte laisse la place');
 ok(r.dedans,'le diagramme du drop tient entier dans la carte');
 ok(r.hDrop>=0.55*r.hFerme,'le drop reste lisible ('+Math.round(r.hDrop)+' px contre '+Math.round(r.hFerme)+' pour une carte fermée)');
 ok(r.lab[0]==='Drop 2' && r.lab[1]==='Drop 3','boutons « Drop 2 / Drop 3 » (lu : '+r.lab.join(' / ')+')');
 ok(r.ajoutDedans,'« + ajouter » tient dans la carte');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1746,'badge ≥ v1746');
 // portrait : rien ne change, plusieurs panneaux peuvent rester ouverts
 const q=await b.newPage({viewport:{width:393,height:851}}); q.on('pageerror',e=>errs.push(e.message));
 await q.goto(F); await q.waitForTimeout(1200);
 const n=await q.evaluate(async()=>{ applyHomeChoice("magic"); await new Promise(r=>setTimeout(r,400));
   const ch=[...document.querySelectorAll("#chordGrid .magic-drop-chev")]; ch[0].click(); ch[1].click(); await new Promise(r=>setTimeout(r,200));
   return [...document.querySelectorAll("#chordGrid .magic-drop-panel")].filter(x=>x.style.display!=="none").length; });
 ok(n===2,'portrait : deux panneaux ouverts restent ouverts ('+n+')');
 ok(!errs.length,'pas d\'erreur JS '+errs.join(' | '));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
