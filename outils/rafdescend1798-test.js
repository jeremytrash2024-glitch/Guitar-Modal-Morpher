// node outils/rafdescend1798-test.js <fichier> — ⚡ Rafales : quels que soient matière, palier et sens, la rafale tient sur le manche et s'affiche
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});const p=await b.newPage({viewport:{width:393,height:851}});const err=[];p.on('pageerror',e=>err.push(e.message));let ko=0;const ok=(c,t)=>{console.log((c?'OK   ':'FAIL ')+t);if(!c)ko++};
await p.goto('http://127.0.0.1:8766/'+process.argv[2],{waitUntil:'load',timeout:120000});await p.waitForTimeout(2000);
const R=await p.evaluate(()=>{const E=_raf.etat,o={};const G=STYLE_FAMILIES.filter(f=>!f.nouveautes).flatMap(f=>f.grids||[]);
 for(const m of ['gamme','triade','7e'])for(const pal of [1,2,3])for(const s of [1,-1]){E.matiere=m;E.palier=pal;E.sens=s;let n=0,rate=0,large=0,saut=0,ex='';
  for(const gr of G){const L=(gr.chords||[]).length;if(!L)continue;for(let i=0;i<L;i++){const ch=gr.chords[i],bt=ch.beats||4;const ev=_rafBar(ch,gr,i,0,bt).filter(e=>e.raf==='rafale').map(e=>e.midi);if(!ev.length)continue;
   const nx=_rafBar(gr.chords[(i+1)%L],gr,i+1,0,gr.chords[(i+1)%L].beats||4).find(e=>e.raf==='arrivee');if(!nx)continue;n++;
   if(s<0?nx.midi>=ev[ev.length-1]:nx.midi<=ev[ev.length-1])saut++;
   const q=_rafG.placer(ev.concat(nx.midi));if(!q){rate++;ex=ex||gr.id+' '+ch.name}else{const f=q.map(x=>x.f);if(Math.max(...f)-Math.min(...f)>5)large++}}}
  o[m+' '+[3,5,7][pal-1]+(s>0?' monte':' descend')]={n,rate,large,saut,ex}}return o});
for(const k in R)ok(R[k].n>100&&R[k].rate===0&&R[k].saut===0,k+' : '+JSON.stringify(R[k]));
const v=await p.evaluate(async()=>{const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==='fus-nitti-basse-monte');enterApp();initAudio();_loadGridOntoBoard(gr);renderGridChords(gr);_activeGrid=gr;_gridRafOn=true;Object.assign(_raf.etat,{matiere:'7e',palier:3,sens:-1});_gridSyncToggles();
 const btn=document.getElementById('gridPlayBtn')||document.createElement('button');toggleGridPlay(gr,btn);let petit=0,grand=0,arr=0,joue=0;for(let k=0;k<150;k++){await new Promise(r=>setTimeout(r,100));petit=Math.max(petit,document.querySelectorAll('#rfgManche .rfg-pt').length);grand=Math.max(grand,document.querySelectorAll('#rfgLayer .rfg-pt').length);if(document.querySelector('.rfg-pt.rf-joue'))joue++;if(document.querySelector('.rfg-pt.rf-joue[data-arr="1"]'))arr++}
 toggleGridPlay(gr,btn);return {petit,grand,joue,arr}});
ok(v.petit===8&&v.grand===8&&v.joue>0&&v.arr>0,'réglages de Jérémy en lecture (7e, 7 notes, descend) : '+JSON.stringify(v));ok(!err.length,'aucune erreur JS '+err.slice(0,2).join());console.log(ko?'ROUGE':'VERT');await b.close();process.exit(ko?1:0)})();
