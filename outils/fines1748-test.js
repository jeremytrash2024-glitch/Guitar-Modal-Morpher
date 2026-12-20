// v1748 — Magic en paysage : boutons du panneau des drops sur deux rangées fines, le drop plus grand ; portrait inchangé (Playwright).
// node outils/fines1748-test.js essai/complet.html [sabotage]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]||'';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const errs=[];
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 const ouvre=async(vp,pays)=>{ const p=await b.newPage({viewport:vp}); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1200);
  const r=await p.evaluate(async([pays,SAB])=>{ const w=ms=>new Promise(r=>setTimeout(r,ms));
   document.documentElement.style.fontSize="130%";
   if(SAB){ const st=document.createElement("style"); st.textContent="html body.in-app.grid-mode.pv-accords #chordGrid > .chord-card.mg-drop-ouvert > .magic-drop-panel{display:block !important}"; document.head.appendChild(st); }
   applyHomeChoice("magic"); await w(400); if(pays){ _paysageVue="accords"; _paysageAppliquer(); await w(300); }
   const cs=document.querySelectorAll("#chordGrid .chord-card"), c=cs[0], pn=c.querySelector(".magic-drop-panel");
   c.querySelector(".magic-drop-chev").click(); await w(200);
   const R=x=>x.getBoundingClientRect(), cr=R(c);
   const ty=pn.querySelector(".mg-dr-type"), je=pn.querySelector(".mg-dr-jeu"), nv=pn.querySelector(".mg-dr-nav"), aj=pn.querySelector(".mg-dr-aj"), sv=pn.querySelector(":scope > svg");
   const btns=[...pn.querySelectorAll("button")];
   return {l1:ty&&je?Math.abs(R(ty).top-R(je).top):99, l2:nv&&aj?Math.abs(R(nv).top-R(aj).top):99,
     hDrop:R(sv).height, hFerme:R(cs[2].querySelector(".chord-diagram-wrap svg")).height,
     dedans:btns.every(x=>{const r=R(x); return r.right<=cr.right+1 && r.left>=cr.left-1 && r.bottom<=cr.bottom+1;}),
     minH:Math.min(...btns.filter(x=>R(x).height>0).map(x=>R(x).height)),
     txt:[ty?ty.querySelector("button").innerText.trim():"?", aj?aj.querySelector("button").innerText.trim():"?"]}; },[pays,SAB]);
  await p.close(); return r; };
 try{
  const a=await ouvre({width:851,height:393},true);
  ok(a.l1<3,'paysage : D2 D3 et 3 2 1 sur la même rangée');
  ok(a.l2<3,'paysage : ‹ basse › et + sur la même rangée');
  ok(a.hDrop>=0.75*a.hFerme,'paysage : le drop fait au moins 3/4 d\'une carte fermée ('+Math.round(a.hDrop)+' / '+Math.round(a.hFerme)+' px)');
  ok(a.dedans,'paysage : tous les boutons tiennent dans la carte');
  ok(a.minH>=22,'paysage : boutons d\'au moins 22 px de haut ('+Math.round(a.minH)+')');
  ok(a.txt[0]==='D2' && a.txt[1]==='+','paysage : on lit « D2 » et « + » ('+a.txt.join(' / ')+')');
  const q=await ouvre({width:393,height:851},false);
  ok(q.txt[0]==='Drop 2' && q.txt[1]==='+ ajouter','portrait : « Drop 2 » et « + ajouter » comme avant ('+q.txt.join(' / ')+')');
  const p=await b.newPage(); await p.goto(F); await p.waitForTimeout(800);
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1748,'badge ≥ v1748');
  ok(!errs.length,'pas d\'erreur JS '+errs.join(' | '));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
