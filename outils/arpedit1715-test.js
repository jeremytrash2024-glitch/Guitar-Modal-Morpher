// v1715 — outil Arpèges, mode ✎ Éditer : degrés au tap (boutons et manche), ★ Garder dans la liste des types, gardé au rechargement, 🗑.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('if(editIv.has(s)) editIv.delete(s); else editIv.add(s);','editIv.add(s);'); fs.writeFileSync('/tmp/sab1715.html',h); F='file:///tmp/sab1715.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); enterApp(); if(window._mt) _mt.choisir('arpeges'); const a=document.getElementById('accArpeges'); a.open=true; document.getElementById('arpNote').value="4"; document.getElementById('arpNote').dispatchEvent(new Event('change')); document.getElementById('arpType').value="m"; document.getElementById('arpType').dispatchEvent(new Event('change')); });
  await p.click('#arpEditer'); await p.waitForTimeout(100);
  let e=await p.evaluate(()=>window._arpOutilEtat()); ok(e.edit && [...e.editIv].sort((a,b)=>a-b).join()==="0,3,7",'✎ Éditer part de Mi m : R b3 5');
  ok(await p.evaluate(()=>document.querySelectorAll('#arpDegres .arp-deg').length===12 && document.getElementById('arpEdit').style.display===""),'12 boutons de degrés');
  await p.click('#arpDegres .arp-deg[data-s="2"]'); e=await p.evaluate(()=>window._arpOutilEtat()); ok([...e.editIv].sort((a,b)=>a-b).join()==="0,2,3,7",'tap « 9 » : ajouté');
  ok(await p.evaluate(()=>/Mi m\(9\)|Mi m\(add9\)|Mi m\(9\)/.test(document.getElementById('arpInfo').textContent) && [...document.querySelectorAll('#arpBoard g[data-midi] text')].some(t=>t.textContent==="9")),'le manche et le nom suivent (Mi m(9))');
  // tap sur une pastille pâle du manche : ajoute ce degré (b7 = Ré)
  await p.evaluate(()=>{ const g=[...document.querySelectorAll('#arpBoard g.arp-ajout')].find(x=>x.dataset.s==="10"); g.dispatchEvent(new MouseEvent('click',{bubbles:true})); });
  e=await p.evaluate(()=>window._arpOutilEtat()); ok([...e.editIv].sort((a,b)=>a-b).join()==="0,2,3,7,10",'tap sur la pastille pâle b7 du manche : ajoutée');
  await p.evaluate(()=>{ const g=[...document.querySelectorAll('#arpBoard g[data-midi]')].find(x=>((+x.dataset.midi-4)%12+12)%12===2); g.dispatchEvent(new MouseEvent('click',{bubbles:true})); });
  e=await p.evaluate(()=>window._arpOutilEtat()); ok([...e.editIv].sort((a,b)=>a-b).join()==="0,3,7,10",'tap sur une pastille allumée (9) : enlevée');
  await p.click('#arpDegres .arp-deg[data-s="0"]', {force:true}).catch(()=>{}); e=await p.evaluate(()=>window._arpOutilEtat()); ok(e.editIv.includes(0),'la fondamentale reste');
  await p.click('#arpDegres .arp-deg[data-s="5"]'); await p.click('#arpGarder'); e=await p.evaluate(()=>window._arpOutilEtat());
  ok(!e.edit && e.perso.length===1 && /^p\d/.test(e.type) && e.perso[0].iv.join()==="0,3,5,7,10",'★ Garder : ajouté à la liste des types et choisi');
  ok(await p.evaluate(()=>[...document.getElementById('arpType').options].some(o=>/^★ m7\(11\)$/.test(o.textContent))),'nommé « ★ m7(11) » dans le menu');
  await p.reload(); await p.waitForTimeout(1300);
  e=await p.evaluate(()=>Object.assign(window._arpOutilEtat(),{opt:[...document.getElementById('arpType').options].some(o=>o.textContent==="★ m7(11)")})); ok(e.perso.length===1 && /^p\d/.test(e.type) && e.opt,'gardé après rechargement');
  await p.evaluate(()=>{ enterApp(); if(window._mt) _mt.choisir('arpeges'); document.getElementById('accArpeges').open=true; }); await p.click('#arpSuppr'); e=await p.evaluate(()=>window._arpOutilEtat());
  const reste=await p.evaluate(()=>[...document.getElementById('arpType').options].some(o=>/^★/.test(o.textContent))); ok(e.perso.length===0 && e.type==="maj7" && !reste,'🗑 : supprimé');
  const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1715,'badge ≥ v1715');
  ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
