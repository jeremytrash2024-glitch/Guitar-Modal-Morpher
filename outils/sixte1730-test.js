// v1730 — « Le doigt qui descend » : m7 → m6 (un doigt descend, la 7e devient la 6), une quarte plus haut ; la guitare joue l'arpège bâti sur la 6 à chaque tour.
// node outils/sixte1730-test.js essai/complet.html [sabotage1|sabotage2|sabotage3]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['voicing:"5-x-4-5-5-x"','voicing:"5-x-4-5-6-x"'],          // un 2e doigt bouge
             sabotage2:['[2,"F#4",2,"vib"]','[2,"G4",2,"vib"]'],                  // note hors arpège de la 6
             sabotage3:['["fus-sixte-doigt","nouvelle','["fus-xx","nouvelle'] };   // oubliée des Nouveautés
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1730.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1730.html'; }
const PC={C:0,D:2,E:4,F:5,G:7,A:9,B:11}; const pc=n=>(PC[n[0]]+(n[1]==='#'?1:n[1]==='b'?-1:0)+12)%12;
const midi=n=>{ const m=n.match(/^([A-G][#b]?)(-?\d)$/); return pc(m[1])+12*(+m[2]+1); };
const OPEN=[40,45,50,55,59,64];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(()=>{ let gr=null,fam=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="fus-sixte-doigt" && !gr){ gr=x; fam=f.id; } }));
    return {gr:gr&&JSON.parse(JSON.stringify(gr)), fam, nv:NOUVEAUTES[0][0], sw:(()=>{let g=null;STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{if(x.id==="fus-quartes-sowhat")g=x;}));return g&&{groove:g.groove,voix:g.voix,nappe:g.nappe,tempo:g.tempo};})()}; });
  const gr=r.gr; ok(!!gr,'la grille fus-sixte-doigt existe'); if(!gr) throw new Error('grille absente');
  ok(r.nv==="fus-sixte-doigt"||r.nv==="fus-quartes-sowhat",'en tête des Nouveautés')   // v1773 : So What passe devant;
  ok(gr.groove===r.sw.groove && gr.voix===r.sw.voix && gr.nappe===r.sw.nappe && gr.tempo===r.sw.tempo,'même son que So What en quartes (nylon, funk au kit fusion, shō, ♩ 96)');
  ok(JSON.stringify(gr.chords.map(c=>c.name))==='["Am7","Am6","Am7","Am6","Dm7","Dm6","Dm7","Dm6"]','La m7 → La m6, puis une quarte plus haut Ré m7 → Ré m6');
  const pcsOf=v=>v.split('-').map((f,i)=>f==='x'?null:(OPEN[i]+ +f)%12).filter(x=>x!==null);
  ok(gr.chords.every(c=>{ const R=pc(c.name.slice(0,1)); const iv=[...new Set(pcsOf(c.voicing).map(x=>(x-R+12)%12))].sort((a,b)=>a-b).join();
      return c.name.endsWith('m7') ? iv==="0,3,7,10" : iv==="0,3,7,9"; }),'les doigtés sonnent bien m7 (R b3 5 b7) et m6 (R b3 5 6)');
  ok(gr.chords.every((c,i)=>{ if(!c.name.endsWith('m6')) return true; const a=gr.chords[i-1].voicing.split('-'), d=c.voicing.split('-');
      const diff=a.map((x,k)=>x===d[k]?null:[x,d[k]]).filter(Boolean); return diff.length===1 && +diff[0][0]-+diff[0][1]===1; }),'du m7 au m6, un seul doigt bouge : il descend d\'une case');
  ok(gr.chords.every(c=>Math.max(...c.voicing.split('-').filter(f=>f!=='x').map(Number))-Math.min(...c.voicing.split('-').filter(f=>f!=='x').map(Number))<=1),'formes fermées, la main reste dans 2 cases');
  ok(gr.chords.every(c=>{ const R=pc(c.name[0]); return ((pc(c.arpJoue.slice(0,c.arpJoue[1]==='#'?2:1))-R+12)%12)===9 && /m7b5$/.test(c.arpJoue); }),'arpège affiché : le m7♭5 bâti sur la 6 (Fa# m7♭5 sur La, Si m7♭5 sur Ré)');
  const ARP=c=>{ const r=pc(c.arpJoue.slice(0,c.arpJoue[1]==='#'?2:1)); return [0,3,6,10].map(x=>(r+x)%12); };
  ok(gr.chords.every(c=>c.soloEcrit.length>=4 && c.soloEcrit2.length>=4 && [...c.soloEcrit,...c.soloEcrit2].every(([t,n])=>ARP(c).includes(pc(n.slice(0,-1))))),'la guitare joue l\'arpège de la 6 sur tous les accords, aux deux tours (et rien d\'autre)');
  ok(gr.chords.every(c=>{ const v=c.voicing.split('-').map((f,i)=>f==='x'?null:OPEN[i]+ +f).filter(x=>x!==null);
      return [...c.soloEcrit,...c.soloEcrit2].filter(e=>e[2]>=1).every(([t,n])=>{ const m=midi(n); const six=(pc(n.slice(0,-1))-pc(c.name[0])+12)%12===9; if(six && c.name.endsWith('m7')) return false; return v.every(x=>{ const d=((m-x)%12+12)%12; return d!==1 && d!==11; }); }); }),'notes tenues : jamais à un demi-ton de l\'accord ; la 6 ne se pose que sur le m6');
  ok(gr.chords.every(c=>[...c.soloEcrit,...c.soloEcrit2].every(([t,n])=>{ const m=midi(n); return m>=midi('F#3') && m<=midi('F5'); })),'Solo dans la position de l\'accord (Fa#3 à Fa5)');
  ok(Array.isArray(gr.phrase) && gr.phrase.length && Array.isArray(gr.phrase2) && gr.phrase2.length && [...gr.phrase,...gr.phrase2].every(e=>e[0]&&e[2]>=1),'le sax en fond aux deux tours, en notes longues');
  const R12={Am7:9,Am6:9,Dm7:2,Dm6:2};
  ok(gr.chords.every((c,i)=>{ const L=c.basseLigne2, last=L[L.length-1], nx=gr.chords[(i+1)%8]; const a=(R12[c.name]+last[1]+1200)%12, d=((R12[nx.name]-a)%12+12)%12;
      const sept=L.find(n=>n[0]===3)[1]; return last[0]===3.5 && (d===1||d===11) && sept===(c.name.endsWith('m6')?9:10); }),'basse au 2e tour : la 6 sur le m6, la 7e sur le m7, puis une approche d\'un demi-ton');
  ok(gr.soloDb===3 && gr.phraseDb===-1 && gr.rythmeDb===12,'niveaux mesurés (300-3000 Hz) : rythmique −24 · basse −25,2 · Solo −28,2 = sax −28,2 dB');
  ok(!gr.soloTour1Muet,'la guitare joue dès le 1er tour');
  const c=await p.evaluate(async()=>{ initAudio(); await audioCtx.resume(); const N=[]; const o=_guitEchJouer; _guitEchJouer=function(id,...a){ N.push(id); return o.call(this,id,...a); };
    let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="fus-sixte-doigt" && !gr) gr=x; })); _loadGridOntoBoard(gr); _gridSoloOn=true; toggleGridPlay(gr, document.createElement('button'));
    await new Promise(r=>setTimeout(r,4000)); const arp=(typeof _fbArpCourant==="function"&&_fbArpCourant())?_fbArpCourant().nom:""; stopGridPlay(true); _guitEchJouer=o; return {N,arp}; });
  ok(c.N.filter(x=>x==="nylon").length>10,'en lecture, la rythmique joue la nylon enregistrée');
  ok(c.N.some(x=>x!=="nylon"),'au 1er tour, le Solo joue déjà ('+[...new Set(c.N)].join(',')+')');
  ok(/m7b5 sur A/.test(c.arp),'le manche nomme l\'arpège joué : '+c.arp);
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1730.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
