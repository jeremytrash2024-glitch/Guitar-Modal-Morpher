// node outils/sonuni1844-test.js <fichier servi> — v1844 : hors des grilles, tous les boutons jouent la guitare de l'outil Arpèges (même échantillon, même force, notes coupées) ; dans une grille, rien ne change ; onglet Manche sans débordement
const { chromium } = require('/opt/npm-tools/node_modules/playwright');const F=process.argv[2]||'essai/complet.html';
const FN=1.7,FA=1.02;   // v1845 : −11 dB
let ko=0;const ok=(n,c,d)=>{ if(!c) ko++; console.log((c?'ok   ':'ROUGE ')+n+(c||d===undefined?'':' → '+JSON.stringify(d).slice(0,420))); };
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); const p=await b.newPage({viewport:{width:360,height:690},hasTouch:true,isMobile:true}), err=[]; p.on('pageerror',e=>err.push(e.message)); p.setDefaultTimeout(4000);
 await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.addStyleTag({content:'html{font-size:20px}'}); await p.waitForTimeout(1800);
 const DEP=await p.evaluate(()=>{ initAudio(); _guitEchPrepare('acier'); window._S=[]; const a=_guitEchJouer; _guitEchJouer=function(id,m,t,ten,v){ _S.push({id,m,t:+(t-audioCtx.currentTime+performance.now()/1000).toFixed(3),ten,v:+(+v).toFixed(2)}); return a.apply(this,arguments); }; return [pentaMapScaleVoice,document.querySelector('[data-pmvoice=scale].active').dataset.voice]; });
 const joue=async(f,ms)=>{ await p.evaluate(()=>{ _S.length=0; }); await p.evaluate(f); await p.waitForTimeout(ms); return p.evaluate(()=>_S.slice()); };
 // une ligne de notes : acier, force commune, et chaque note s'éteint avant la 3e suivante
 const ligne=(n,L,min)=>{ const bad=[]; if(L.length<min) bad.push(['notes',L.length]); L.forEach((x,i)=>{ if(x.id!=='acier'||x.v!==FN) bad.push(x); if(L[i+2]&&x.t+x.ten>L[i+2].t+0.03) bad.push(['déborde',x.ten,L[i+2].t-x.t]); }); ok(n+' : guitare acier, même force, notes nettes ('+L.length+')',!bad.length,bad.slice(0,3)); };
 const bloc=(n,L,min,max)=>ok(n+' : guitare acier, même force, coupé ('+L.length+' notes)',L.length>=min&&L.every(x=>x.id==='acier'&&x.v===FA&&x.ten<=max+.01),L.slice(0,3));
 try{
 ok('Arpège et gammes : la guitare par défaut',DEP.join()==='guitar,guitar',DEP);
 await p.evaluate(()=>{ appState.chain=[{family:'major',idx:4,root:'A'},{family:'melodicMinor',idx:3,root:'A'}]; openPentaMapAtChord('F','maj7'); }); await p.waitForTimeout(300); { const L=await joue(()=>document.getElementById('pgEcoute').click(),3000); ligne('Arpège et gammes ▶',L,5); await p.evaluate(()=>_pentagam.stop()); }
 await p.evaluate(()=>_pentaMapOpenTraining('major',3)); await p.waitForTimeout(700);
 ok('la chaîne affichée suit : Lydien puis Ionien',/^Lydien.*Ionien/.test(await p.evaluate(()=>[...document.querySelectorAll('.chain-chip')].map(e=>e.textContent).join())),await p.evaluate(()=>[...document.querySelectorAll('.chain-chip')].map(e=>e.textContent)));
 for(const tour of ['', 'après une grille électrique, ']){
  if(tour) await p.evaluate(()=>{ _gridGuitarTone='electric'; _gridCrunch=true; });
  ligne(tour+'note touchée sur le manche',await joue(()=>{ const g=document.querySelectorAll('#board g.note-hit')[6]; g.dispatchEvent(new MouseEvent('click',{bubbles:true})); },300),1);
  ligne(tour+'▶ Forme',await joue(()=>document.getElementById('emJouer').click(),3000),9); await p.evaluate(()=>{ if(emJouer.textContent==='■') emJouer.click(); });
  ligne(tour+'Les modes à la suite',await joue(()=>document.querySelector('.em-plus [data-k=suite]').click(),5500),16);
  ligne(tour+'outil Arpèges ▶',await joue(()=>document.getElementById('arpJouer').click(),2500),5); await p.evaluate(()=>{ if(/Arrêter/.test(arpJouer.textContent)) arpJouer.click(); });
  bloc(tour+'carte d’accord',await joue(()=>document.querySelector('.chord-card').click(),300),3,2.4);
  await p.evaluate(()=>chordSoundToggle.click()); bloc(tour+'carte d’accord égrenée',await joue(()=>document.querySelector('.chord-card').click(),300),3,2.4); await p.evaluate(()=>chordSoundToggle.click());
  { const L=await joue(()=>document.querySelector('.prog-play').click(),5200); bloc(tour+'Écouter la suite',L,9,1.5); const D=[...new Set(L.map(x=>Math.round(x.t*2)/2))]; ok(tour+'… un accord se tait avant le suivant',L.every(x=>{ const s=L.find(y=>y.t>x.t+0.8); return !s||x.t+x.ten<=s.t+0.05; }),D); }
  ok(tour+'le réglage de guitare est rendu',await p.evaluate(t=>_gridGuitarTone===(t?'electric':'acoustic'),tour)); }
 await p.evaluate(()=>{ _gridGuitarTone='acoustic'; _gridCrunch=false; });
 // avec l'accompagnement : les forces d'avant
 { await p.evaluate(()=>{ backingOn=true; }); const L=await joue(()=>playSoloTouche(65),200); await p.evaluate(()=>{ backingOn=false; }); ok('avec l’accompagnement : la note touchée garde sa force d’avant',L.length===1&&L[0].v>2&&L[0].v<2.4,L); }
 // écran : rien ne dépasse
 { const R=await p.evaluate(()=>{ const m=[]; for(const e of document.querySelectorAll('#backingBtn,#perfBtn,.prog-play,.chord-card *')){ if(!e.offsetParent||e.closest('svg')) continue; const g=document.createRange(); g.selectNodeContents(e); const a=g.getBoundingClientRect(), k=(e.closest('button,.chord-card')||e).getBoundingClientRect(); if(a.left<k.left-1||a.right>k.right+1||a.bottom>k.bottom+1) m.push(e.textContent.trim().slice(0,30)); } const h=backingBtn.getBoundingClientRect().height; const pp=[...document.querySelectorAll('.prog-card')].map(c=>[...c.querySelectorAll('.prog-play')].map(b=>b.getBoundingClientRect())); return [m,h,pp.every(([a,b])=>Math.abs(a.left-b.left)<1||Math.abs(a.top-b.top)<1)]; }); ok('onglet Manche, texte agrandi : boutons entiers et alignés',!R[0].length&&R[1]<70&&R[2],R); }
 // dans une grille : inchangé
 await p.evaluate(()=>{ showHome(); const f=STYLE_FAMILIES.find(f=>!f.nouveautes&&f.grids.some(g=>g.id==='fus-lumiere-baisse')); document.getElementById('homeStyle').click(); _currentFamily=f; _selectedGrid=f.grids.find(g=>g.id==='fus-lumiere-baisse'); enterPlay(); }); await p.waitForTimeout(500);
 { const L=await joue(()=>playSoloTouche(65),200); ok('dans une grille : le son du Solo, inchangé',L.length===1&&L[0].v!==FN&&L[0].ten>1.2,L); }
 }catch(e){ ok('parcours',false,e.message.split('\n')[0]); }
 ok('aucune erreur',!err.length,err); await b.close(); console.log(ko?ko+' ROUGE':'TOUT VERT'); process.exit(ko?1:0); })();
