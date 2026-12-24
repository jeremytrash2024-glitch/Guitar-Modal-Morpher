// node outils/retour1845-test.js <fichier servi> — v1845 : quatre sens (Rafales, Arpège et gammes), arpèges en croches, force baissée, ← vers l'écran d'avant
const { chromium } = require('/opt/npm-tools/node_modules/playwright');const F=process.argv[2]||'essai/complet.html';
let ko=0;const ok=(n,c,d)=>{ if(!c) ko++; console.log((c?'ok   ':'ROUGE ')+n+(c||d===undefined?'':' → '+JSON.stringify(d).slice(0,420))); };
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
for(const [W,H,enc] of [[804,321,45],[804,264,45],[360,690,0]]){ const t=`${W}×${H} : `, L=W>H, p=await b.newPage({viewport:{width:W,height:H},hasTouch:true,isMobile:true}), err=[]; p.on('pageerror',e=>err.push(e.message)); p.setDefaultTimeout(3500);
 const c=await p.context().newCDPSession(p); if(enc) await c.send('Emulation.setSafeAreaInsetsOverride',{insets:{left:enc,right:0,top:0,bottom:0}});
 await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.addStyleTag({content:'html{font-size:20px}'}); await p.waitForTimeout(1800);
 const att=ms=>p.waitForTimeout(ms||250), lu=()=>p.evaluate(()=>{ const vis=['pentaMapPanel','modalColorPanel','rfPanel'].find(i=>{ const e=document.getElementById(i); return !document.body.classList.contains('in-app')&&!e.classList.contains('hidden')&&!e.classList.contains('rf-onglet'); }); if(!document.body.classList.contains('in-app')) return vis||'accueil'; const a=document.querySelector('#tabBar .tab-btn.active').dataset.target; return a+(a==='entrainement'?'/'+[...document.querySelectorAll('.acc[data-tab=entrainement]')].find(e=>!e.classList.contains('ent-off')).id:''); });
 const suis=async(n,v)=>{ const x=await lu(); ok(t+n,x===v,x); };
 try{
 // les quatre sens
 await p.evaluate(()=>{ initAudio(); _raf.ouvrir(); document.querySelector('#rfMat [data-x="7e"]').click(); }); await att();
 const notes=()=>p.textContent('#rfRafale .rf-notes'), S=[]; for(let i=0;i<4;i++){ S.push([await p.textContent('#rfSens'),await notes()]); await p.click('#rfSens'); }
 ok(t+'Rafales, arpège de La m7, 3 notes : ↗ ↘ ↗↘ 1324',JSON.stringify(S)===JSON.stringify([['↗ Monte','La Mi Sol → Do'],['↘ Descend','Sol Mi Do → Sol'],['↗↘ Aller-retour','La Mi Sol Mi → La'],['1·3·2·4','La Sol Mi → Do']]),S);
 ok(t+'… et on retombe sur ↗',await p.textContent('#rfSens')==='↗ Monte');
 { const R=await p.evaluate(()=>{ const R=_raf.etat, mal=[]; for(const m of ['gamme','triade','7e']) for(const pal of [1,2,3]) for(let pos=0;pos<7;pos++) for(const [j,s] of [['m',1],['d',-1],['md',1],['s1324',1]]){ const C=_raf.calendrier({matiere:m,palier:pal,pos,jeu:j,sens:s,tempo:80}), N=C.notes, pt=m==='gamme'?.1875:.375; if(N.some(x=>!(x.midi>30))||Math.abs(N[1].t-N[0].t-pt)>1e-6||N[N.length-1].t+N[N.length-1].d>C.cycle-60/80*4+1e-6) mal.push([m,pal,pos,j]); if(j==='md'&&N[0].midi!==N[N.length-1].midi) mal.push(['retour',m,pal]); if(j==='m'&&pal<3&&N.some((x,i)=>i&&x.midi<=N[i-1].midi)) mal.push(['monte',m,pal]); } return mal; }); ok(t+'252 rafales : arpège en croches, gamme en doubles, l’arrivée tient dans la mesure',!R.length,R.slice(0,4)); }
 { const V=await p.evaluate(async()=>{ const S=[], a=_guitEchJouer; _guitEchPrepare('acier'); _guitEchJouer=function(id,m,x,d,v){ S.push(+(+v).toFixed(2)); return a.apply(this,arguments); }; rfGo.click(); await new Promise(r=>setTimeout(r,300)); rfGo.click(); _guitEchJouer=a; return S; }); ok(t+'Rafales : la guitare de l’outil Arpèges, à la force commune',V.length>=3&&V.every(v=>v===1.7),V); }
 { const o=await p.evaluate(()=>{ const b=rfSens, out=[]; for(let i=0;i<4;i++){ if(b.scrollWidth>b.clientWidth+1||b.scrollHeight>b.clientHeight+1) out.push(b.textContent); b.click(); } return out; }); ok(t+'le bouton du sens ne déborde pas',!o.length,o); }
 await p.click('#rfBackBtn');
 // les grilles gardent leur sens ±1
 ok(t+'grilles : ↘ donne −1, les autres +1',await p.evaluate(()=>{ const q=[]; for(let i=0;i<4;i++){ q.push(_raf.etat.sens); rfSens.click(); } return q.join(); })==='1,-1,1,1');
 // Arpège et gammes
 await p.evaluate(()=>openPentaMapAtChord('F','maj7')); await att(); { const Q=[]; for(let i=0;i<4;i++){ Q.push([await p.textContent('#pgSens'),await p.evaluate(()=>_pentagam.suite())]); await p.click('#pgSens'); } const [m,d,a,z]=Q.map(x=>x[1]), mont=x=>x.every((v,i)=>!i||v>x[i-1]);
  ok(t+'Arpège et gammes : ↗ ↘ ↗↘ 1324',Q.map(x=>x[0]).join('|')==='↗|↘|↗↘|1324'&&mont(m)&&JSON.stringify([...m].reverse())===JSON.stringify(d)&&JSON.stringify(a)===JSON.stringify([...m,...d.slice(1)])&&z[0]===m[0]&&z[1]===m[2]&&z[2]===m[1]&&z[3]===m[3]&&z[z.length-1]===m[m.length-1],Q); }
 { const T=await p.evaluate(async()=>{ const T=[], a=_guitareNette; _guitareNette=function(m){ T.push(performance.now()); return a.apply(this,arguments); }; pgEcoute.click(); await new Promise(r=>setTimeout(r,2000)); _pentagam.stop(); _guitareNette=a; return T.map((x,i)=>i?x-T[i-1]:0).slice(1); }); ok(t+'… arpège à une note toutes les 0,5 s',T.length>=1&&T.every(x=>Math.abs(x-500)<70),T); }
 // ← : Arpège et gammes → Étude → Entraîn. → Rafales → menu
 const etu=async()=>{ if(L){ await p.click('#pgGear'); await p.click('#pgRegl .pg-etude2'); } else await p.click('#pgEtude'); await att(400); };
 const tab=async x=>{ if(L){ if(await p.evaluate(()=>document.body.classList.contains('rafales'))) await p.click('#rfMenu'); await p.click('#landBarBtn'); } await p.click('#tabBar .tab-btn[data-target="'+x+'"]'); await att(); if(L) await p.evaluate(()=>document.body.classList.remove('land-bar','ent-menu')); await att(100); };
 const ret=async()=>{ await p.click('#appBackBtn'); await att(); };
 await etu(); await suis('Étude ouverte','manche'); await tab('entrainement'); const o1=await lu(); await p.evaluate(()=>0);
 if(o1!=='entrainement/accRafales'){ await p.click('#entBarre button[data-id=accRafales]'); await att(); } await suis('Rafales','entrainement/accRafales');
 if(L){ await p.click('#rfMenu'); await att(100); await ret(); ok(t+'menu ouvert, ← le referme, on reste sur Rafales',await lu()==='entrainement/accRafales'&&await p.evaluate(()=>!document.body.classList.contains('ent-menu'))); await p.click('#rfMenu'); await att(100); }
 await p.click('#entBarre button[data-id=accNps]'); await att(); await suis('Positions','entrainement/accNps'); await ret(); await suis('← : Rafales','entrainement/accRafales'); await ret(); if(o1!=='entrainement/accRafales') await ret(); await suis('← : la page d’avant (Manche)','manche'); await ret(); await suis('← : Arpège et gammes','pentaMapPanel');
 ok(t+'… sur le même accord',await p.evaluate(()=>pgAccord.value==='maj7'&&_pentaMapRoot==='F'&&!!document.querySelector('#pgManche svg')&&!document.body.classList.contains('home-open')===false)); await p.click('#pentaMapBackBtn'); await att();
 // depuis une grille
 await p.evaluate(()=>{ showHome(); modalColorPanel.classList.add('hidden'); const f=STYLE_FAMILIES.find(f=>!f.nouveautes&&f.grids.some(g=>g.id==='fus-lumiere-baisse')); homeStyle.click(); _currentFamily=f; _selectedGrid=f.grids.find(g=>g.id==='fus-lumiere-baisse'); enterPlay(); }); await att(500);
 await tab('rythme'); await tab('theorie'); await suis('grille → Rythme → Théorie','theorie'); await ret(); await suis('← : Rythme','rythme'); await ret(); await suis('← : la grille','manche'); ok(t+'la grille est toujours là',await p.evaluate(()=>_activeGrid&&_activeGrid.id==='fus-lumiere-baisse'));
 await tab('rythme'); await tab('manche'); await tab('rythme'); await tab('manche'); ok(t+'aller et venir ne fait pas tourner en rond',await p.evaluate(()=>_retour.pile().length===0),await p.evaluate(()=>_retour.pile())); await ret(); await suis('← : l’accueil','accueil');
 // onglet ouvert directement : ← = accueil
 await p.evaluate(()=>homePaires.click()); await att(400); await p.evaluate(()=>appBackBtn.click()); await att(); await suis('Paires depuis l’accueil, ← : l’accueil','accueil');
 }catch(e){ ok(t+'parcours',false,e.message.split('\n').slice(0,4).join(' ')); }
 ok(t+'aucune erreur',!err.length,err); await p.close(); }
await b.close(); console.log(ko?ko+' ROUGE':'TOUT VERT'); process.exit(ko?1:0); })();
