// v1723 — outil Arpèges : menu « Motif » (groupes de 3/4/5/7, 1·3·2·4, sauts 1·3), sens appliqué au motif, accent, double-croches.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'), path=require('path'); const SAB=process.argv[3]==='sabotage';
let F='file://'+path.resolve(process.argv[2]);
if(SAB){ const h=fs.readFileSync(process.argv[2],'utf8').replace('acc.push(motif!=="simple" && i===0)','acc.push(false)'); fs.writeFileSync('/tmp/sab1723.html',h); F='file:///tmp/sab1723.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const ctx=await b.newContext({viewport:{width:393,height:851}}); const p=await ctx.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto(F); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ localStorage.removeItem('gmmArpPerso'); localStorage.setItem('gmmArpOutil',JSON.stringify({note:2,type:'m7',sens:'s1324'})); });
  await p.reload(); await p.waitForTimeout(1300);
  await p.evaluate(()=>{ enterApp(); document.getElementById('accArpeges').open=true; });
  const has=await p.evaluate(()=>!!document.getElementById('arpMotif')); ok(has,'menu Motif présent'); if(!has) throw new Error('pas de menu');
  ok(await p.evaluate(()=>document.getElementById('arpMotif').value==="1324" && document.getElementById('arpSens').textContent==="↗"),'ancien réglage 1·3·2·4 repris en Motif 1·3·2·4 + ↗');
  await p.evaluate(()=>{ if(document.getElementById('arpVue').textContent==="Tout le manche") document.getElementById('arpVue').click(); });
  const set=(id,v)=>p.evaluate(([id,v])=>{ const e=document.getElementById(id); e.value=String(v); e.dispatchEvent(new Event('change')); },[id,v]);
  const sens=async t=>{ for(let k=0;k<4 && await p.evaluate(()=>document.getElementById('arpSens').textContent)!==t;k++) await p.click('#arpSens'); };
  const joue=()=>p.evaluate(()=>new Promise(r=>{ const o=window.playGuitarMidi, M=[]; window.playGuitarMidi=(m,d,t,v)=>{ M.push([m,t,v]); }; document.getElementById('arpJouer').click(); setTimeout(()=>{ document.getElementById('arpJouer').click(); window.playGuitarMidi=o; r(M); },60); }));
  await set('arpDepuis','R'); await set('arpMotif','simple'); await sens('↗');
  let S=await joue(); const asc=S.map(x=>x[0]); ok(asc.length>=8 && S.every(x=>x[2]===0.55),'tel quel : comme avant (vélocité 0,55) — '+asc.join(','));
  const pasC=S[1][1]-S[0][1];
  const G=(L,f)=>{ const o=[]; f(L,o); return o; };
  const grp=k=>(L,o)=>{ for(let i=0;i+k<=L.length;i++) o.push(...L.slice(i,i+k)); };
  await set('arpMotif','g4'); S=await joue(); ok(S.map(x=>x[0]).join()===G(asc,grp(4)).join(),'groupes de 4 ↗ : 1234 2345… — '+S.map(x=>x[0]).join(','));
  ok(Math.abs((S[1][1]-S[0][1])-pasC/2)<1e-6,'motif en double-croches (deux fois plus serré)');
  await set('arpMotif','g5'); S=await joue(); ok(S.map(x=>x[0]).join()===G(asc,grp(5)).join(),'groupes de 5 ↗');
  ok(S.every((x,i)=>x[2]===(i%5===0?0.8:0.42)),'accent sur la 1re note de chaque groupe de 5');
  await set('arpMotif','g7'); S=await joue(); ok(S.map(x=>x[0]).join()===G(asc,grp(7)).join(),'groupes de 7 ↗');
  await set('arpMotif','g3'); await sens('↘'); S=await joue(); const desc=asc.slice().reverse(); ok(S.map(x=>x[0]).join()===G(desc,grp(3)).join(),'groupes de 3 ↘ : depuis le haut — '+S.map(x=>x[0]).join(','));
  await set('arpMotif','1324'); await sens('↗'); S=await joue(); ok(S.map(x=>x[0]).join()===G(asc,(L,o)=>{ for(let i=0;i+3<L.length;i++) o.push(L[i],L[i+2],L[i+1],L[i+3]); }).join(),'1·3·2·4 ↗ (comme en v1722)');
  await set('arpMotif','t13'); await sens('↗↘'); S=await joue(); const t13=(L,o)=>{ for(let i=0;i+2<L.length;i++) o.push(L[i],L[i+2]); };
  ok(S.map(x=>x[0]).join()===G(asc,t13).concat(G(desc,t13)).join(),'sauts 1·3 ↗↘ : monte puis redescend en sauts — '+S.map(x=>x[0]).join(','));
  await set('arpMotif','g5'); ok(await p.evaluate(()=>JSON.parse(localStorage.getItem('gmmArpOutil')).motif==="g5"),'motif gardé au rechargement');
  ok(await p.evaluate(()=>[...document.getElementById('arpSens').textContent].length<=2),'le bouton sens n\'a plus que ↗ ↘ ↗↘');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
