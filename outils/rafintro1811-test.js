// node outils/rafintro1811-test.js <fichier> — ⚡ Rafales : jouées et visibles dès le 1er tour des grilles à intro ; allumées en lecture = visibles aussitôt ; éteintes = effacées ; sans Rafales, l'intro garde le Solo muet
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});let ko=0;const ok=(c,t)=>{console.log((c?'OK   ':'FAIL ')+t);if(!c)ko++},err=[];
const p=await b.newPage({viewport:{width:393,height:851}});p.on('pageerror',e=>err.push(e.message));await p.goto('http://127.0.0.1:8766/'+process.argv[2],{waitUntil:'load',timeout:120000});await p.waitForTimeout(2000);
const r=await p.evaluate(async()=>{const att=ms=>new Promise(r=>setTimeout(r,ms));const G=STYLE_FAMILIES.filter(f=>!f.nouveautes).flatMap(f=>f.grids||[]),gi=G.filter(g=>g.intro);const Gd=()=>document.querySelectorAll('#rfgLayer .rfg-pt').length;
 const bouton=()=>[...document.querySelectorAll('button.grid-toggle')].find(x=>/Rafales/.test(x.textContent));enterApp();initAudio();Object.assign(_raf.etat,{matiere:'7e',palier:1,sens:1});
 // toutes les grilles à intro : le 1er tour, sans attendre
 const o=_rafG.programmer;let vus=0;_rafG.programmer=function(evs){if(evs.some(e=>e.raf==='rafale'))vus++};let muettes=[],solo=0;
 for(const g of gi){vus=0;_gridRafOn=true;const L=g.chords.length;for(let i=0;i<L;i++){const c=g.chords[i],bt=c.beats||4;_scheduleSoloBar(audioCtx.currentTime+99,c,g,i,0,bt,.5,0)}if(vus<L)muettes.push(g.id+' '+vus+'/'+L);
  _gridRafOn=false;_gridSoloOn=true;const oe=_soloEcritBar,og=_soloGenerateBar;_soloEcritBar=function(){solo++;return []};_soloGenerateBar=function(){solo++;return []};_scheduleSoloBar(audioCtx.currentTime+99,g.chords[0],g,0,0,4,.5,0);_soloEcritBar=oe;_soloGenerateBar=og}
 _rafG.programmer=o;_gridSoloOn=false;
 _gridRafOn=true;const sans=[];for(const g of G)(g.chords||[]).forEach((c,i)=>{const e=_rafBar(c,g,i,0,c.beats||4);if(!e.some(x=>x.raf==='rafale')||!e.some(x=>x.raf==='arrivee'))sans.push(g.id+' '+c.name)});_gridRafOn=false;
 const gr=G.find(g=>g.id==='metal-echelle-locrien');_loadGridOntoBoard(gr);_activeGrid=gr;renderGridChords(gr);const btn=document.getElementById('gridPlayBtn');toggleGridPlay(gr,btn);for(let k=0;k<400&&!_gridPlayOn;k++)await att(25);await att(500);
 const avant=Gd();bouton().click();await att(60);const allume=Gd();let joue=0;for(let k=0;k<140&&!joue;k++){await att(50);joue=document.querySelectorAll('#rfgLayer .rf-joue').length}const tour=_gridTourAudible;bouton().click();await att(60);const eteint=Gd();stopGridPlay();
 return {sans,n:gi.length,muettes,solo,avant,allume,joue,tour,eteint}});
ok(r.n>=30&&!r.muettes.length,r.n+' grilles à intro, la rafale joue dès le 1er tour '+r.muettes.slice(0,4));ok(!r.sans.length,'aucun accord sans rafale ni arrivée, toutes grilles : '+r.sans.length+' '+r.sans.slice(0,3));ok(r.solo===0,'sans Rafales, le Solo attend toujours la fin de l\'intro ('+r.solo+')');
ok(r.avant===0&&r.allume>=4,'allumée en lecture, visible aussitôt sur le grand manche : '+r.avant+' → '+r.allume);ok(r.joue>0&&r.tour<0,'elle joue pendant l\'intro (tour '+r.tour+')');ok(r.eteint===0,'éteinte, effacée : '+r.eteint);ok(!err.length,'aucune erreur JS '+err.slice(0,2).join());
console.log(ko?'ROUGE':'VERT');await b.close();process.exit(ko?1:0)})();
