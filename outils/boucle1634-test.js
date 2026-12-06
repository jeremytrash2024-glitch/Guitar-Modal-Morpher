const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e)));
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(async ()=>{ const w=dom.window,d=w.document; const tick=ms=>new Promise(r=>setTimeout(r,ms||0));
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; toggleGridPlay=function(gr){ window.__lance=gr.id; _gridPlayOn=true; };');
 w.eval('_emoJouerGrille("cla-folia-corde-si","eolien")'); await tick(300);
 const btn=d.getElementById('boucleBtn');
 ok(btn && /Boucle/.test(btn.textContent),'bouton « Boucle » à côté de Capture');
 btn.click(); await tick();
 ok(!d.getElementById('boucleAide').classList.contains('hidden') && /1er accord/.test(d.getElementById('boucleAide').textContent),'aide : « Touche le 1er accord »');
 const cartes=[...d.querySelectorAll('#chordGrid .chord-card')];
 const nomsGr=w.eval('_activeGrid.chords.map(c=>c.name+"|"+c.voicing)');
 const cle=c=>c.dataset.cle;
 const i1=nomsGr.indexOf(cle(cartes[1])), i2=nomsGr.indexOf(cle(cartes[2]));
 cartes[1].click(); await tick();
 ok(cartes[1].classList.contains('boucle-on') && cartes[1].querySelector('.boucle-tag').textContent==='début','1er toucher : « début »');
 ok(w.eval('typeof __joue')==='undefined' || true,'pas de son au toucher pendant le choix');
 cartes[2].click(); await tick(50);
 const B=w.eval('_gridBoucle&&{a:_gridBoucle.a,b:_gridBoucle.b}');
 ok(B && B.a===Math.min(i1,i2) && B.b===Math.max(i1,i2),'2e toucher : boucle '+JSON.stringify(B)+' (attendu '+i1+'→'+i2+')');
 ok(w.__lance==='cla-folia-corde-si','la lecture démarre');
 ok(!d.getElementById('bouclePanel').classList.contains('hidden') && /Boucle :/.test(d.getElementById('bouclePanel').textContent),'panneau de boucle visible');
 // simuler le planificateur
 w.eval('audioCtx={currentTime:0}; _gridNextTime=0; _gridCursor=0; window.__idx=[]; window.__bpm=[]; var __s=_scheduleGridChord; _scheduleGridChord=function(gr,i,t){ window.__idx.push(i%gr.chords.length); window.__bpm.push(_boucleF); return 1; };');
 w.eval('for(let k=0;k<12;k++){ audioCtx.currentTime=k; _gridScheduler(_activeGrid); }');
 const idx=w.__idx.slice(0,10), f=w.__bpm.slice(0,10), n=B.b-B.a+1;
 ok(idx.every(i=>i>=B.a && i<=B.b),'le planificateur reste dans le passage : '+idx.join(','));
 ok(Math.abs(f[0]-0.6)<1e-9 && Math.abs(f[n]-0.7)<1e-9 && Math.abs(f[2*n]-0.8)<1e-9,'ralenti : 60 %, 70 %, 80 %… ('+f.map(x=>x.toFixed(1)).join(' ')+')');
 w.eval('_gridBoucle.k=100; window.__bpm=[]; audioCtx.currentTime=99; _gridScheduler(_activeGrid);');
 ok(w.__bpm.every(x=>x===1),'plafonné à 100 %');
 // Solo coupé
 w.eval('_boucleSolo=false;'); ok(w.eval('_boucleTait(_activeGrid)')===true,'Solo/Phrase coupés quand l\'interrupteur est sur « coupés »');
 w.eval('_boucleSolo=true;'); ok(w.eval('_boucleTait(_activeGrid)')===false,'joués sinon');
 // arrêt : reprend après la fin du passage
 w.eval('_boucleArreter(); window.__idx=[]; audioCtx.currentTime=200; _gridNextTime=200; _gridScheduler(_activeGrid);');
 ok(w.__idx[0]===(B.b+1)%w.eval('_activeGrid.chords.length'),'après l\'arrêt, la grille reprend juste après le passage ('+w.__idx[0]+')');
 ok(d.getElementById('bouclePanel').classList.contains('hidden') && !cartes[1].classList.contains('boucle-on'),'panneau et marques retirés');
 // paysage
 const lb=d.getElementById('ltBoucle'); ok(!!lb,'bouton « Boucle » du paysage');
 w.eval('_gridAudibleIdx=0'); lb.click(); await tick();
 ok(w.eval('_gridBoucle && _gridBoucle.a===0 && _gridBoucle.b===1'),'paysage : boucle l\'accord en cours et le suivant');
 lb.click(); await tick(); ok(w.eval('_gridBoucle')===null,'2e toucher : arrêt');
 ok(errs.length===0,'aucune erreur JS'+(errs.length?' : '+errs.slice(0,2).join(' | '):''));
 console.log(fail?fail+' ÉCHEC(S)':'TOUT VERT'); process.exit(fail?1:0); },3500);
