// node outils/vilain1981-test.js <page> — la forme mineure x-N-(N−2)-(N−3)-(N−2)-x n'existe plus dans aucune grille ; Bach et Le quatuor gardent tout le reste
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const F=process.argv[2]||'essai/complet.html'; const OPEN=[40,45,50,55,59,64];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let ko=0; const err=[], ok=(n,v,d)=>{ if(!v) ko++; console.log((v?'ok    ':'ROUGE ')+n+(v||d===undefined?'':' → '+JSON.stringify(d).slice(0,400))); };
 const p=await b.newPage(); p.on('pageerror',e=>err.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2300);
 const G=await p.evaluate(()=>{ const v={}; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(g=>{ if(g.chords) v[g.id]={name:g.name,desc:g.desc,chords:g.chords.map(c=>({n:c.name,v:c.voicing,b:c.beats,l:c.basseLigne,lu:!!kvParseChord(c.name)}))}; })); return v; });
 const ids=Object.keys(G), bad=[]; let na=0; ids.forEach(i=>G[i].chords.forEach(c=>{ na++; const f=String(c.v||'').split('-'); if(f.length!==6||f[0]!=='x'||f[5]!=='x') return; const [,N,B,C,D]=f.map(Number); if(B===N-2&&C===N-3&&D===N-2) bad.push(i+' '+c.n+' '+c.v); }));
 ok('forme détestée absente de toutes les grilles ('+ids.length+' grilles, '+na+' accords)',ids.length>300&&na>1000&&!bad.length,bad.length?bad:[ids.length,na]);
 const pc=v=>[...new Set(v.split('-').map((x,z)=>x==='x'?null:(OPEN[z]+ +x)%12).filter(x=>x!==null))].sort((a,b)=>a-b).join();
 const B=G['cla-bach-toccata'].chords,Q=G['bea-quatuor-pluie'].chords;
 ok('Bach : mêmes accords, mêmes durées, Ré à la basse partout',B.map(c=>c.n+c.b).join()==='Dm4,Dm2,C#dim73,Dm3'&&B[1].v==='x-x-0-2-3-1'&&pc(B[1].v)==='2,5,9'&&JSON.stringify(B.map(c=>c.l))==='[[[0,0]],[[0,0]],[[0,1]],[[0,0]]]',B);
 ok('Le quatuor : mêmes notes d\'accord ; les deux Fa# descendent d\'une case, La et Do# restent',pc(Q[0].v)==='1,6,9'&&pc(Q[1].v)==='1,5,9'&&Q[0].v==='2-x-4-2-2-x'&&Q[1].v==='1-x-3-2-2-x'&&Q.every(c=>c.lu),Q.map(c=>c.v));
 ok('aucune erreur JS',!err.length,err.slice(0,2)); console.log(ko?'ROUGE':'VERT'); await b.close(); process.exit(ko?1:0); })();
