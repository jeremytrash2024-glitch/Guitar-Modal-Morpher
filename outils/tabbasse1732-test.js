// v1732 — la tablature de la basse dit ce que la basse joue, aux deux tours (basseLigne2), et la note jouée s'allume.
// node outils/tabbasse1732-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['{tour:tour|0, barIdx:bar','{tour:0, barIdx:bar'],                  // la tablature reste sur le 1er tour
             sabotage2:['_par=(_tr%2===1)?1:0','_par=0'] };                               // en lecture, elle ne change plus de tour
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1732.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1732.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  for(const id of ["fus-quartes-sowhat","fus-sixte-doigt","jz-basse-marche"]){
   const r=await p.evaluate(async(id)=>{ initAudio(); await audioCtx.resume(); enterApp();
    const gr=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id===id); _loadGridOntoBoard(gr); renderGridChords(gr); _activeGrid=gr;
    const box=document.getElementById("bassTab"); if(!box) return {absent:true};
    const lire=()=>[...document.querySelectorAll("#bassTab .bt-note")].map(e=>+e.getAttribute("data-midi"));
    const titre0=box.querySelector(".bt-titre").textContent, t1=lire();
    box.querySelector(".bt-titre").dispatchEvent(new MouseEvent("click",{bubbles:true}));
    const titre1=document.querySelector("#bassTab .bt-titre").textContent, t2=lire();
    // attendu : ce que le moteur calcule pour chaque tour
    const att=tour=>{ const L=_ligneBasseEcrite(gr,tour); return L.notes.map(n=>n.midi); };
    document.querySelector("#bassTab .bt-titre").dispatchEvent(new MouseEvent("click",{bubbles:true}));
    // lecture rapide : chaque note jouée doit allumer une pastille de la même hauteur
    const P=[], A=[], T=new Set(); const oP=_playGridBass, oA=_bassTabAllume;
    _playGridBass=function(m,...x){ P.push(Math.round(m)); return oP.call(this,m,...x); };
    _bassTabAllume=function(i){ const el=document.getElementById(i); A.push(el?+el.getAttribute("data-midi"):null); const t=document.querySelector("#bassTab .bt-titre"); if(t) T.add(t.textContent); return oA.call(this,i); };
    const bpm0=gr.tempo; gr.tempo=400; _gridBassOn=true; toggleGridPlay(gr, document.createElement('button'));
    const beats=gr.chords.reduce((s,c)=>s+(c.beats||4),0); await new Promise(r=>setTimeout(r, 2.2*beats*60/ (typeof backingBpm!=="undefined"?backingBpm:400)*1000+1500));
    stopGridPlay(true); _playGridBass=oP; _bassTabAllume=oA; gr.tempo=bpm0;
    return {titre0,titre1,t1,t2,a1:att(0),a2:att(1),P,A,T:[...T],bpm:backingBpm};
   }, id);
   if(r.absent){ ok(false,id+' : tablature absente'); continue; }
   ok(JSON.stringify(r.t1)===JSON.stringify(r.a1) && /1er tour/.test(r.titre0),id+' : à l\'arrêt, « 1er tour » = la basse du 1er tour');
   ok(JSON.stringify(r.t2)===JSON.stringify(r.a2) && /2e tour/.test(r.titre1) && JSON.stringify(r.a1)!==JSON.stringify(r.a2),id+' : un toucher sur le titre montre le 2e tour, qui est bien une autre ligne');
   const n=Math.min(r.P.length,r.A.length);
   ok(n>=r.a1.length+r.a2.length && r.P.slice(0,n).every((m,i)=>m===r.A[i]),id+' : en lecture ('+r.bpm+' bpm), chaque note jouée allume la pastille de la même hauteur ('+n+' notes, '+r.P.slice(0,n).filter((m,i)=>m!==r.A[i]).length+' fausses)');
   ok(r.T.some(t=>/2e tour/.test(t)) && r.T.some(t=>/1er tour/.test(t)),id+' : le titre suit le tour joué');
  }
  const r2=await p.evaluate(()=>{ const gr=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="fk-tierce-qui-mord")||STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>_ligneBasseEcrite(g)&&!_bassTabA2(g));
    _loadGridOntoBoard(gr); renderGridChords(gr); const t=document.querySelector("#bassTab .bt-titre"); return t?t.textContent:null; });
  ok(r2!==null && !/tour/.test(r2),'une grille sans 2e ligne garde son titre : '+r2);
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1732.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
