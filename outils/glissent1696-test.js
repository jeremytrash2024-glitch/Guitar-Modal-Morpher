// v1696 — grille « Le Mi ne bouge pas » : basse en pédale de Mi, la pile de quartes monte dans Mi lydien (cases 7 → 16) et redescend ;
// Solo et sax ne frottent jamais (demi-ton, 7M, ♭9) contre une note de la guitare.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const CORDES=[40,45,50,55,59,64], NOMS=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"];
const midi=v=>v.split('-').map((f,i)=>f==='x'?null:CORDES[i]+(+f)).filter(x=>x!==null);
const note=n=>{ const m=n.match(/^([A-G]#?)(\d)$/); return NOMS.indexOf(m[1])+12*(+m[2]+1); };
setTimeout(()=>{ const w=dom.window; try{
 const fam=w.eval('STYLE_FAMILIES.find(f=>f.id==="fusion")'); const gr=fam&&fam.grids.find(g=>g.id==="fus-quartes-glissent");
 ok(!!gr,'la grille est dans la famille Fusion'); if(!gr) throw new Error('absente');
 if(SAB) gr.phrase[1][0]="A4";
 ok(gr.chords.length===8 && gr.chords.every(c=>c.beats===4),'8 mesures, un accord par mesure');
 ok(gr.chords.every(c=>w.kvParseChord(c.name) && w.kvParseChord(c.name).root===4) && gr.fondamentale==="nom",'la basse reste sur Mi');
 ok(gr.chords.every(c=>c.basseLigne.concat(c.basseLigne2).every(b=>b[1]%12===0)),'basse : seulement des Mi (pédale)');
 const lyd=new Set([4,6,8,10,11,1,3]);
 ok(gr.chords.every(c=>midi(c.voicing).every(m=>lyd.has(m%12))),'toutes les notes de la guitare dans Mi lydien');
 // chaque forme = 4 notes empilées par degrés de 3 en 3 (quartes diatoniques)
 const ech=[4,6,8,10,11,1,3]; const quartes=v=>{ const m=midi(v); const k=m.map(x=>ech.indexOf(x%12)); return m.length===4 && k.every((x,i)=>!i || x===(k[i-1]+3)%7) && m.every((x,i)=>!i || x>m[i-1]); };
 ok(gr.chords.every(c=>quartes(c.voicing)),'chaque accord est une pile de quartes du mode');
 const hauts=gr.chords.map(c=>Math.max(...midi(c.voicing)));
 ok(hauts.slice(0,5).every((h,i)=>!i||h>hauts[i-1]) && hauts.slice(4).every((h,i)=>!i||h<hauts[3+i]),'la pile monte pendant 5 mesures puis redescend');
 ok(Math.max(...gr.chords.map(c=>Math.max(...c.voicing.split('-').filter(x=>x!=='x').map(Number))))===16,'jusqu\'à la case 16');
 ok(gr.chords.every(c=>{ const f=c.voicing.split('-').filter(x=>x!=='x').map(Number); return Math.max(...f)-Math.min(...f)<=3 && Math.min(...f)>=1; }),'formes jouables : écart ≤ 3 cases, pas de corde à vide');
 const deb=[]; let t=0; gr.chords.forEach(c=>{ deb.push(t); t+=c.beats; });
 const accordA=b=>{ let k=0; deb.forEach((d,i)=>{ if(b>=d) k=i; }); return k; };
 const frotte=[];
 const verif=(n,k,src)=>{ const m=note(n); midi(gr.chords[k].voicing).forEach(g=>{ const d=Math.abs(m-g); if(d===1||d===11||d===13) frotte.push(src+' '+n+' / mesure '+(k+1)); }); };
 gr.phrase.forEach(p=>{ if(p[2]>=1) verif(p[0],accordA(p[1]),'sax'); if(!lyd.has(note(p[0])%12)) frotte.push('sax hors mode '+p[0]); });
 gr.chords.forEach((c,k)=>(c.soloEcrit2||[]).forEach(p=>{ if(p[2]>=1) verif(p[1],k,'guitare'); if(!lyd.has(note(p[1])%12)) frotte.push('guitare hors mode '+p[1]); }));
 ok(!frotte.length,'Solo et sax dans le mode, aucune note tenue à un demi-ton, une 7M ou une ♭9 de la guitare '+frotte.join(', '));
 ok(gr.phrase.every(p=>note(p[0])<=note("G#5")),'sax sous La#5');
 ok(gr.chords.every(c=>Array.isArray(c.soloEcrit)&&!c.soloEcrit.length) && !gr.phrase2.length,'sax au 1er tour, guitare au 2e');
 ok(w.eval('NOUVEAUTES.slice(0,60).some(e=>e[0]==="fus-quartes-glissent")'),'dans les 2 premières Nouveautés');   // v1698 : assoupli
 ok(/v(169[6-9]|1[7-9]\d\d) · /.test(w.document.body.innerHTML),'badge ≥ v1696');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
