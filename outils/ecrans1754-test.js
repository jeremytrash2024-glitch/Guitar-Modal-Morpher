// v1754 — raccourci nappe en haut de Couleurs modales, Chord Melody et l'Étude modale ; chaque écran garde son son ;
// rien de choisi = le son d'avant (Pad doux ; guitare dans l'Étude) ; un son choisi fait sonner la nappe enregistrée.
// node outils/ecrans1754-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['playMidiNotes(voicingToMidi(v,tun),"block",_voixEcran("ep","guitar"))','playMidiNotes(voicingToMidi(v,tun),"block","guitar")'],
             sabotage3:['function _nappeRacEcran(k, defNom, domId, titre, apres){\n  const row=_nappeRaccourci({id:domId, apres,','function _nappeRacEcran(k, defNom, domId, titre, apres){\n  const row=_nappeRaccourci({id:domId,'],
             sabotage2:['function _voixEcran(k, def){ const id=_ecranNappe[k];','function _voixEcran(k, def){ const id=_ecranNappe["mc"];'] };   // un seul choix pour tous les écrans
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1754.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1754.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async()=>{ const R={}; try{ localStorage.removeItem("gmmEcranNappe"); }catch(e){} if(typeof _ecranNappe!=="undefined") for(const k in _ecranNappe) delete _ecranNappe[k];
   document.documentElement.style.fontSize="130%"; initAudio(); await audioCtx.resume();
   // on espionne les voix demandées
   const vus=[]; const pm=window.playMidiNotes; window.playMidiNotes=function(m,mode,voice,...x){ vus.push(voice); return pm.call(this,m,mode,voice,...x); };
   const ids=["nappeRacCouleurs","nappeRacChordMelody"]; R.rangs=ids.map(id=>{ const e=document.getElementById(id); return e ? [...e.querySelectorAll("button")].map(x=>x.textContent).join("|")+" / "+e.querySelector(".nappe-rac-lb").textContent : null; });
   const mcP=document.getElementById("modalColorPanel"), r1=document.getElementById("nappeRacCouleurs"); R.mcHaut=!!(r1 && mcP.firstElementChild===r1);
   const cmP=document.getElementById("chordMelodyPanel"), r2=document.getElementById("nappeRacChordMelody"); R.cmHaut=!!(r2 && r2.previousElementSibling===cmP.querySelector(".home-sub"));
   // Couleurs modales : par défaut Pad doux, puis Cordes
   R.mcDef=(typeof _voixEcran==="function") ? _voixEcran("mc","pad") : "?";
   // au toucher, Couleurs modales rejoue le dernier accord dans le nouveau son
   if(typeof _mcJouerAccord==="function") _mcJouerAccord([45,52,55,60,64],"block",_voixEcran("mc","pad"),1);
   vus.length=0; if(r1){ r1.querySelector('[data-nappe="cordesE"]').click(); } await new Promise(r=>setTimeout(r,300)); R.rejoue=vus.slice();
   R.mc=(typeof _voixEcran==="function") ? _voixEcran("mc","pad") : "?"; R.cm=(typeof _voixEcran==="function") ? _voixEcran("cm","pad") : "?"; R.ep=(typeof _voixEcran==="function") ? _voixEcran("ep","guitar") : "?";
   R.mcLb=r1 ? r1.querySelector(".nappe-rac-lb").textContent+" ["+[...r1.querySelectorAll(".on")].map(x=>x.dataset.nappe).join()+"]" : null;
   // Étude modale : ouvrir le parcours, choisir l'Orgue, toucher un accord révélateur
   try{ document.getElementById("homeStudy").click(); }catch(e){} await new Promise(r=>setTimeout(r,800));
   const r3=document.getElementById("nappeRacEtude"); R.epLa=!!r3; R.epHaut=!!(r3 && r3.previousElementSibling && r3.previousElementSibling.classList.contains("ep-titre") && r3.closest("#epC3"));
   R.epLb0=r3 ? r3.querySelector(".nappe-rac-lb").textContent : null;
   let acc=document.querySelector("#epAccordsBox .ep-accord");
   if(!acc){ const v=[...document.querySelectorAll("#epVoir button")]; if(v[0]) v[0].click(); await new Promise(r=>setTimeout(r,300)); acc=document.querySelector("#epAccordsBox .ep-accord"); }
   R.acc=!!acc; vus.length=0; if(acc) acc.click(); R.vuGuitare=vus.slice();
   if(r3) r3.querySelector('[data-nappe="orgueE"]').click(); await new Promise(r=>setTimeout(r,400));
   vus.length=0; if(acc) acc.click(); R.vuOrgue=vus.slice();
   R.lecture=(typeof _nappEch!=="undefined" && _nappEch.orgueE && _nappEch.orgueE.fini) ? "décodé" : "non";
   if(r3) r3.querySelector('[data-nappe="orgueE"]').click(); vus.length=0; if(acc) acc.click(); R.vuRetour=vus.slice();
   R.garde=localStorage.getItem("gmmEcranNappe");
   R.badge=/v(?:1[89]\d\d|17(?:5[4-9]|[6-9]\d)) · /.test(document.documentElement.innerHTML); window.playMidiNotes=pm; return R; });
  ok(r.rangs.every(x=>x && x.startsWith("Chaude|Cordes|Orgue|Rhodes")), 'raccourcis Couleurs modales et Chord Melody ('+r.rangs.join(" ; ")+')');
  ok(r.mcHaut && r.cmHaut, 'en haut des deux écrans (Chord Melody : sous le titre)');
  ok(r.mcDef==="pad", 'rien de choisi : Couleurs modales reste au Pad doux');
  ok(r.mc==="cordesE" && r.cm==="pad" && r.ep==="guitar", 'chaque écran son son : Couleurs '+r.mc+', Chord Melody '+r.cm+', Étude '+r.ep);
  ok((r.rejoue||[]).join()==="cordesE", 'Couleurs modales : toucher Cordes rejoue l\'accord en Cordes ('+r.rejoue+')');
  ok(/^🎹 Nappe/.test(r.mcLb||"") && /\[cordesE\]/.test(r.mcLb), 'Couleurs modales : Cordes allumé ('+r.mcLb+')');
  ok(r.epLa && r.epHaut && /Accords : guitare/.test(r.epLb0||""), 'Étude : raccourci en haut de l\'étape 3 ('+r.epLb0+')');
  ok(r.acc && r.vuGuitare.join()==="guitar", 'Étude, rien de choisi : l\'accord sonne à la guitare ('+r.vuGuitare+')');
  ok(r.vuOrgue.join()==="orgueE" && r.lecture==="décodé", 'Étude, Orgue choisi : l\'accord sonne à l\'orgue enregistré ('+r.vuOrgue+', '+r.lecture+')');
  ok(r.vuRetour.join()==="guitar", 'retoucher Orgue : retour à la guitare');
  ok(/"mc":"cordesE"/.test(r.garde||""), 'gardé sur le téléphone ('+r.garde+')');
  ok(r.badge,'badge ≥ v1754'); ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1754.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
