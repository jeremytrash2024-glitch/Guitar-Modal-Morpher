// v1698 — grille « So What en quartes » : forme So What pleine (4te 4te 4te 3ce M), accord ↔ voisin d'un ton, puis une quarte plus haut ;
// Solo et sax ne frottent jamais (demi-ton, 7M, ♭9) contre une note de la guitare ; le motif du sax est transposé d'une quarte.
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
 const gr=w.eval('STYLE_FAMILIES.find(f=>f.id==="fusion")').grids.find(g=>g.id==="fus-quartes-sowhat");
 ok(!!gr,'la grille est dans la famille Fusion'); if(!gr) throw new Error('absente');
 if(SAB) gr.chords[1].soloEcrit2[2][1]="C6";
 ok(gr.chords.map(c=>c.name).join(' ')==="Dm11 Em11 Dm11 Em11 Gm11 Am11 Gm11 Am11",'Ré m11 ↔ Mi m11, puis Sol m11 ↔ La m11');
 ok(gr.chords.every(c=>{ const m=midi(c.voicing); const d=m.slice(1).map((x,i)=>x-m[i]); return m.length===5 && d.join()==="5,5,5,4" && m[0]%12===w.kvParseChord(c.name).root; }),'chaque accord : So What pleine, 5 notes (quarte, quarte, quarte, tierce majeure), fondamentale en bas');
 ok(gr.chords.every(c=>{ const f=c.voicing.split('-').filter(x=>x!=='x').map(Number); return Math.max(...f)-Math.min(...f)===1; }),'une seule forme : index couché + majeur');
 const f0=c=>+c.voicing.split('-')[1]; ok(gr.chords.map(f0).join()==="5,7,5,7,10,12,10,12",'la main glisse d\'un ton et revient, puis saute d\'une quarte');
 const pcs=(r)=>new Set([0,2,3,5,7,9,10].map(x=>(r+x)%12));
 ok(gr.chords.every((c,i)=>midi(c.voicing).every(m=>pcs(i<4?2:7).has(m%12))),'Ré dorien puis Sol dorien : toutes les notes de la guitare dans le mode');
 const deb=[]; let t=0; gr.chords.forEach(c=>{ deb.push(t); t+=c.beats; });
 const accordA=b=>{ let k=0; deb.forEach((d,i)=>{ if(b>=d) k=i; }); return k; };
 const frotte=[];
 const verif=(n,k,src)=>{ const m=note(n); if(!pcs(k<4?2:7).has(m%12)) frotte.push(src+' hors mode '+n); midi(gr.chords[k].voicing).forEach(g=>{ const d=Math.abs(m-g); if(d===1||d===11||d===13) frotte.push(src+' '+n+' / '+gr.chords[k].name); }); };
 gr.phrase.forEach(p=>{ if(p[2]>=1) verif(p[0],accordA(p[1]),'sax'); });
 gr.chords.forEach((c,k)=>(c.soloEcrit2||[]).forEach(p=>{ if(p[2]>=1) verif(p[1],k,'guitare'); }));
 ok(!frotte.length,'notes tenues : dans le mode, ni demi-ton, ni 7M, ni ♭9 contre la guitare '+frotte.join(', '));
 const A=gr.phrase.filter(p=>p[1]<16), B=gr.phrase.filter(p=>p[1]>=16);
 ok(A.length===B.length && A.every((p,i)=>B[i][1]-p[1]===16 && (note(B[i][0])-note(p[0])+120)%12===5),'le motif du sax de Sol dorien = celui de Ré dorien, une quarte plus haut');
 ok(gr.phrase.every(p=>note(p[0])<=note("G5")),'sax sous La#5');
 ok(gr.chords.every(c=>Array.isArray(c.soloEcrit)&&!c.soloEcrit.length) && !gr.phrase2.length,'sax au 1er tour, guitare au 2e');
 ok(w.eval('NOUVEAUTES.slice(0,60).map(x=>x[0])').includes("fus-quartes-sowhat"),'dans les 2 premières Nouveautés');   // v1730 : assoupli (Le doigt qui descend passe devant)
 ok(/v(169[8-9]|1[7-9]\d\d) · /.test(w.document.body.innerHTML),'badge ≥ v1698');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
