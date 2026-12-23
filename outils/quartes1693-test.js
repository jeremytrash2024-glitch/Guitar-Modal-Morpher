// v1693 — grille « Quatre notes, quatre basses » : les quartes Mi La Ré Sol ne changent pas, la basse change le sens ;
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
 const fam=w.eval('STYLE_FAMILIES.find(f=>f.id==="fusion")'); const gr=fam&&fam.grids.find(g=>g.id==="fus-quartes-basse");
 ok(!!gr,'la grille est dans la famille Fusion'); if(!gr) throw new Error('absente');
 if(SAB) gr.chords[2].voicing="x-x-x-9-10-10";
 ok(gr.chords.map(c=>c.name).join(' ')==="Am11 C6/9 Bbmaj7#11 D9sus4",'La m11, Do 6/9, Si♭ maj7#11, Ré 9sus4');
 ok(gr.tempo===92 && gr.groove==="fusionDroit" && gr.fondamentale==="nom",'Fusion droite ♩ 92, basse sur le nom de l\'accord');
 const pleine=midi("x-7-7-7-8-x").join(); ok(pleine==="52,57,62,67",'forme pleine = Mi3 La3 Ré4 Sol4');
 const pcs=new Set([4,9,2,7]);
 ok(gr.chords.every(c=>midi(c.voicing).every(m=>pcs.has(m%12))),'chaque forme ne contient que Mi La Ré Sol');
 ok(gr.chords[1].voicing==="x-x-x-9-10-10" && [0,2,3].every(i=>gr.chords[i].voicing==="x-7-7-7-8-x"),'petite forme sur le Do seulement');
 const racines=gr.chords.map(c=>w.kvParseChord(c.name).root); ok(racines.join()==="9,0,10,2",'basse : La, Do, Si♭, Ré');
 ok(gr.chords.map(c=>typeof c.scale==="string"?c.scale:c.scale.root+":"+c.scale.idx).join()==="A:1,C:3,A#:3,D:4",'La dorien, Do lydien, Si♭ lydien, Ré mixolydien');
 // frottements : notes tenues (≥ 1 temps) de la Phrase (1er tour) et du Solo écrit (2e tour)
 const deb=[]; let t=0; gr.chords.forEach(c=>{ deb.push(t); t+=c.beats; });
 const accordA=b=>{ let k=0; deb.forEach((d,i)=>{ if(b>=d) k=i; }); return k; };
 const frotte=[];
 const verif=(n,k,src)=>{ const m=note(n); midi(gr.chords[k].voicing).forEach(g=>{ const d=Math.abs(m-g); if(d===1||d===11||d===13) frotte.push(src+' '+n+' / '+gr.chords[k].name); }); };
 gr.phrase.forEach(p=>{ if(p[2]>=1) verif(p[0],accordA(p[1]),'sax'); });
 gr.chords.forEach((c,k)=>(c.soloEcrit2||[]).forEach(p=>{ if(p[2]>=1) verif(p[1],k,'guitare'); }));
 ok(!frotte.length,'aucune note tenue à un demi-ton, une 7M ou une ♭9 de la guitare '+frotte.join(', '));
 const fa=(arr,k)=>arr.some(n=>n===k);
 ok(gr.phrase.some(p=>p[0]==="F#5"&&accordA(p[1])===1) && gr.phrase.some(p=>p[0]==="F5"&&accordA(p[1])===2),'sax : Fa# sur le Do, Fa sur le Si♭');
 ok(gr.chords[1].soloEcrit2.some(p=>p[1]==="F#5") && gr.chords[2].soloEcrit2.some(p=>p[1]==="F5"),'guitare : la même cellule, Fa# puis Fa');
 ok(gr.chords.every(c=>Array.isArray(c.soloEcrit)&&!c.soloEcrit.length) && Array.isArray(gr.phrase2)&&!gr.phrase2.length,'sax au 1er tour, guitare au 2e');
 ok(gr.chords.every(c=>Array.isArray(c.nappeNotes)&&c.basseLigne&&c.basseLigne2),'nappe et basse écrites, basse qui s\'anime au 2e tour');
 ok(w.eval('NOUVEAUTES.slice(0,60).some(e=>e[0]==="fus-quartes-basse")'),'dans les 2 premières Nouveautés');   // v1696 : assoupli
 ok(/v(169[3-9]|1[7-9]\d\d) · /.test(w.document.body.innerHTML),'badge ≥ v1693');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
