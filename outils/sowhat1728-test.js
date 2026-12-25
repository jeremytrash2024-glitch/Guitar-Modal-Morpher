// v1728 — « So What en quartes » : rythmique nylon, Funk (The One) au kit fusion, basse sur la grosse caisse, niveaux mesurés, guitare muette au 1er tour.
// node outils/sowhat1728-test.js essai/complet.html [sabotage]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]==='sabotage'; let F=process.argv[2];
if(SAB){ fs.writeFileSync('essai/_sab1728.html', fs.readFileSync(F,'utf8').replace('voix:"nylon", phraseAuto:true','phraseAuto:true')); F='essai/_sab1728.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(()=>{ let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="fus-quartes-sowhat" && !gr) gr=x; }));
    const G=DRUM_GROOVES.funkFusion||null, J=DRUM_GROOVES.funkJB; return {gr:JSON.parse(JSON.stringify(gr)), G:G&&JSON.parse(JSON.stringify(G)), Jd:JSON.stringify(J.drum), kit:(typeof BATT_KIT_GROOVE!=="undefined")?BATT_KIT_GROOVE.funkFusion:null}; });
  const gr=r.gr, G=r.G;
  ok(gr.voix==="nylon",'rythmique en guitare nylon');
  ok(gr.groove==="funkFusion" && G && G.kit==="rock" && JSON.stringify(G.drum)===r.Jd && r.kit==="std",'batterie du Funk (The One), kit des grilles fusion (rock / enregistré std)');
  const K=[0,1.75,2.5];
  ok(G && G.guitar.mode==="strum" && G.guitar.hits.every(h=>!K.includes(h[0]) && h[1]<=0.25),'guitare : coups courts, jamais sur la grosse caisse, sans étouffés');
  ok(gr.chords.every(c=>c.basseLigne.every(n=>K.includes(n[0]))),'basse au 1er tour : seulement sur la grosse caisse');
  const R={Dm11:2,Em11:4,Gm11:7,Am11:9};
  ok(gr.chords.every((c,i)=>{ const L=c.basseLigne2, last=L[L.length-1], nx=gr.chords[(i+1)%gr.chords.length]; const a=(R[c.name]+last[1]+1200)%12, d=((R[nx.name]-a)%12+12)%12;
      return L.slice(0,-1).every(n=>K.includes(n[0])||n[0]===0.75||n[0]===3) && last[0]===3.5 && (d===1||d===11); }),'basse au 2e tour : la grosse caisse, puis une approche d\'un demi-ton vers l\'accord suivant');
  ok(gr.rythmeDb===12 && gr.basseDbSynth===4.5 && gr.soloDb===9 && gr.phraseDb===4,'niveaux mesurés (rythmique −23,6 · sax −25,1 · Solo −25,1 · basse −28,8 · batterie −29,2 dB)');
  const c=await p.evaluate(async()=>{ initAudio(); await audioCtx.resume(); const C={}; const o=_guitEchJouer; _guitEchJouer=function(id,...a){ C[id]=(C[id]||0)+1; return o.call(this,id,...a); };
    let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="fus-quartes-sowhat" && !gr) gr=x; })); _loadGridOntoBoard(gr); _gridSoloOn=true; toggleGridPlay(gr, document.createElement('button'));
    await new Promise(r=>setTimeout(r,5000)); stopGridPlay(true); _guitEchJouer=o; return C; });
  ok((c.nylon||0)>20,'en lecture, la rythmique joue la nylon enregistrée ('+(c.nylon||0)+' notes)');
  ok(!c.acier && !c.claire,'au 1er tour, le Solo se tait (le sax chante seul)');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1728.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
