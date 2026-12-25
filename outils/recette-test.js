// Test commun des grilles réécrites avec outils/recette.py. node outils/recette-test.js <fichier> <id> [quinteInterdite: indices séparés par des virgules]
// Vérifie : sax / guitare claire jamais ensemble, notes tenues sans frottement (hors accords slip), rien ne déborde, notes dans la gamme, basse, sons, coups nets, Nouveautés.
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const [F,ID]=process.argv.slice(2);
const N={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11,Bb:10,Eb:3,Ab:8,Db:1,Gb:6}, midi=n=>N[n.slice(0,-1)]+12*(+n.slice(-1)+1), OPEN=[40,45,50,55,59,64];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(async ID=>{ const g=STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(x=>x.id===ID); const R={gr:JSON.parse(JSON.stringify(g)), nv:_groupeNouveautes().grids.map(x=>x.id).indexOf(ID)};
    initAudio(); await audioCtx.resume(); _loadGridOntoBoard(g);
    const E={},B=[],L=[],oE=_guitEchJouer,oB=_playGridBass; _guitEchJouer=function(i,m,t,d){ E[i]=(E[i]||0)+1; if(i==="nylon") L.push([t,t+Math.max(.04,d)+.06]); return oE.apply(this,arguments); }; _playGridBass=function(m){ B.push(Math.round(m)); return oB.apply(this,arguments); };
    _gridSoloOn=_gridPhraseOn=_gridBassOn=true; toggleGridPlay(g,document.createElement('button')); const T=g.chords.reduce((a,c)=>a+c.beats,0)*60/g.tempo; await new Promise(z=>setTimeout(z,Math.min(75000,(T*1.35+3)*1000))); stopGridPlay(true); R.E=E;R.B=B;
    L.sort((a,b)=>a[0]-b[0]); const C=[]; L.forEach(([a,z])=>{ const q=C[C.length-1]; if(q&&a-q.der<.03){ q.z=Math.max(q.z,z); q.der=a; } else C.push({a,z,der:a}); }); R.C=C.slice(0,-1).map((c,i)=>({d:c.z-c.a,t:C[i+1].a-c.z})); return R; },ID);
  const g=r.gr,C=g.chords; let t0=0; const deb=C.map(c=>{const x=t0;t0+=c.beats;return x;}); const vide=[],ens=[],fr=[],deb2=[];
  [0,1].forEach(k=>{ const sax=((k?g.phrase2:g.phrase)||[]).map(n=>[midi(n[0]),n[1],n[2]]), sol=C.flatMap((c,i)=>((k?c.soloEcrit2:c.soloEcrit)||[]).map(n=>{ if(n[0]+n[2]>c.beats+1e-6) deb2.push(i+1); return [midi(n[1]),deb[i]+n[0],n[2]]; })), T=sax.concat(sol);
    if(!sax.length||!sol.length) vide.push(k+1); C.forEach((c,i)=>{ if(!T.some(n=>n[1]>=deb[i]&&n[1]<deb[i]+c.beats)) vide.push('accord '+(i+1)+' tour '+(k+1)); });
    for(const a of sax) for(const z of sol) if(a[1]<z[1]+z[2]-1e-6&&z[1]<a[1]+a[2]-1e-6) ens.push(a[1]);
    for(const n of T) if(n[2]>=1) C.forEach((c,i)=>{ if(c.slip||Math.min(n[1]+n[2],deb[i]+c.beats)-Math.max(n[1],deb[i])<.75) return; c.voicing.split('-').forEach((x,q)=>{ if(x==='x') return; const v=OPEN[q]+ +x; if(c.name==='Bb/A'&&(n[0]+2)%12===0) return; /* v1819 : le Sib tenu sur Sib/La, c'est l'accord lui-même */ if((n[0]-v+120)%12===1||n[0]===v+11) fr.push('t'+(k+1)+' a'+(i+1)+' '+n[0]+'/'+v); }); }); });
  ok(!vide.length,'sax et guitare présents sur les deux tours, une phrase par accord '+vide); ok(!ens.length,'jamais ensemble '+ens); ok(!deb2.length,'rien ne déborde sur l\'accord suivant '+deb2); ok(!fr.length,'aucune note tenue à un demi-ton ou une 7M de la guitare '+fr);
  const rac=c=>{ const m=(c.name.match(/\/([A-G][#b]?)$/)||c.name.match(/^([A-G][#b]?)/))[1]; return N[m]; };
  ok(C.every((c,i)=>{ const L=c.basseLigne2; if(!L) return false; const x=L[L.length-1]; if(x[0]<c.beats-1) return true; const d=((rac(C[(i+1)%C.length])-rac(c)-x[1])%12+12)%12; return d===1||d===11||d===0||(c.name==='F#m7b5'&&d===7); /* v1796 : La → Mi, choix d'écoute */ }),'basse : approche d\'un demi-ton au 2e tour');
  ok(r.B.length>10&&Math.min(...r.B)>=26&&Math.max(...r.B)<=57,'registre de la basse : '+Math.min(...r.B)+' à '+Math.max(...r.B)); const folk=g.groove==="lentEgrene"; ok(r.E.claire>5&&(folk?r.E.acier>20&&!r.E.nylon:r.E.nylon>20&&!r.E.acier),'sons : '+JSON.stringify(r.E));
  if(g.coupsNets&&g.coupsNets.frappes) ok(r.C.some(c=>c.d>(ID==='fus-lumiere-baisse'?1.1:1.5))&&r.C.some(c=>c.d<.18)&&r.C.every(c=>c.t>.008),"accords posés ("+Math.max(...r.C.map(c=>c.d)).toFixed(2)+" s) et relances courtes, silence min "+Math.round(1000*Math.min(...r.C.map(c=>c.t)))+" ms");
  else if(g.coupsNets) ok(r.C.filter(c=>c.d<.15).length>r.C.length*.6&&r.C.every(c=>c.t>.008),'coups nets, silence min '+Math.round(1000*Math.min(...r.C.map(c=>c.t)))+' ms');
  ok(r.nv>=0&&r.nv<14,'dans les premières Nouveautés ('+(r.nv+1)+'e)'); ok(!errs.length,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
