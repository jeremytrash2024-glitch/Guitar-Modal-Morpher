// node outils/rafprochaine1804-test.js <fichier> — ⚡ Rafales : visible dès l'interrupteur, dès le lancement, après un réglage ; pas de sélection de texte ; arpège 7e = 4 notes au plus
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});let ko=0;const ok=(c,t)=>{console.log((c?'OK   ':'FAIL ')+t);if(!c)ko++},err=[];
const p=await b.newPage({viewport:{width:393,height:851}});p.on('pageerror',e=>err.push(e.message));await p.goto('http://127.0.0.1:8766/'+process.argv[2],{waitUntil:'load',timeout:120000});await p.waitForTimeout(2000);
const r=await p.evaluate(async()=>{const G=STYLE_FAMILIES.filter(f=>!f.nouveautes).flatMap(f=>f.grids||[]),gr=G.find(g=>g.id==='fus-neosoul-dm');const att=ms=>new Promise(r=>setTimeout(r,ms));const P=()=>document.querySelectorAll('#rfgManche .rfg-pt').length,Gd=()=>document.querySelectorAll('#rfgLayer .rfg-pt').length,T=()=>(document.querySelector('.rfg-titre')||{}).textContent;
 Object.assign(_raf.etat,{matiere:'7e',palier:1,sens:-1});enterApp();initAudio();_loadGridOntoBoard(gr);_activeGrid=gr;renderGridChords(gr);
 const bt=[...document.querySelectorAll('button.grid-toggle')].find(x=>/Rafales/.test(x.textContent));bt.click();const allume=P(),titre=T();
 const btn=document.getElementById('gridPlayBtn');toggleGridPlay(gr,btn);for(let k=0;k<200&&!_gridPlayOn;k++)await att(20);await att(900);const lance=[P(),Gd()],n0=JSON.stringify((_rafG.etat()||{}).notes);
 document.getElementById('rfgPal').click();await att(100);const palier=[P(),Gd()];stopGridPlay();
 const sel=[bt,document.getElementById('rfgManche'),document.querySelector('#rfgManche text')||bt].map(e=>getComputedStyle(e).userSelect);
 let trop=0,peu=0,n=0,ex='';for(const g of G)for(const c of g.chords||[]){if(typeof _rafPcs!=='function')break;const k=kvParseChord(c.name);if(!k)continue;const q=_rafPcs(c,g);n++;if(new Set(q).size>4&&k.iv.some(x=>x%12===3||x%12===4)){trop++;ex=ex||g.id+' '+c.name}if(q.length<3){peu++;}}
 const lyd=_rafPcs({name:'Gmaj7#11',scale:'G:3'},gr).join();return {allume,titre,lance,palier,sel,n,trop,peu,ex,lyd}});
ok(r.allume===4,'dès l\'interrupteur : '+r.allume+' notes, « '+r.titre+' »');ok(r.lance.join()==='4,4','moins d\'une seconde après le départ, sur les deux manches : '+r.lance);ok(r.palier.join()==='6,6','palier changé en lecture, visible aussitôt : '+r.palier);
ok(r.sel.every(x=>x==='none'),'un appui ne sélectionne rien : '+r.sel);ok(r.n>2000&&!r.trop&&!r.peu,'arpège 7e : 3 ou 4 notes par accord '+JSON.stringify([r.n,r.trop,r.peu,r.ex]));ok(r.lyd.split(',').length===4,'Sol maj7#11 = R 3 5 7 : '+r.lyd);ok(!err.length,'aucune erreur JS '+err.slice(0,2).join());
if(process.argv[3])await p.evaluate(()=>document.getElementById('rfgManche').scrollIntoView({block:'center'})),await p.screenshot({path:process.argv[3]});
console.log(ko?'ROUGE':'VERT');await b.close();process.exit(ko?1:0)})();
