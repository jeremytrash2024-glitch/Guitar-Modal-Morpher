// v1752 — la nappe +1,5 dB par défaut (toutes les nappes, mesurée) et le raccourci Chaude · Cordes · Orgue · Rhodes en tête du panneau 🎚 du paysage.
// node outils/nappe1752-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const {execSync}=require('child_process');
// référence : la v1751 telle que publiée (commit 36e82ec), écrite le temps du test
fs.writeFileSync('outils/_ref1751.html', execSync('git show 36e82ec:essai/complet.html',{maxBuffer:1<<28})); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['const NAPPE_DEFAUT_DB=1.5;','const NAPPE_DEFAUT_DB=0;'],
             sabotage2:['pan.insertBefore(_nappeRaccourci({id:"nappeRacPaysage"}), pan.firstChild);',''] };
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1752.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1752.html'; }
const mesure=async(b,F,son)=>{ const p=await b.newPage();
  await p.addInitScript(()=>{ const c0=AudioNode.prototype.connect; AudioNode.prototype.connect=function(t,...r){ if(t instanceof AudioDestinationNode){ const ctx=this.context; if(!ctx.__ana){ const hp=ctx.createBiquadFilter(); hp.type='highpass'; hp.frequency.value=300; const lp=ctx.createBiquadFilter(); lp.type='lowpass'; lp.frequency.value=3000; const a=ctx.createAnalyser(); a.fftSize=2048; c0.call(hp,lp); c0.call(lp,a); ctx.__ana=a; ctx.__in=hp; } c0.call(this,ctx.__in); } return c0.call(this,t,...r); }; });
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async(son)=>{ try{ localStorage.removeItem("gmmNappeVol"); }catch(e){} initAudio(); await audioCtx.resume();
   const gr=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(x=>x.id==="fus-sol-immobile-neosoul"); _loadGridOntoBoard(gr); _nappeVoixId=son; if(typeof _nappeVol!=="undefined") _nappeVol=1;
   const P=()=>{ _gridGuitarOn=false; _gridBassOn=false; _gridDrumsOn=false; _gridPhraseOn=false; _gridSoloOn=false; _gridNappeOn=true; _gridChoeurOn=false; };
   P(); toggleGridPlay(gr, document.createElement('button')); P();
   const a=audioCtx.__ana, buf=new Float32Array(2048); let s=0,n=0; const T0=performance.now();
   await new Promise(res=>{ const iv=setInterval(()=>{ const t=(performance.now()-T0)/1000; if(t>=3){ a.getFloatTimeDomainData(buf); for(const x of buf){ s+=x*x; n++; } } if(t>12){ clearInterval(iv); res(); } },25); });
   try{ stopGridPlay(true); }catch(e){} return 10*Math.log10(s/n+1e-12); }, son);
  await p.close(); return r; };
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{
  for(const son of ["chaudeE","pad"]){ const avant=await mesure(b,'outils/_ref1751.html',son), apres=await mesure(b,F,son); const d=apres-avant;
    ok(d>1.0 && d<2.0, son+' : nappe +'+d.toFixed(2)+' dB par rapport à la v1751 ('+avant.toFixed(1)+' → '+apres.toFixed(1)+' dB, attendu +1,5)'); }
  const p=await b.newPage({viewport:{width:851,height:393}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; document.documentElement.style.fontSize="130%"; const fam=STYLE_FAMILIES.find(f=>f.id==="funk"); _currentFamily=fam; _selectedGrid=fam.grids[0]; enterPlay(); renderGridChords(_selectedGrid); _activeGrid=_selectedGrid;
   _couchesInit(); window._couchesOuvrir(true); await new Promise(r=>setTimeout(r,200));
   const pan=document.getElementById("couchesPanel"), row=document.getElementById("nappeRacPaysage");
   R.la=!!row; if(!row) return R; R.tete=pan.firstElementChild===row; R.boutons=[...row.querySelectorAll("button")].map(x=>x.textContent).join("|");
   const q=row.getBoundingClientRect(); R.visible=q.width>0 && q.top>=0 && q.bottom<=innerHeight; R.uneLigne=[...row.querySelectorAll("button")].every(x=>Math.abs(x.getBoundingClientRect().top-row.querySelector("button").getBoundingClientRect().top)<2);
   _gridNappeOn=false; row.querySelector('[data-nappe="orgueE"]').click(); R.clic=[_gridNappeOn,_nappeVoixId,[...row.querySelectorAll(".on")].map(x=>x.dataset.nappe).join(), !pan.classList.contains("hidden")];
   const cp=[...pan.querySelectorAll(".cp-ch")].find(x=>/Nappe/.test(x.textContent)); R.coucheNappe=cp?cp.classList.contains("on"):null;
   const g=document.getElementById("nappeRacGrille"); R.portrait=g?[...g.querySelectorAll(".on")].map(x=>x.dataset.nappe).join():"absent";
   R.couleur=getComputedStyle(row.querySelector(".on")).backgroundColor;
   row.querySelector('[data-nappe="orgueE"]').click(); R.eteint=[_gridNappeOn, R.coucheNappe!==null ? cp.classList.contains("on") : null];
   R.badge=/v(?:1[89]\d\d|17(?:5[2-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML); return R; });
  ok(r.la && r.tete, 'raccourci en tête du panneau 🎚 du paysage');
  ok(r.boutons==="Chaude|Cordes|Orgue|Rhodes" && r.visible && r.uneLigne, 'quatre boutons sur une ligne, visibles ('+r.boutons+')');
  ok(r.clic && r.clic.join()==="true,orgueE,orgueE,true" && r.coucheNappe===true, 'toucher Orgue allume la nappe en Orgue, le panneau reste ouvert, « Nappe » s\'allume ('+JSON.stringify(r.clic)+')');
  ok(r.portrait==="orgueE", 'le raccourci du portrait suit ('+r.portrait+')');
  ok(r.couleur==="rgb(245, 197, 24)", 'son allumé en jaune comme les couches ('+r.couleur+')');
  ok(r.eteint && r.eteint.join()==="false,false", 'retoucher éteint la nappe');
  ok(r.badge,'badge ≥ v1752'); ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1752.html'); }catch(e){}
 try{ fs.unlinkSync('outils/_ref1751.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
