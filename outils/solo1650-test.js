// v1650 — une note touchée sur le manche sonne comme le Solo de la grille (guitare enregistrée), plus le petit piano calculé.
// Servir la racine en http://127.0.0.1:8766/ puis node outils/solo1650-test.js essai/
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const U=process.argv[2]||'essai/'; let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
  const p=await b.newPage({viewport:{width:412,height:915},isMobile:true,hasTouch:true}); const err=[]; p.on('pageerror',e=>err.push(String(e)));
  await p.goto('http://127.0.0.1:8766/'+U,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2000);
  await p.evaluate(()=>{ window.__j=[]; const pg=playGuitarMidi, pp=playPianoNote, ge=_guitEchJouer;
    window.playGuitarMidi=function(m,d,r,v){ __j.push({f:'guitare',ton:_gridGuitarTone,sat:_gridCrunch,ped:_pedSource}); return pg.apply(this,arguments); };
    window.playPianoNote=function(){ __j.push({f:'piano'}); return pp.apply(this,arguments); };
    window._guitEchJouer=function(id){ __j.push({f:'ech',id}); return ge.apply(this,arguments); }; });
  const toucher=(sel='#board g')=>p.evaluate(async(sel)=>{ __j=[]; const avant={ton:_gridGuitarTone,sat:_gridCrunch};
    const d=[...document.querySelectorAll(sel)].find(e=>e.querySelector('circle') && e.querySelector('text') || e.style.cursor==='pointer'); if(!d) return {aucun:true};
    d.dispatchEvent(new MouseEvent('click',{bubbles:true})); await new Promise(r=>setTimeout(r,400));
    return {j:__j, remis:_gridGuitarTone===avant.ton && _gridCrunch===avant.sat, soloTon:_soloTon()}; },sel);
  // 1. sans grille
  let r=await toucher();
  ok(r.j && r.j.some(x=>x.f==='guitare') && !r.j.some(x=>x.f==='piano'),'sans grille : guitare, plus de piano calculé '+JSON.stringify(r.j||r));
  ok(r.j && r.j.find(x=>x.f==='guitare').ton===r.soloTon && r.remis,'sans grille : la guitare du Solo ('+r.soloTon+'), réglages remis ensuite');
  // 2. grille au Solo en électrique claire
  const grille=async id=>{ await p.evaluate(async id=>{ _emoJouerGrille(id); await new Promise(r=>setTimeout(r,1500)); stopGridPlay(); },id); await p.waitForTimeout(400); };
  await grille('jz-basse-marche'); r=await toucher(); const g=(r.j||[]).find(x=>x.f==='guitare')||{};
  ok(g.ton==='electric' && g.sat===false && g.ped==='solo','« L\'arpège qui marche » : électrique claire, comme son Solo '+JSON.stringify(g));
  ok((r.j||[]).some(x=>x.f==='ech' && x.id==='claire'),'… et c\'est le son enregistré (banque « claire »)');
  // 3. grille au Solo saturé
  await grille('rock-cinq-boites-la'); r=await toucher(); const s=(r.j||[]).find(x=>x.f==='guitare')||{};
  ok(s.sat===true && s.ton===r.soloTon,'grille rock : guitare saturée, comme son Solo '+JSON.stringify(s));
  ok(r.remis,'la rythmique de la grille retrouve son propre son après le toucher');
  // 4. les petits manches (arpèges 3nps…) aussi
  r=await toucher('#npsSingle circle'); ok(r.j && r.j.some(x=>x.f==='guitare') && !r.j.some(x=>x.f==='piano'),'petit manche des arpèges : même son '+JSON.stringify((r.j||[]).slice(0,1)));
  const pl=await p.evaluate(()=>{ let n=0; const pp=playPluck; window.playPluck=function(){ n++; return pp.apply(this,arguments); }; const d=[...document.querySelectorAll('#board g')].find(e=>e.querySelector('circle')&&e.querySelector('text')); d.dispatchEvent(new MouseEvent('click',{bubbles:true})); window.playPluck=pp; return n; });
  ok(pl===0,'grand manche : plus de synthé playPluck au toucher ('+pl+')');
  // 5. v1652 : ▶ Gamme, quiz et note tenue jouent aussi la guitare
  const g2=await p.evaluate(async()=>{ __j=[]; const mo=modeOf(appState.target); playScaleUp(mo); await new Promise(r=>setTimeout(r,4800)); const gam=__j.filter(x=>x.f==='guitare').length, att=mo.formula.length+1;
    __j=[]; playPluck(60); await new Promise(r=>setTimeout(r,300)); const qz=__j.filter(x=>x.f==='guitare').length;
    __j=[]; sustainOn=true; const d=[...document.querySelectorAll('#board g')].find(e=>e.querySelector('circle')&&e.querySelector('text')); d.dispatchEvent(new MouseEvent('click',{bubbles:true})); await new Promise(r=>setTimeout(r,300));
    const ten=__j.filter(x=>x.f==='guitare').length; d.dispatchEvent(new MouseEvent('click',{bubbles:true})); const vide=sustainedNotes.size===0; sustainOn=false; return {gam,att,qz,ten,vide}; });
  ok(g2.gam===g2.att,'▶ Gamme : toutes les notes à la guitare ('+g2.gam+'/'+g2.att+')');
  ok(g2.qz===1,'quiz et notes seules : guitare');
  ok(g2.ten===1 && g2.vide,'note tenue : guitare, et un 2e toucher la libère');
  // 6. bouton ▶ Jouer de l'arpège 3nps (suit le son du manche)
  ok(await p.evaluate(()=>fretboardVoice==='solo'),'le son des notes du manche est réglé sur « solo »');
  ok(!err.length,'aucune erreur JS '+err.slice(0,2));
  await b.close(); console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0); })();
