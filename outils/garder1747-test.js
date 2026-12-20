// v1747 — Magic : la position choisie dans le panneau des drops reste sur la carte (grand diagramme, son, ajout) ; ↺ revient au départ (Playwright).
// node outils/garder1747-test.js essai/complet.html [sabotage]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]||'';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const errs=[];
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 const essai=async(vp,pays)=>{ const p=await b.newPage({viewport:vp}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto(F); await p.waitForTimeout(1200);
  const r=await p.evaluate(async([pays,SAB])=>{ const w=ms=>new Promise(r=>setTimeout(r,ms));
   document.documentElement.style.fontSize="130%";
   let joue=null; const pm=window.playMidiNotes; window.playMidiNotes=function(m){ joue=[...m].sort((a,b)=>a-b).join(","); };
   applyHomeChoice("magic"); await w(400);
   if(pays){ _paysageVue="accords"; _paysageAppliquer(); await w(300); }
   const cartes=[...document.querySelectorAll("#chordGrid .chord-card")].filter(c=>c.querySelector(".magic-drop-chev"));
   const c=cartes[0], chev=c.querySelector(".magic-drop-chev"), pn=c.querySelector(".magic-drop-panel");
   const tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();
   c.click(); const midi0=joue;
   chev.click(); await w(100); chev.click(); await w(100);   // ouvert puis refermé sans rien toucher
   c.click(); const inchange=joue===midi0;
   chev.click(); await w(100);
   const jeu=[...pn.querySelectorAll("button")].find(x=>x.textContent.trim()==="1"); jeu.click(); await w(50);
   const nx=[...pn.querySelectorAll("button")].find(x=>x.innerHTML==="›"||x.textContent==="›"); nx.click(); await w(50);
   const choisi=[...voicingToMidi(pn._cur.voicing,tun)].sort((a,b)=>a-b).join(",");
   if(SAB) pn._choisi=false;
   if(pays) cartes[1].querySelector(".magic-drop-chev").click(); else chev.click();   // en paysage : ouvrir une autre carte referme celle-ci
   await w(200);
   if(pays) cartes[1].querySelector(".magic-drop-chev").click(); await w(200);
   c.click(); const garde=joue===choisi && choisi!==midi0;
   const svg=c.querySelector(".chord-diagram-wrap svg"), h=svg?svg.getBoundingClientRect().height:0;
   const h2=cartes[2].querySelector(".chord-diagram-wrap svg").getBoundingClientRect().height;
   let ajoute=null; const ma=window._magicAddChord; window._magicAddChord=(ch,v)=>{ ajoute=[...voicingToMidi(v,tun)].sort((a,b)=>a-b).join(","); };
   c.dispatchEvent(new MouseEvent("dblclick",{bubbles:true})); window._magicAddChord=ma;
   const dep=c.querySelector(".mg-depart"), depVu=dep && getComputedStyle(dep).display!=="none";
   if(dep) dep.click(); c.click(); const retour=joue===midi0;
   const depCache=dep && getComputedStyle(dep).display==="none";
   window.playMidiNotes=pm;
   return {inchange,garde,h,h2,ajoute,choisi,depVu,retour,depCache}; },[pays,SAB]);
  await p.close(); return r; };
 try{
 for(const [nom,vp,pays] of [["paysage",{width:851,height:393},true],["portrait",{width:393,height:851},false]]){
  const r=await essai(vp,pays);
  // v1749 : refermer sans rien toucher garde aussi la position (voir toujours1749-test.js)
  ok(r.garde, nom+' : refermé, la carte joue la position choisie');
  ok(r.h>=0.9*r.h2, nom+' : la carte la montre en grand ('+Math.round(r.h)+' px, une autre carte '+Math.round(r.h2)+')');
  ok(r.ajoute===r.choisi, nom+' : double-toucher la carte ajoute la position choisie');
  ok(r.depVu, nom+' : ↺ visible quand la carte montre une position choisie');
  ok(r.retour && r.depCache, nom+' : ↺ revient au doigté de départ et se cache');
 }
 const p=await b.newPage(); await p.goto(F); await p.waitForTimeout(800);
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1747,'badge ≥ v1747');
 ok(!errs.length,'pas d\'erreur JS '+errs.join(' | '));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
