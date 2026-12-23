// v1751 — les 4 nappes de Drum vs Party (Nappe chaude, Cordes, Orgue, Rhodes), enregistrées, en tête de la liste ; « Auto » choisit
// parmi les 4 selon la famille ; raccourci à 4 boutons en haut de la carte de la grille.
// node outils/nappes1751-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['if(NAPP_ECH[id]){ if(_nappEchMesure(','if(false){ if(_nappEchMesure('],   // la nappe enregistrée ne joue jamais (le synthé de secours à la place)
             sabotage2:['card.insertBefore(_nappeRaccourci({id:"nappeRacGrille"}), card.firstChild);',''] };      // plus de raccourci
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1751.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1751.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={};
   R.liste=(typeof NAPPE_VOIX!=="undefined") ? NAPPE_VOIX.map(x=>x[1]) : [];
   R.banques=["NAPP_ECH_CHAUDE","NAPP_ECH_CORDES","NAPP_ECH_ORGUE","NAPP_ECH_RHODES"].map(n=>window[n] ? Object.keys(window[n]).join("-") : "absente");
   const g=id=>STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(x=>x.id===id);
   _nappeVoixId="auto"; const fam=id=>STYLE_FAMILIES.find(f=>f.id===id);
   const ef=(fid,gr)=>{ try{ return _nappeVoixEffective(gr||fam(fid).grids[0], fid); }catch(e){ return "erreur"; } };
   R.auto={funk:ef("funk"), jazz:ef("jazz"), rock:ef("rock"), prog:ef("prog"), cinema:ef("cinema"), classique:ef("classique"), metal:ef("metal"), manouche:ef("manouche"),
           sho:ef("fusion", g("fus-quartes-sowhat")), rhodesGrille:ef("funk", g("fk-tierce-qui-mord"))};
   // une grille jouée nappe seule, en Nappe chaude : la voix enregistrée sonne (4 voix tenues), pas le synthé
   document.documentElement.style.fontSize="130%"; enterApp(); initAudio(); await audioCtx.resume();
   const gr=g("fus-sol-immobile-neosoul"); _currentFamily=fam("fusion"); _loadGridOntoBoard(gr); renderGridChords(gr);
   const row=document.getElementById("nappeRacGrille"); const card=row && row.closest(".prog-card");
   R.rac=row ? {boutons:[...row.querySelectorAll("button")].map(x=>x.textContent), enTete:card && card.firstElementChild===row} : null;
   R.coupe=row ? [...row.querySelectorAll("button")].every(x=>x.scrollWidth<=x.clientWidth+1) : false;
   if(row){ _gridNappeOn=false; row.querySelector('[data-nappe="chaudeE"]').click(); R.clic1=[_gridNappeOn,_nappeVoixId,[...row.querySelectorAll(".on")].map(x=>x.dataset.nappe).join()];
     R.toggle=[...document.querySelectorAll(".grid-toggle")].filter(x=>/^Nappe : /.test(x.textContent)).map(x=>x.textContent).join(" / ");
     row.querySelector('[data-nappe="chaudeE"]').click(); R.clic2=[_gridNappeOn,[...row.querySelectorAll(".on")].length];
     row.querySelector('[data-nappe="chaudeE"]').click(); }
   else { _nappeVoixId="chaudeE"; _gridNappeOn=true; }
   const P=()=>{ _gridGuitarOn=false; _gridBassOn=false; _gridDrumsOn=false; _gridPhraseOn=false; _gridSoloOn=false; _gridNappeOn=true; _gridChoeurOn=false; };
   P(); toggleGridPlay(gr, document.getElementById("gridPlayBtn")||document.createElement("button")); P();
   await new Promise(r=>setTimeout(r,7000));
   R.joue={son:_nappeVoixCourante, voix:(typeof _nappEchTenue!=="undefined" && _nappEchTenue) ? _nappEchTenue.voix.length : 0, boucle:(typeof _nappEchTenue!=="undefined" && _nappEchTenue) ? _nappEchTenue.voix.every(v=>v.src.loop) : false};
   try{ stopGridPlay(true); }catch(e){}
   R.credits=(document.getElementById("homeCredits")||{}).textContent||"";
   R.badge=/v(?:1[89]\d\d|17(?:5[1-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML);
   return R; });
  ok(r.liste.slice(0,5).join("|")==="Auto|Nappe chaude|Cordes|Orgue|Rhodes", 'liste : Auto puis les 4 en tête ('+r.liste.slice(0,5).join(", ")+')');
  ok(["Pad doux","Rhodes (synthé)","Wurli","Orgue Hammond","Pad synth","Piano","Chœur aah","Chœur ooh","Shō"].every(x=>r.liste.includes(x)), 'les anciennes nappes restent ('+r.liste.length+' sons)');
  ok(r.banques.every(x=>x==="43-50-57-64-71"), 'quatre banques de 5 notes ('+r.banques.join(" ; ")+')');
  const A=r.auto, att={funk:"rhodesE",jazz:"rhodesE",rock:"orgueE",prog:"orgueE",cinema:"cordesE",classique:"cordesE",metal:"chaudeE",manouche:"chaudeE",sho:"sho",rhodesGrille:"rhodesE"};
  ok(Object.keys(att).every(k=>A[k]===att[k]), 'Auto parmi les 4 : '+JSON.stringify(A));
  ok(r.rac && r.rac.boutons.join("|")==="Chaude|Cordes|Orgue|Rhodes" && r.rac.enTete, 'raccourci en haut de la carte de la grille ('+JSON.stringify(r.rac)+')');
  ok(r.coupe, 'texte des boutons entier à 130 %');
  ok(r.clic1 && r.clic1.join()==="true,chaudeE,chaudeE" && r.toggle && !/Nappe : (non|OFF)/.test(r.toggle), 'toucher Chaude allume la nappe en Nappe chaude ('+JSON.stringify(r.clic1)+', '+r.toggle+')');
  ok(r.clic2 && r.clic2.join()==="false,0", 'retoucher le son allumé éteint la nappe');
  ok(r.joue.son==="chaudeE" && r.joue.voix===4 && r.joue.boucle, 'en lecture, la Nappe chaude enregistrée sonne, bouclée ('+JSON.stringify(r.joue)+')');
  ok(/nappes/.test(r.credits) && /Drum vs Party/.test(r.credits), 'crédits : nappes de Drum vs Party');
  ok(r.badge, 'badge ≥ v1751');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1751.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
