// v1680 — interrupteur « Note en tête » : grilles à 1 ou 2 accords, une forme par mesure, monte puis redescend, formes hors gamme sautées.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 ok(typeof w.eval('typeof _ntMesure')==="string" && w.eval('typeof _ntMesure')==="function",'la rythmique passe par _ntMesure');
 const G=w.eval('STYLE_FAMILIES').flatMap(f=>f.grids), gr=G.find(g=>g.id==="fus-mineur-tiroirs-la"), long=G.find(g=>new Set(g.chords.map(c=>c.name)).size>3);
 ok(w._nt.grilleOk(gr) && !w._nt.grilleOk(long),'proposé sur « Le mineur à tiroirs », pas sur une grille de 4 accords');
 w._nt.etat.cordes="aigu";
 const [dor,eol,phr,dm9]=gr.chords;
 const A=w._nt.formesPour(dor,gr), E=w._nt.formesPour(eol,gr), P=w._nt.formesPour(phr,gr);
 ok(A.length===7 && E.length<7 && E.every(a=>a.midis.every(m=>m%12!==6)),'La m7 dorien : 7 formes ; éolien : la 13 (Fa#) sautée');
 ok(P.every(a=>a.midis.every(m=>m%12!==11)),'phrygien : pas de Si (9 naturelle) ');
 const hauts=[...Array(12).keys()].map(b=>w._nt.pourAccord(dor,gr,b)).map(m=>m[3]);
 const monte=hauts.slice(0,7).every((h,i)=>i===0||h>hauts[i-1]), descend=hauts.slice(6,12).every((h,i)=>i===0||h<hauts[5+i]);
 ok(monte && descend,'une forme par mesure : la note du haut monte 7 mesures puis redescend');
 const orig=[57,64,67,72];
 w.eval('_gridNtOn=false'); ok(w._ntMesure(gr,dor,3,orig)===orig,'interrupteur OFF : la forme de la grille');
 w.eval('_gridNtOn=true'); if(SAB) w._nt.pourAccord=()=>null; const m=w._ntMesure(gr,dor,3,orig);
 ok(m!==orig && m.length===4 && m[3]===hauts[3],'interrupteur ON : la forme de la mesure');
 const do7=w._ntMesure(gr,{name:"E",scale:"E:0"},2,orig); ok(do7===orig,'un accord sans 7 (Mi) reste joué comme avant');
 const box=w.document.createElement('div'); w._rgcInterrupteurs(gr,box);
 ok([...box.querySelectorAll('.grid-toggle')].some(b=>/Note en tête/.test(b.textContent)),'bouton « Note en tête » dans les interrupteurs de la grille');
 ok(+(w.document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]>=1680,'badge ≥ v1680');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); process.exit(fail?1:0); },1800);
