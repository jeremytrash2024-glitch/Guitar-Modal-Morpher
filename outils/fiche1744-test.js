// v1744 — fiche 📋 : « bâti sur la 6 (13) », « bâti sur la b6 (b13) » (le degré de la gamme, puis son nom sur l'accord) ;
// un même accord dans deux gammes a ses deux rangées (Le mineur à tiroirs : La m7 dorien, éolien, phrygien, puis Ré m9).
// node outils/fiche1744-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['kd=c.name+"|"+c.voicing+"|"+cle;','kd=c.name+"|"+c.voicing+"|"+arp;'],
             sabotage2:['(dgG?dgG+" ("+dg+")":dg)','dg'] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1744.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1744.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]); _fbArpDepuis=5;
   const gr=G.find(g=>g.id==="fus-mineur-tiroirs-la"); _loadGridOntoBoard(gr); renderGridChords(gr); document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,150));
   const rangs=[...document.querySelectorAll("#grilleFiche .sf-bloc")].map(bl=>({t:bl.querySelector(".sf-titre-bloc").textContent, l:[...bl.querySelectorAll(".sf-arp .sf-ligne")].map(x=>x.textContent)}));
   // aucune paire accord + gamme perdue, sur toutes les grilles
   let perdus=0; for(const d of [0,5]){ _fbArpDepuis=d; G.forEach(g=>{ const vus=new Set(_sfGroupes(g).flatMap(x=>x.accords.map(a=>a.name+'|'+a.voicing+'|'+x.cle.split('|')[1])));
     g.chords.forEach(c=>{ const sc=c.scale||g.scale; if(!vus.has(c.name+'|'+c.voicing+'|'+(sc?sc.root+":"+sc.family+":"+sc.idx:""))) perdus++; }); }); }
   _fbArpDepuis=0; return {rangs, perdus}; });
  const T=R.rangs.map(r=>r.t);
  ok(T.length===4 && /dorien/.test(T[0]) && /éolien/.test(T[1]) && /phrygien/.test(T[2]) && /^Ré m9/.test(T[3]), 'Le mineur à tiroirs : 4 rangées, une par tiroir ('+T.join(' | ')+')');
  ok(R.rangs[0] && R.rangs[0].l.includes('bâti sur la 6 (13) → 13 · R · b3 · 5'), 'dorien : « bâti sur la 6 (13) » ('+(R.rangs[0]||{l:[]}).l.join(' / ')+')');
  ok(R.rangs[1] && R.rangs[1].l.includes('bâti sur la b6 (b13) → b13 · R · b3 · 5'), 'éolien : « bâti sur la b6 (b13) »');
  ok(R.perdus===0, 'sur toutes les grilles, chaque accord dans chaque gamme a sa rangée ('+R.perdus+' perdus)');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1744.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
