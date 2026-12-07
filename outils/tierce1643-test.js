// v1643 — « La tierce en dessous » : guitare et sax se répondent, un accord chacun, même arpège ; rôles inversés au 2e tour (choix de Jérémy)
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const load=f=>new JSDOM(require('fs').readFileSync(f,'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const dom=load(process.argv[2]), ref=process.argv[3]?load(process.argv[3]):null;
setTimeout(()=>{ const w=dom.window;
 const get=W=>{let g=null; W.eval('STYLE_FAMILIES').forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="jz-tierce-dessous") g=x; })); return g;};
 const gr=get(w); ok(!!gr,'grille trouvée'); const C=gr.chords;
 const PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,Bb:10,B:11}, pc=n=>PC[n.replace(/\d+$/,'')], midi=n=>pc(n)+12*(1+parseInt(n.match(/\d+$/)[0]));
 const Q={maj7:[0,4,7,11],m7:[0,3,7,10],m7b5:[0,3,6,10]}, arp=c=>{const m=c.arpJoue.match(/^([A-G][#b]?)(.*)$/); return Q[m[2]].map(i=>(PC[m[1]]+i)%12);};
 ok(!gr.soloTour2Muet,'la guitare ne se tait plus au 2e tour');
 const G1=C.map((c,k)=>(c.soloEcrit||[]).length>0), G2=C.map(c=>(c.soloEcrit2||[]).length>0);
 ok(G1.every((v,k)=>v===(k%2===0)),'tour 1 : la guitare joue Ré m7, Do 6/9, Do 7… (un accord sur deux)');
 ok(G2.every((v,k)=>v===(k%2===1)),'tour 2 : la guitare joue les autres accords');
 if(ref){ const g0=get(ref.window);
   ok(C.every((c,k)=>JSON.stringify(k%2?c.soloEcrit2:c.soloEcrit)===JSON.stringify(g0.chords[k].soloEcrit)),'les phrases de guitare sont celles de v1642, chacune jouée une fois');
   ok(JSON.stringify(C.map(c=>[c.name,c.arpJoue,c.voicing,c.basseLigne]))===JSON.stringify(g0.chords.map(c=>[c.name,c.arpJoue,c.voicing,c.basseLigne])),'accords, arpèges, doigtés et basse inchangés'); }
 const acc=t=>Math.floor(t/8);
 for(const [nom,ph,sax] of [['tour 1',gr.phrase,[1,3,5,7,9,11]],['tour 2',gr.phrase2,[0,2,4,6,8,10]]]){
   const par={}; ph.forEach(e=>{(par[acc(e[1])]=par[acc(e[1])]||[]).push(e);});
   ok(JSON.stringify(Object.keys(par).map(Number))===JSON.stringify(sax),nom+' : le sax joue seulement là où la guitare se tait');
   ok(ph.every(e=>acc(e[1])===acc(e[1]+e[2]-1e-6)),nom+' : aucune note du sax ne déborde sur l\'accord de la guitare');
   ok(ph.every(e=>e[1]%1!==0 ? true : arp(C[acc(e[1])]).includes(pc(e[0]))),nom+' : sur chaque temps, le sax joue une note de l\'arpège de la leçon');
   ok(ph.every((e,i)=>arp(C[acc(e[1])]).includes(pc(e[0])) || (e[1]%1===0.5 && e[2]===0.5 && (!ph[i+1] || acc(ph[i+1][1])!==acc(e[1]) || Math.abs(midi(ph[i+1][0])-midi(e[0]))===1))),nom+' : notes voisines à contretemps, résolues d\'un demi-ton');
   const sig=Object.values(par).map(a=>a.map(e=>(e[1]%8)+':'+e[2]).join(' '));
   ok(new Set(sig).size===6,nom+' : six rythmes différents pour le sax');
   ok(ph.every(e=>midi(e[0])>=61 && midi(e[0])<=81),nom+' : sax entre Do#4 et La5');
 }
 // passages de relais : une approche finale se résout sur la 1re note de l'autre voix
 const voix=k=>[...(gr.phrase.filter(e=>acc(e[1])===k).map(e=>[e[1]%8,e[0],e[2]])),...(C[k].soloEcrit||[])];
 const voix2=k=>[...(gr.phrase2.filter(e=>acc(e[1])===k).map(e=>[e[1]%8,e[0],e[2]])),...(C[k].soloEcrit2||[])];
 let relais=true; for(const V of [voix,voix2]) for(let k=0;k<12;k++){ const a=V(k), nb=V((k+1)%12); if(!a.length||!nb.length) continue; const l=a[a.length-1]; if(!arp(C[k]).includes(pc(l[1])) && ![1,11].includes(((midi(nb[0][1])-midi(l[1]))%12+12)%12)) relais=false; }
 ok(relais,'une approche en fin d\'accord se pose (à l\'octave près) un demi-ton à côté de la note d\'entrée de l\'autre voix');
 ok(/se répondent, un accord chacun/.test(gr.desc) && !/le sax chante sur toute la grille/.test(gr.desc),'description à jour');
 ok(/v16(4[3-9]|[5-9][0-9]) · /.test(w.document.getElementById('versionBadge').textContent),'badge v1643');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
},1800);
