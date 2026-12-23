// node outils/rafpause1801-test.js <fichier> — ⚡ Rafales : en pause la rafale reste affichée ; Stop et changement de grille l'effacent
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});let ko=0;const ok=(c,t)=>{console.log((c?'OK   ':'FAIL ')+t);if(!c)ko++},err=[];
for(const [nom,vp] of [['portrait',{width:393,height:851}],['paysage',{width:851,height:393}]]){const p=await b.newPage({viewport:vp});p.on('pageerror',e=>err.push(e.message));
await p.goto('http://127.0.0.1:8766/'+process.argv[2],{waitUntil:'load',timeout:120000});await p.waitForTimeout(2000);
const r=await p.evaluate(async()=>{const G=STYLE_FAMILIES.flatMap(f=>f.grids),gr=G.find(g=>g.id==='fus-nitti-basse-monte'),g2=G.find(g=>g.id==='fk-echelle-dorien');const att=ms=>new Promise(r=>setTimeout(r,ms));
 const n=()=>[document.querySelectorAll('#rfgManche .rfg-pt').length,document.querySelectorAll('#rfgLayer .rfg-pt').length,document.querySelectorAll('.rf-joue').length].join('/');
 enterApp();initAudio();_loadGridOntoBoard(gr);renderGridChords(gr);_activeGrid=gr;_gridRafOn=true;Object.assign(_raf.etat,{matiere:'7e',palier:3,sens:-1});_gridSyncToggles();
 const btn=document.getElementById('gridPlayBtn')||document.createElement('button');const voir=async()=>{for(let k=0;k<200&&!document.querySelector('#rfgLayer .rfg-pt');k++)await att(50)};
 toggleGridPlay(gr,btn);await voir();const joue=n();toggleGridPlay(gr,btn);await att(2500);const pause=n();if(typeof renderFretboard==='function')renderFretboard();const redessin=n();
 toggleGridPlay(gr,btn);await att(400);const reprise=n();toggleGridPlay(gr,btn);await att(200);stopGridPlay();await att(200);const stop=n();
 toggleGridPlay(gr,btn);await voir();toggleGridPlay(gr,btn);await att(200);_loadGridOntoBoard(g2);renderGridChords(g2);await att(200);const autre=n();return {joue,pause,redessin,reprise,stop,autre}});
ok(/^8\/8/.test(r.joue),nom+' : en lecture '+r.joue);ok(r.pause==='8/8/0'&&r.redessin==='8/8/0',nom+' : en pause, elle reste '+r.pause+' '+r.redessin);ok(/^8\/8/.test(r.reprise),nom+' : à la reprise '+r.reprise);ok(/\/0\/0$/.test(r.stop),nom+' : Stop efface '+r.stop);ok(/\/0\/0$/.test(r.autre),nom+' : autre grille, effacée '+r.autre);await p.close()}
ok(!err.length,'aucune erreur JS '+err.slice(0,2).join());console.log(ko?'ROUGE':'VERT');await b.close();process.exit(ko?1:0)})();
