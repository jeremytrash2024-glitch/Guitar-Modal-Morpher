// node outils/couche1841-test.js <fichier html servi, ex. essai/complet.html> — v1841 : couché, Rafales (manche à gauche, réglages à droite) et les boutons de la grille seulement sur la grille
const { chromium } = require('/opt/npm-tools/node_modules/playwright');const F=process.argv[2]||'essai/complet.html';
let ko=0;const ok=(n,c,d)=>{ if(!c) ko++; console.log((c?'ok   ':'ROUGE ')+n+(c||d===undefined?'':' → '+JSON.stringify(d))); };
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
for(const [W,H,enc,gros] of [[804,321,45,1],[800,330,0,0],[667,320,0,1]]){ const t=`${W}×${H}${enc?' encoche':''} : `;
 const p=await b.newPage({viewport:{width:W,height:H},hasTouch:true,isMobile:true}); const err=[]; p.on('pageerror',e=>err.push(e.message)); p.setDefaultTimeout(4000);
 const c=await p.context().newCDPSession(p); if(enc) await c.send('Emulation.setSafeAreaInsetsOverride',{insets:{left:enc,right:0,top:0,bottom:0}});
 await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); if(gros) await p.addStyleTag({content:'html{font-size:20px}'}); await p.waitForTimeout(1800);
 // ce qui se voit vraiment et se touche : [x,y,w,h, touchable au centre]
 const z=(...s)=>p.evaluate(s=>Object.fromEntries(s.map(q=>{ const e=document.querySelector(q); if(!e) return [q,null]; const r=e.getBoundingClientRect(), x=r.x+r.width/2, y=r.y+r.height/2, h=r.width&&document.elementFromPoint(x,y); return [q,r.width?{x:r.x,y:r.y,r:r.right,b:r.bottom,w:r.width,h:r.height,t:!!h&&(h===e||e.contains(h))}:null]; })),s);
 const COTE=['#rfGo','#rfTm','#rfTp','#rfPosM','#rfPosP','#rfSens','#rfRegl','#rfAide','#rfPaliers button:nth-child(1)','#rfPaliers button:nth-child(3)'];
 const rafales=async n=>{ const o=await z(...COTE,'#rfManche svg','#rfRafale .rf-nom'), mal=COTE.filter(k=>!o[k]||!o[k].t||o[k].x<enc||o[k].r>W||o[k].b>H||o[k].h<34);
   ok(t+n+' : tous les réglages visibles et touchables',!mal.length,mal.map(k=>[k,o[k]]));
   const cache=await z('#rfTon','#rfClic','#rfModes button','#rfMat button'); ok(t+n+' : le reste rangé derrière Réglages',!Object.values(cache).some(Boolean),cache);
   const m=o['#rfManche svg']; ok(t+n+' : le manche prend la gauche, sans passer sous la colonne',m&&m.w>(W-enc)*.6-20&&m.x>=enc&&m.b<=H&&m.r<=o['#rfTm'].x,[m,o['#rfTm']]);
   const L=await p.evaluate(()=>{ const c=[...document.querySelectorAll('#rfManche circle.rf-pt')].map(e=>e.getBoundingClientRect()); return [Math.min(...c.map(r=>r.width)),Math.min(...c.map(r=>r.left)),Math.max(...c.map(r=>r.right))]; });
   ok(t+n+' : pastilles d’au moins 22 px',L[0]>=22,L);
   ok(t+n+' : le nom du mode en haut',o['#rfRafale .rf-nom']&&o['#rfRafale .rf-nom'].y>=0&&o['#rfRafale .rf-nom'].h>=26,o['#rfRafale .rf-nom']); };
 await p.evaluate(()=>_raf.ouvrir()); await p.waitForTimeout(300); await rafales('carte de l’accueil');
 { const r=await z('#rfBackBtn'); ok(t+'accueil : ← là',r['#rfBackBtn']&&r['#rfBackBtn'].t&&r['#rfBackBtn'].x>=enc,r); await p.evaluate(()=>document.getElementById('rfBackBtn').click()); await p.waitForTimeout(250); ok(t+'← rend l’accueil',await p.evaluate(()=>!document.body.classList.contains('rafales')&&document.getElementById('rfPanel').classList.contains('hidden'))); }
 await p.evaluate(()=>{const f=STYLE_FAMILIES.find(f=>!f.nouveautes&&f.grids.some(g=>g.id==='fus-lumiere-baisse'));document.getElementById('homeStyle').click();_currentFamily=f;_selectedGrid=f.grids.find(g=>g.id==='fus-lumiere-baisse');enterPlay()}); await p.waitForTimeout(400);
 const GR=['#ltPlay','#ltStop','#ltPrev','#ltNext','#ltArp','#ltBoucle','#ltLecon','#gammePrec','#gammeSuiv','#npsVueL'];
 { const o=await z('#ltPlay','#ltStop','#gammePrec','#gammeSuiv'); ok(t+'sur la grille : ses boutons toujours là',Object.values(o).every(Boolean),o); }
 const T=x=>p.evaluate(x=>document.querySelector('#tabBar .tab-btn[data-target="'+x+'"]').click(),x);
 const propre=async(n,sel,barre)=>{ await p.waitForTimeout(250); const o=await z(...GR); ok(t+n+' : plus de bouton de la grille',!Object.values(o).some(Boolean),Object.keys(o).filter(k=>o[k]));
   const q=await z('#appBackBtn','#landBarBtn',sel,...(barre?[barre]:[])); ok(t+n+' : ← et ☰ touchables, hors encoche',q['#appBackBtn']&&q['#appBackBtn'].t&&q['#appBackBtn'].x>=enc&&q['#landBarBtn']&&q['#landBarBtn'].t,q);
   ok(t+n+' : contenu élargi, hors encoche',q[sel]&&q[sel].w>=Math.min(690,W-enc-60)&&q[sel].x>=enc&&q[sel].r<=W,q[sel]);
   if(barre) ok(t+n+' : barre d’outils en haut',q[barre]&&q[barre].b<=40&&q[barre].x>=q['#appBackBtn'].r-1&&q[barre].r<=q['#landBarBtn'].x+1,q[barre]); };
 await T('entrainement'); for(const [i,n] of [['accMemOreille','Oreille'],['accNps','Positions'],['accStudies','Études'],['accQuiz','Quiz']]){ await p.evaluate(i=>_entrain.choisir(i),i); await propre(n,'#'+i,'#entBarre'); }
 await T('rythme'); for(const v of ['choisir','dessiner','guitare']){ await p.evaluate(v=>_rythme.aller(v),v); await propre('Rythme/'+v,'#ryJeu','#ryBarre'); }
 await T('theorie'); await propre('Théorie','#accModal'); await T('finders'); await propre('Chercher','#accFinders','#chOnglets');
 // Rafales dans l'onglet
 await T('entrainement'); await p.evaluate(()=>_entrain.choisir('accRafales')); await p.waitForTimeout(400); await rafales('onglet');
 { const o=await z(...GR,'#appBackBtn'); ok(t+'onglet Rafales : ← seule en haut à gauche',o['#appBackBtn']&&o['#appBackBtn'].t&&!GR.some(k=>o[k]),o); }
 try{
 { const a=await p.textContent('#rfTempo'); await p.click('#rfTp'); ok(t+'+ change le tempo',await p.textContent('#rfTempo')!==a); const q=await p.innerHTML('#rfManche'); await p.click('#rfPaliers button:nth-child(3)'); ok(t+'7 notes : le manche change',await p.innerHTML('#rfManche')!==q); }
 await p.click('#rfRegl'); { const o=await z('#rfTon','#rfModes button:nth-child(5)','#rfGo','#rfClic','#rfRegl'); ok(t+'Réglages : tonique, modes, clic, ▶',Object.values(o).every(x=>x&&x.t&&x.b<=H),o); }
 await p.click('#rfModes button:nth-child(4)'); ok(t+'lydien : le titre suit',/lydien/.test(await p.textContent('#rfRafale'))); await p.evaluate(()=>document.querySelector('#rfMat [data-x="7e"]').scrollIntoView()); await p.click('#rfMat [data-x="7e"]'); ok(t+'arpège choisi depuis Réglages',/arpège/.test(await p.textContent('#rfRafale')));
 await p.click('#rfRegl'); ok(t+'Fini : on retrouve le tempo',!!(await z('#rfTempo'))['#rfTempo']);
 await p.click('#rfAide'); { const r=await p.evaluate(()=>[...document.querySelectorAll('#rfPanel .rf-p')].map(e=>{const r=e.getBoundingClientRect();return [r.y,r.bottom]})); ok(t+'? : les deux textes sans chevauchement',r.length===2&&r[0][1]<=r[1][0]+1&&r[1][0]>r[0][0]&&r[1][1]<=H,r); } await p.click('#rfAide');
 await p.click('#rfGo'); await p.waitForTimeout(300); ok(t+'▶ joue la rafale',/Stop/.test(await p.textContent('#rfGo'))); await p.click('#rfGo');
 // la grille joue encore
 await p.evaluate(()=>document.getElementById('globalPauseBtn').click()); await p.waitForTimeout(700); { const o=await z('#ltPlay','#rfRafale .rf-nom'), k=o['#ltPlay'], n=o['#rfRafale .rf-nom']; ok(t+'la grille joue : ⏸ reste, sans couvrir le nom',k&&k.t&&n&&(k.r<=n.x||k.b<=n.y),o); }
 await p.evaluate(()=>_entrain.choisir('accNps')); await p.waitForTimeout(250); { const o=await z('#ltPlay','#entBarre','#landBarBtn'); ok(t+'idem en Positions, à côté de ☰',o['#ltPlay']&&o['#ltPlay'].t&&o['#ltPlay'].b<=42&&o['#entBarre'].r<=o['#ltPlay'].x+1&&o['#ltPlay'].r<=o['#landBarBtn'].x+1,o); }
 await p.click('#ltPlay'); await p.waitForTimeout(400); ok(t+'⏸ arrête la grille et s’en va',await p.evaluate(()=>!_gridPlayOn)&&!(await z('#ltPlay'))['#ltPlay']);
 await p.evaluate(()=>_entrain.choisir('accRafales')); await p.waitForTimeout(250); await p.click('#rfMenu'); await p.waitForTimeout(150);
 { const o=await z('#entBarre button:nth-child(1)','#entBarre button:nth-child(6)','#appBackBtn','#landBarBtn'); ok(t+'menu ⚡ Rafales ▾ : tous les outils, ← et ☰',Object.values(o).every(x=>x&&x.t),o); }
 await p.click('#landBarBtn'); await p.waitForTimeout(150); { const o=await z('#tabBar .tab-btn[data-target="rythme"]'); ok(t+'☰ : les onglets par-dessus',Object.values(o)[0]&&Object.values(o)[0].t,o); } await p.click('#landBarBtn');
 await p.click('#entBarre button[data-id=accQuiz]'); await p.waitForTimeout(200); ok(t+'un outil choisi : on y est',await p.evaluate(()=>!document.body.classList.contains('rafales')&&!document.body.classList.contains('ent-menu')&&!document.getElementById('accQuiz').classList.contains('ent-off')));
 // debout : rien n'a bougé
 await p.evaluate(()=>_entrain.choisir('accRafales')); if(enc) await c.send('Emulation.setSafeAreaInsetsOverride',{insets:{left:0,right:0,top:0,bottom:0}}); await p.setViewportSize({width:H,height:W}); await p.waitForTimeout(400);
 { const o=await z('#rfRegl','#rfMenu','#rfTon','#entBarre'); const v=await p.evaluate(()=>[getComputedStyle(document.getElementById('rfPanel')).position,document.querySelector('#rfManche svg').getAttribute('viewBox'),document.documentElement.scrollWidth]); ok(t+'debout : l’onglet d’avant',!o['#rfRegl']&&!o['#rfMenu']&&o['#rfTon']&&o['#entBarre']&&v[0]!=='fixed'&&v[2]<=H+1,[o,v]); }
 await p.setViewportSize({width:W,height:H}); await p.waitForTimeout(400); { const o=await z('#rfManche svg','#rfTm'); ok(t+'recouché : le manche reprend sa place',o['#rfManche svg']&&o['#rfManche svg'].w>(W-enc)*.6-60&&!!o['#rfTm'],o); }
 }catch(e){ ok(t+'parcours',false,e.message.split('\n')[0]); }
 try{ // depuis le parcours de l'Étude
 await p.evaluate(()=>{showHome();document.getElementById('homeStudy').click()}); await p.waitForTimeout(300); await p.evaluate(()=>_etudeParcours.sousVue('entrainement',['accRafales'])); await p.waitForTimeout(400); { const o=await z('#etudeRetour','#rfGo','#rfRafale .rf-nom'), e=o['#etudeRetour']; ok(t+'depuis le parcours : ← visible, sans couvrir le nom',e&&e.t&&e.w<50&&e.r<=o['#rfRafale .rf-nom'].x&&o['#rfGo'].t,o); } await p.click('#etudeRetour'); await p.waitForTimeout(300); ok(t+'← ramène au parcours',await p.evaluate(()=>!document.body.classList.contains('rafales')&&!document.body.classList.contains('etude-sousvue')),await p.evaluate(()=>document.body.className));
 }catch(e){ ok(t+'retour au parcours',false,e.message.split('\n')[0]); }
 ok(t+'aucune erreur',!err.length,err); await p.close(); }
await b.close(); console.log(ko?ko+' ROUGE':'TOUT VERT'); process.exit(ko?1:0); })();
