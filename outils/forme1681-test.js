// v1681 — Note en tête : la forme jouée s'allume sur le grand manche (15 cases) et dans la carte de l'accord ; tout s'efface à l'arrêt.
// node outils/forme1681-test.js essai/complet.html [sabotage]   (Playwright + Chrome)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
 const p=await b.newPage({viewport:{width:393,height:851}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{
 await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate(async(SAB)=>{ const out={};
   if(!window._nt || typeof window._nt.montrer!=="function") return {absent:true};
   const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-mineur-tiroirs-la");
   _rgcCartesAccords(gr); _gridNtOn=true; renderFretboard(); out.vb=document.getElementById("board").getAttribute("viewBox");
   if(SAB) window._nt.montrer=()=>{};
   initAudio(); const btn=document.createElement("button"); toggleGridPlay(gr,btn);
   await new Promise(r=>setTimeout(r,3500));
   const L=document.getElementById("ntLayer"); out.cercles=L?L.querySelectorAll("circle").length:0; out.rose=L?L.querySelectorAll(".nt-haut").length:0;
   const c=window._nt.courant(); out.cardOk=!!(c && _gridCarteDe(c.chord));
   out.carte=document.querySelectorAll(".nt-forme").length; out.tete=(document.querySelector(".nt-forme")||{}).textContent||"";
   stopGridPlay(); await new Promise(r=>setTimeout(r,200));
   out.apres=document.querySelectorAll(".nt-forme").length+(document.getElementById("ntLayer")?1:0);
   _gridNtOn=false; renderFretboard(); out.vb12=document.getElementById("board").getAttribute("viewBox");
   return out; }, SAB);
 ok(!r.absent,'module présent');
 ok(r.vb && r.vb.split(" ")[2]==="812" && r.vb12.split(" ")[2]==="662",'manche : 15 cases avec Note en tête, 12 sans ('+r.vb+' / '+r.vb12+')');
 ok(r.cercles===4 && r.rose===1,'grand manche : les 4 notes de la forme cerclées, la note du haut en rose');
 ok(r.cardOk && r.carte===1 && /en tête/.test(r.tete),'carte de l\'accord : le diagramme de la forme jouée, « … en tête » ('+r.tete+')');
 ok(r.apres===0,'à l\'arrêt, tout s\'efface');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]);
 ok(badge>=1681,'badge ≥ v1681'); ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,2).join(' | '));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
