// v1699 — Rafales d'arpège : triade ou 7e de l'accord du degré, 5 cordes (une note par corde) + hammer sur le Mi aigu ; l'interrupteur des grilles suit la carte.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
let html=require('fs').readFileSync(process.argv[2],'utf8');
if(SAB) html=html.replace('[3,sept?s7:12,sept?6:0]','[3,sept?s7+1:12,sept?6:0]');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 const R=w._raf, NOTES=w.eval('NOTES'); ok(!!(R && R.nomAccord),'module Rafales avec arpèges');
 let faux=[], n=0;
 NOTES.forEach(t=>{ for(let m=0;m<7;m++) for(let p=0;p<7;p++) ["triade","7e"].forEach(x=>{ const o={ton:t,mode:m,pos:p,matiere:x}; const B=R.bloc(o); n++;
   const iv=R.modeIv(m), tons=new Set([0,2,4].concat(x==="7e"?[6]:[]).map(k=>(NOTES.indexOf(t)+iv[(p+k)%7])%12));
   const f=B.map(b=>b.fret), cor=B.map(b=>b.corde);
   const bon= B.length===6 && cor.join()==="1,2,3,4,5,5" && B.every((b,i)=>!i||b.midi>B[i-1].midi) && B.every(b=>tons.has(b.midi%12)) && f.every(v=>v>=1&&v<=19)
     && Math.max(...f.slice(0,5))-Math.min(...f.slice(0,5))<=3 && f[5]-f[4]>=2 && f[5]-f[4]<=6 && B[0].midi%12===(NOTES.indexOf(t)+iv[p])%12;
   if(!bon && faux.length<3) faux.push(t+' m'+m+' p'+p+' '+x+' '+f.join('-')); }); });
 ok(n===1176 && !faux.length,'12 toniques × 7 modes × 7 degrés × triade/7e : une note par corde (La → Mi aigu) + hammer en haut, notes de l\'accord, main dans 4 cases '+faux.join(' | '));
 ok(R.nomAccord(Object.assign({},R.etat,{ton:"A",mode:5,pos:0,matiere:"triade"}))==="La m" && R.nomAccord(Object.assign({},R.etat,{ton:"A",mode:0,pos:4,matiere:"7e"}))==="Mi 7",'noms : La m (La éolien), Mi 7 (5e degré de La ionien)');
 const A=R.bloc({ton:"A",mode:5,pos:0,matiere:"triade"}).map(b=>b.corde+":"+b.fret).join(); ok(A==="1:12,2:14,3:14,4:13,5:12,5:17",'La m : 12-14-14-13-12 + hammer 17 (comme la forme montrée)');
 ok([1,2,3].map(p=>R.rafale({matiere:"7e",palier:p}).length).join()==="4,6,8",'paliers : 3, 5, 7 notes + l\'arrivée');
 const down=R.rafale({matiere:"triade",palier:2,sens:-1,ton:"A",mode:5,pos:0}).map(b=>b.midi), up=R.bloc({matiere:"triade",ton:"A",mode:5,pos:0}).map(b=>b.midi);
 ok(down.join()===up.slice().reverse().join(),'en descendant : du hammer vers la corde de La');
 R.ouvrir(); ok(d.querySelectorAll('#rfMat .rf-choix').length===3,'choix Gamme / Arpège triade / Arpège 7e');
 Object.assign(R.etat,{matiere:"7e",ton:"A",mode:5,pos:0}); R.rendre(); ok(d.getElementById('rfCordes').style.display==="none" && d.querySelectorAll('#rfManche .rf-pt').length===6 && /La m7/.test(d.getElementById('rfPos').textContent),'en arpège : 6 pastilles, « Arpège du 1 · La m7 »');
 // grilles : la rafale suit la carte
 const gr=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids)').find(g=>g.id==="fus-quartes-sowhat"); Object.assign(R.etat,{palier:2,sens:1});
 let ko=0; gr.chords.forEach((ch,i)=>{ const k=w.kvParseChord(ch.name), tons=new Set(k.iv.filter(x=>[0,3,4,6,7,8,9,10,11].includes(((x%12)+12)%12)).map(x=>(k.root+x)%12));
   const ev=w._rafBar(ch,gr,i,0,4).filter(e=>e.raf==="rafale"); if(ev.length!==5 || !ev.every(e=>tons.has(e.midi%12))) ko++; });
 ok(!ko,'grille, carte en arpège 7e : les rafales ne prennent que les notes de l\'accord en cours');
 Object.assign(R.etat,{matiere:"gamme"});
 ok(/v(1699|1[7-9]\d\d) · /.test(d.body.innerHTML),'badge ≥ v1699');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
