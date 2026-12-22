// v1667 — « Deux notes changent de pays » : grille, ligne de koto, taiko forcé.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,120)));
const SAB=process.argv[3]||'';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const T=[40,45,50,55,59,64], PC={C:0,'C#':1,D:2,'D#':3,E:4,F:5,'F#':6,G:7,'G#':8,A:9,'A#':10,B:11};
const pcs=v=>v.split('-').map((x,i)=>x==='x'?null:(T[i]+ +x)%12).filter(x=>x!==null);
const MIYA=new Set([4,5,9,11,0]), BYZ=new Set([4,5,8,9,11,0,3]);
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-byzantin-koto")');
 ok(!!gr,'la grille est dans Progressif');
 if(SAB==='koto') gr.kotoMotif.push([2.5,"G#4",0.5]);
 if(SAB==='taiko') gr.taiko=false;
 ok(gr.sig===5 && gr.tempo===84 && gr.chords.length===8 && gr.chords.every(c=>c.beats===5),'8 accords en 5/4, ♩ = 84');
 const V=gr.chords.map(c=>c.voicing).join(' ');
 ok(V==='x-x-2-2-0-1 x-x-2-1-0-1 x-8-10-9-10-x x-8-9-9-10-x x-0-7-5-5-5 x-0-6-5-5-5 x-7-9-8-9-x x-x-2-2-0-1','les doigtés choisis par Jérémy');
 const sc=c=>typeof c.scale==='string'?c.scale:(c.scale.root+':'+c.scale.family+':'+c.scale.idx); const jap=gr.chords.filter(c=>sc(c)==='E:japanese:5'), byz=gr.chords.filter(c=>sc(c)==='E:hungarianMinor:4');
 ok(jap.length===5 && byz.length===3,'5 accords Japon, 3 accords Byzance');
 ok(jap.every(c=>pcs(c.voicing).every(p=>MIYA.has(p))),'les accords Japon ne jouent que Mi miyako-bushi');
 ok(byz.every(c=>pcs(c.voicing).some(p=>p===8)) && pcs('x-7-9-8-9-x').includes(3),'les accords Byzance apportent le Sol# (et Mi maj7 le Ré#)');
 ok(gr.chords.every(c=>pcs(c.voicing).every(p=>BYZ.has(p))),'tout reste dans Mi byzantine');
 ok(w.eval('JSON.stringify(SCALES.japanese.modes[5].formula)')==='[0,1,5,7,8]' && w.eval('JSON.stringify(SCALES.hungarianMinor.modes[4].formula)')==='[0,1,4,5,7,8,11]','gammes : miyako-bushi et double harmonique');
 const K=[...gr.kotoMotif,...gr.kotoMotif2]; ok(K.every(c=>MIYA.has(w.eval(`_phraseMidi("${c[1]}")`)%12)),'le koto ne joue que Mi, Fa, La, Si, Do');
 ok(K.every(c=>c[0]<5),'le motif tient dans une mesure de 5 temps');
 ok(w.eval('_taikoAuto(STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-byzantin-koto"))')===true,'taiko d\'office à 84');
 ok(w.eval('_taikoAuto(STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-lydien-7"))')===false,'les autres grilles lentes non japonaises : pas de taiko');
 const n=w.eval(`(()=>{ const g=STYLE_FAMILIES.find(f=>f.id==="prog").grids.find(g=>g.id==="prog-byzantin-koto"); const ac=audioCtx; audioCtx={currentTime:0}; _gridKotoOn=true; const a=_gridPlayTimers.length; const r=_scheduleKotoBar(0,5,0.7,g,0)+_scheduleKotoBar(3.5,5,0.7,g,1); _gridPlayTimers.splice(a).forEach(clearTimeout); _gridKotoOn=false; audioCtx=ac; return r; })()`);
 ok(n===18,'une mesure = 9 notes de koto (deux mesures, deux motifs) : '+n);
 ok(w.eval(`(()=>{ _gridKotoOn=true; const r=_scheduleKotoBar(0,5,0.7,STYLE_FAMILIES.find(f=>f.id==="prog").grids[0],0); _gridKotoOn=false; return r; })()`)===0,'une grille sans koto ne joue rien');
 ok(w.eval('NOUVEAUTES.slice(0,60).some(e=>e[0]==="prog-byzantin-koto")'),'dans les Nouveautés (v1677 : une grille plus récente passe devant)');
 ok(/v16(6[7-9]|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1667');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
