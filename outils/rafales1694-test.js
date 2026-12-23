// v1694 — carte « Rafales » (Chris Brooks) : 3 notes par corde, paliers 3/5/7 notes + l'arrivée à vitesse fixe, une mesure de silence.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
let html=require('fs').readFileSync(process.argv[2],'utf8');
if(SAB) html=html.replace('const c=s+Math.floor(i/3);','const c=s+Math.floor(i/2);');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 const R=w._raf; ok(!!R,'module Rafales présent'); if(!R) throw new Error('absent');
 const carte=d.getElementById('homeRafales'); ok(!!carte,'carte ⚡ Rafales à l\'accueil');
 const tete=d.getElementById('homeTete'); ok(carte && tete && tete.nextElementSibling===carte,'dans S\'entraîner, juste après Chaque note en tête');
 const B=R.bloc({ton:"A",mode:1,corde:1,pos:0});
 ok(B.map(x=>x.corde+":"+x.fret).join()==="1:12,1:14,1:15,2:12,2:14,2:16,3:12,3:14,3:16",'La dorien, cordes La-Ré-Sol : 12-14-15 · 12-14-16 · 12-14-16');
 // tout le catalogue : 3 notes par corde, dans la gamme, jamais de corde à vide, cases ≤ 17, écart ≤ 4 sur une corde
 let mauvais=0;
 w.eval('NOTES').forEach(t=>{ for(let m=0;m<7;m++) for(let c=0;c<4;c++) for(let p=0;p<7;p++){ const X=R.bloc({ton:t,mode:m,corde:c,pos:p});
   const pcs=new Set(R.modeIv(m).map(i=>(w.eval('NOTES').indexOf(t)+i)%12));
   const parCorde=[c,c+1,c+2].map(k=>X.filter(x=>x.corde===k));
   if(X.length!==9 || parCorde.some(a=>a.length!==3) || !X.every(x=>pcs.has(x.midi%12) && x.fret>=1 && x.fret<=17) || parCorde.some(a=>Math.max(...a.map(x=>x.fret))-Math.min(...a.map(x=>x.fret))>4)
      || X.some((x,i)=>i && x.midi<=X[i-1].midi)) mauvais++; } });
 ok(mauvais===0,'12 toniques × 7 modes × 4 jeux de cordes × 7 départs : 3 notes par corde, dans le mode, cases 1 à 17 ('+mauvais+' faux)');
 ok([1,2,3].map(p=>R.rafale({palier:p}).length).join()==="4,6,8",'paliers : 3, 5, 7 notes + l\'arrivée');
 const desc=R.rafale({palier:1,sens:-1}).map(x=>x.midi), monte=R.bloc().map(x=>x.midi);
 ok(desc.join()===monte.slice(5).reverse().join(),'en descendant, la rafale part du haut');
 const C1=R.calendrier({palier:1,tempo:80}), C3=R.calendrier({palier:3,tempo:80}), dx=60/80/4;
 const rapides=C3.notes.filter(x=>!x.arrivee);
 ok(rapides.every((x,i)=>Math.abs(x.t-i*dx)<1e-9),'notes rapides en double-croches (même vitesse à tous les paliers)');
 ok(Math.abs(C1.notes[1].t-C3.notes[1].t)<1e-9,'palier 1 et palier 3 à la même vitesse');
 const a=C3.notes[C3.notes.length-1]; ok(a.arrivee && a.d>2*dx && a.t+a.d<=4*60/80+1e-9,'l\'arrivée tient jusqu\'à la barre');
 ok(Math.abs(C1.cycle-8*60/80)<1e-9 && C1.notes.every(x=>x.t+x.d<=4*60/80+1e-9),'puis une mesure de silence');
 R.ouvrir(); ok(!d.getElementById('rfPanel').classList.contains('hidden') && d.querySelectorAll('#rfManche .rf-pt').length===9,'la carte s\'ouvre, 9 pastilles sur le manche');
 ok(d.querySelectorAll('#rfManche .rf-pt[data-i]:not([data-i="-1"])').length===R.rafale().length,'pastilles pleines = la rafale');
 ok(/v(169[4-9]|1[7-9]\d\d) · /.test(d.body.innerHTML),'badge ≥ v1694');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
