// node outils/doublon1934-test.js <fichier> [image] — manche cadré : une hauteur = une seule pastille (vue Gamme) ; La dim7 de « La boîte à musique cassée » en x-0-4-5-4-x
const {chromium}=require('/opt/npm-tools/node_modules/playwright'), path=require('path'), F=process.argv[2]; let ko=0; const ok=(n,v,d)=>{ if(!v) ko++; console.log((v?'ok    ':'ROUGE ')+n+(v||d===undefined?'':' → '+JSON.stringify(d).slice(0,300))); };
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}), err=[];
 try{ const p=await b.newPage({viewport:{width:393,height:851},deviceScaleFactor:2}); p.on('pageerror',e=>err.push(e.message)); await p.goto('file://'+path.resolve(F)); await p.waitForTimeout(1500);
 const r=await p.evaluate(()=>{ const s=document.getElementById('board'); enterApp(); const R={dbl:[],perdu:[],caches:0,cas:0,dessus:[],arp:0,arpCache:0,boite:null};
  const f=g=>Math.round((+g.querySelector('circle').getAttribute('cx')-46)/_FW+.5);
  for(const id of ['cin-boite-musique-cassee','jz-echmel-altere','jz-etau','fus-quartes-sowhat','rock-lumiere-la']){ const g=STYLE_FAMILIES.flatMap(x=>x.grids).find(x=>x.id===id); if(!g) continue; _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g;
   for(const m of [0,1,2]) for(let i=0;i<g.chords.length;i++){ _fbArpMode=m; _gridAudibleIdx=i; _fbArp=null; renderFretboard(); R.cas++;
    const vb=s.getAttribute('viewBox').split(' ').map(Number), dans=[...s.querySelectorAll('g.note-hit')].filter(x=>{ const z=+x.querySelector('circle').getAttribute('cx'); return z>=46&&z>=vb[0]&&z<=vb[0]+vb[2]; }), vus=dans.filter(x=>x.style.display!=='none'), H=vus.map(x=>x.dataset.midi), N=dans.length-vus.length;
    if(m===2){ R.arp++; R.arpCache+=N; continue; } R.caches+=N; if(new Set(H).size!==H.length) R.dbl.push(id+' #'+i+' mode '+m); if(new Set(dans.map(x=>x.dataset.midi)).size!==new Set(H).size) R.perdu.push(id+' #'+i);
    dans.filter(x=>x.style.display==='none').forEach(x=>{ const y=+x.querySelector('circle').getAttribute('cy'); if(vb[0]>=46&&y!==26+54) R.dessus.push(id+' '+x.dataset.midi+' y'+y); });
    if(id==='cin-boite-musique-cassee'&&m===0&&i===4) R.boite={cadre:vb[0],lignes:vus.map(x=>[(+x.querySelector('circle').getAttribute('cy')-26)/54,f(x)])}; } }
  const g=STYLE_FAMILIES.flatMap(x=>x.grids).find(x=>x.id==='cin-boite-musique-cassee'); _loadGridOntoBoard(g); renderGridChords(g); _activeGrid=g; _fbArpMode=0; _gridAudibleIdx=4; renderFretboard();
  R.dim=g.chords.filter(c=>c.name==='Adim7').map(c=>c.voicing); R.autres=STYLE_FAMILIES.flatMap(x=>x.grids).filter(x=>x.id!=='cin-boite-musique-cassee').flatMap(x=>x.chords.filter(c=>c.name==='Adim7'&&c.voicing==='5-x-4-5-4-x')).length;
  const q=_soloPosAffichee(65,null); R.fa=q; return R; });
 ok('aucun doublon, 5 grilles, vues Gamme et Gamme + arpège ('+r.cas+' cas, '+r.caches+' cachés)',!r.dbl.length&&r.caches>0,r.dbl); ok('aucune hauteur perdue',!r.perdu.length,r.perdu); ok('plus haut que le sillet, seule la corde de Si perd une pastille (v2017)',!r.dessus.length,r.dessus);
 ok('l\'arpège seul garde toutes ses cases',r.arp>0&&r.arpCache===0,r.arpCache);
 const L=r.boite.lignes, si=L.filter(x=>x[0]===1).map(x=>x[1]).join(), sol=L.filter(x=>x[0]===2).map(x=>x[1]).join(); ok('la boîte à musique : corde de Si = 7 et 10, corde de Sol = 7, 8, 10',si==='7,10'&&sol==='7,8,10',[si,sol]);
 ok('La dim7 = x-0-4-5-4-x',r.dim.length>0&&r.dim.every(v=>v==='x-0-4-5-4-x'),r.dim); ok('aucune autre grille ne garde l\'ancien La dim7 5-x-4-5-4-x (v1935)',r.autres===0,r.autres);
 ok('le Fa du Solo s\'allume sur la pastille qui reste (corde de Sol, case 10)',r.fa&&r.fa.fret===10&&r.fa.string===2,r.fa);
 if(process.argv[3]){ await p.evaluate(()=>document.getElementById('board').scrollIntoView({block:'center'})); await p.waitForTimeout(500); await p.screenshot({path:process.argv[3]}); }
 await p.setViewportSize({width:851,height:393}); await p.waitForTimeout(700); ok('en paysage, rien n\'est caché',await p.evaluate(()=>{ renderFretboard(); return !document.querySelector('#board .bz-double'); }));
 }catch(e){ ok('le test va au bout',false,e.message); } ok('aucune erreur JS',!err.length,err.slice(0,2)); console.log(ko?'ROUGE':'VERT'); await b.close(); process.exit(ko?1:0); })();
