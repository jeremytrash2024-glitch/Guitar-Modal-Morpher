// v1758 — Étude modale : carte 2, un ▶ par mode + « Tous à la suite » ; carte 3, l'arpège du 1er mode puis le même dans le 2e.
// node outils/arpab1758-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['c.forEach((ref,i)=>jm.appendChild(','c.slice(0,2).forEach((ref,i)=>jm.appendChild('],   // le 3e mode sans bouton
             sabotage2:['if(chg!==null && !seule) pcs.push(chg);','if(false) pcs.push(chg);'] };                 // la note qui change absente de l'arpège
if(SAB){ const [a,b]=SABS[SAB]; const h=fs.readFileSync(F,'utf8'); if(!h.includes(a)) { console.log('sabotage introuvable'); process.exit(2); } fs.writeFileSync('essai/_sab1758.html', h.split(a).join(b)); F='essai/_sab1758.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; initAudio(); await audioCtx.resume(); document.getElementById("homeStudy").click(); await new Promise(r=>setTimeout(r,800));
   const find=n=>{ for(const k in SCALES){ const i=SCALES[k].modes.findIndex(m=>m.name===n); if(i>=0) return {family:k,idx:i}; } };
   appState.root="A"; appState.chain=[find("Mineur mélodique"),find("Lydien b3"),find("Diminuée (demi-ton)")]; onChainChanged({resetMorph:true});
   applyHomeChoice("study"); await new Promise(r=>setTimeout(r,300));   // repasse par le parcours (rendre)
   R.chaine=appState.chain.map(x=>modeOf(x).name).join(" → ");
   const jm=document.getElementById("epJoueModes"); R.boutons=jm ? [...jm.querySelectorAll("button")].map(x=>x.textContent) : null;
   const notes=[]; const p0=window.playPluck; window.playPluck=function(m){ notes.push(m); return p0.apply(this,arguments); }; const n0=window._guitareNette; if(n0) window._guitareNette=function(m){ notes.push(m); return n0.apply(this,arguments); };   // v1844
   const s0=window.playSoloTouche; const solo=[]; window.playSoloTouche=function(m,w,d,v){ solo.push(m); return s0.apply(this,arguments); };
   const b3=jm && [...jm.querySelectorAll("button")].find(x=>/Diminuée/.test(x.textContent)); if(b3) b3.click(); R.dim=notes.splice(0);
   const tous=document.getElementById("epJoueTous"); if(tous) tous.click(); R.tous=notes.splice(0); solo.length=0;
   document.getElementById("epArp").click(); R.morph0=Math.round(appState.morphProgress); await new Promise(r=>setTimeout(r,3200));
   R.arp=solo.splice(0); R.morph1=Math.round(appState.morphProgress); R.txt=(document.getElementById("epArpTxt")||{}).innerHTML||"";
   R.step=appState.chainStep; window.playPluck=p0; window.playSoloTouche=s0; if(n0) window._guitareNette=n0;
   R.badge=/v(?:1[89]\d\d|17(?:5[8-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  console.log('     chaîne : '+r.chaine);
  ok(r.boutons && r.boutons.length===4 && /Mineur mélodique/.test(r.boutons[0]) && /Lydien b3/.test(r.boutons[1]) && /Diminuée/.test(r.boutons[2]) && /Tous à la suite/.test(r.boutons[3]), 'carte 2 : un ▶ par mode + Tous à la suite ('+(r.boutons||[]).join(' | ')+')');
  const dim=[0,1,3,4,6,7,9,10].map(x=>(9+x)%12);
  ok(r.dim.length===9 && r.dim.every(m=>dim.includes(m%12)), '▶ Diminuée joue sa gamme ('+r.dim.length+' notes)');
  ok(r.tous.length===8+8+9, 'Tous à la suite : les 3 gammes ('+r.tous.length+' notes)');
  const A=r.arp.slice(0,4), B=r.arp.slice(4,8), diff=A.map((m,i)=>m!==B[i]);
  ok(r.arp.length===8 && diff.filter(Boolean).length===1 && A[diff.indexOf(true)]%12===2 && B[diff.indexOf(true)]%12===3 && A[0]===69, 'arpège : La Do Ré Mi puis La Do Ré# Mi, seule la note qui change bouge ('+A.join(' ')+' / '+B.join(' ')+')');
  ok(A.every((m,i)=>i===0||m>A[i-1]) && B.every((m,i)=>i===0||m>B[i-1]), 'arpège : les 4 notes montent');
  ok(r.morph0===0 && r.morph1>=95 && r.step===0, 'le manche montre le 1er mode, puis bascule sur le 2e sans changer de passage ('+r.morph0+' → '+r.morph1+', passage '+(r.step+1)+')');
  ok(/La Do Ré Mi → La Do <b[^>]*>Ré#<\/b> Mi/.test(r.txt), 'texte sous le bouton : la note qui change en vert ('+r.txt.replace(/<[^>]+>/g,'*')+')');
  ok(r.badge, 'badge ≥ v1758'); ok(!errs.length, 'aucune erreur de page'+(errs.length?' : '+errs.slice(0,3).join(' | '):''));
 }catch(e){ console.log('FAIL exception', e.message); fail++; }
 await b.close(); if(SAB) try{ fs.unlinkSync('essai/_sab1758.html'); }catch(e){}
 console.log(fail? fail+' échec(s)' : 'TOUT VERT'); process.exit(fail?1:0); })();
