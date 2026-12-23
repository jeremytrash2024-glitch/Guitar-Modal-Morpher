// v1767 — Étude modale en paysage (maquette v2) : manche à gauche, l'étape à droite sans défilement, un mode à la fois sur le manche
// (orange = va changer, vert = arrivée, tout bleu à l'étape 4 / en lecture), légende courte, diagrammes à l'étape 4 ; portrait inchangé.
// node outils/paysage1767-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['document.body.classList.toggle("ep-pays", oui);','document.body.classList.toggle("ep-pays", false);'],
             sabotage2:['if(_paysAccent && !(inS&&inT)){','if(false){'] };
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1767.html', h.split(a).join(b)); F='essai/_sab1767.html'; }
const prep=async(p)=>p.evaluate(async()=>{ document.documentElement.style.fontSize="130%"; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   appState.root="A"; appState.chain=[find("Diminuée (demi-ton)"),find("Hirajoshi")]; onChainChanged({resetMorph:true}); applyHomeChoice("study"); await new Promise(r=>setTimeout(r,500)); });
const lire=()=>{ const g=[...document.querySelectorAll("#board g.note-hit")].filter(x=>!x.closest("#ntLayer,#rfgLayer")); const c=g.map(x=>x.querySelector("circle")).filter(Boolean);
  return { n:c.length, tirets:c.filter(x=>x.getAttribute("stroke-dasharray")).length, orange:c.filter(x=>x.getAttribute("fill")==="#f0851f").length, vert:c.filter(x=>x.getAttribute("fill")==="#2fb36a").length,
           labels:[...new Set(g.map(x=>x.querySelector("text") && x.querySelector("text").textContent))].sort().join(" "), leg:document.getElementById("epLegende").textContent }; };
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:919,height:411},isMobile:true,hasTouch:true}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000); await prep(p);
  const r=await p.evaluate(async(lireS)=>{ const lire=eval(lireS), R={}; const att=ms=>new Promise(r=>setTimeout(r,ms)), box=id=>{ const e=document.getElementById(id); if(!e) return null; const q=e.getBoundingClientRect(); return {l:q.left,r:q.right,t:q.top,b:q.bottom,w:q.width,h:q.height}; };
   R.pays=document.body.classList.contains("ep-pays");
   const t3=document.querySelector('#epRail button[data-n="3"]'); if(t3) t3.click(); await att(300);
   R.cartes=["epC1","epC2","epC3","epC4"].filter(id=>{ const e=document.getElementById(id); return e && e.offsetParent!==null; });
   R.board=box("boardScroll"); R.col=box("etudeParcours"); R.entendre=box("epEntendre"); R.arp=box("epArp");
   R.intro=[...document.querySelectorAll(".ep-intro")].some(e=>e.offsetParent!==null);
   R.retour=!!document.querySelector("#epRail .ep-retour") && document.querySelector("#epRail .ep-retour").offsetParent!==null;
   R.a=lire();
   const ms=document.getElementById("morphSlider"); ms.value="80"; ms.dispatchEvent(new Event("input",{bubbles:true})); await att(300); R.b=lire();
   ms.value="0"; ms.dispatchEvent(new Event("input",{bubbles:true})); await att(200);
   document.querySelector('#epRail button[data-n="4"]').click(); await att(300); R.c=lire();
   R.diag=document.querySelectorAll("#epVamp .ep-acc svg").length; R.noms=[...document.querySelectorAll("#epVamp .ep-acc b")].map(x=>x.textContent);
   R.backing=box("epBacking");
   document.getElementById("epBacking").click(); await att(2200); R.d=lire(); R.joue=[...document.querySelectorAll("#epVamp .ep-acc.joue b")].map(x=>x.textContent); document.getElementById("epBacking").click(); await att(200);
   R.badge=/v(?:1[89]\d\d|17(?:6[7-9]|[7-9]\d)) · /.test(document.documentElement.innerHTML); return R; }, lire.toString());
  const W=919,H=411;
  ok(r.pays, 'paysage : l\'Étude passe en deux colonnes');
  ok(r.cartes.length===1 && r.cartes[0]==="epC3", 'onglet 3 : seule l\'étape 3 est montrée ('+r.cartes.join(",")+')');
  ok(r.board && r.board.r<=0.61*W && r.board.w>0.5*W && r.col && r.col.l>=0.58*W, 'manche à gauche ('+Math.round(r.board&&r.board.w)+' px), étape à droite');
  ok(r.entendre && r.entendre.b<=H && r.arp && r.arp.b<=H, 'les boutons de l\'étape 3 tiennent sans défiler ('+Math.round(r.arp&&r.arp.b)+' / '+H+')');
  ok(!r.intro && r.retour, 'plus de phrase d\'intro, ← à côté des onglets');
  ok(r.a.tirets===0 && r.a.orange>0 && r.a.vert===0 && /^Diminuée.*les notes qui vont changer$/.test(r.a.leg), 'curseur à gauche : Diminuée seule, ce qui va changer en orange ('+r.a.orange+' orange ; « '+r.a.leg+' »)');
  ok(r.b.tirets===0 && r.b.orange===0 && r.b.vert>0 && r.b.labels==="2 3? 5 R b3 b6".replace("3? ","") && /^Hirajoshi.*arrivées$/.test(r.b.leg), 'curseur à droite : Hirajoshi seul, ce qui est arrivé en vert ('+r.b.labels+')');
  ok(r.c.orange===0 && r.c.vert===0 && r.c.tirets===0 && /le mode qui joue/.test(r.c.leg), 'étape 4 : tout en bleu ('+r.c.leg+')');
  ok(r.diag===2 && r.noms.join(" | ")==="La 7(♭9,#11) | La 7#9", 'étape 4 : les deux accords du mode en diagrammes ('+r.noms.join(" | ")+')');
  ok(r.backing && r.backing.b<=H, 'étape 4 : l\'accompagnement tient sans défiler');
  ok(r.d.orange===0 && r.d.vert===0 && r.joue.length===1, 'en lecture : tout bleu, l\'accord qui sonne encadré ('+r.joue.join("")+')');
  // portrait inchangé
  const q=await b.newPage({viewport:{width:393,height:850},isMobile:true,hasTouch:true}); q.on('pageerror',e=>errs.push(e.message));
  await q.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await q.waitForTimeout(2000); await prep(q);
  const s=await q.evaluate(lireS=>{ const lire=eval(lireS); return { pays:document.body.classList.contains("ep-pays"), cartes:["epC1","epC2","epC3","epC4"].filter(id=>document.getElementById(id).offsetParent!==null).length, x:lire() }; }, lire.toString());
  ok(!s.pays && s.cartes===4 && /Dans les deux modes/.test(s.x.leg) && s.x.tirets>0, 'portrait inchangé (4 étapes, légende longue, pointillés)');
  ok(r.badge, 'badge ≥ v1767'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1767.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
