// v1638 — « L'accent qui glisse » : le sax répond en passant, un accord sur deux, sans toucher aux croches de la guitare
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const load=f=>new JSDOM(require('fs').readFileSync(f,'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const dom=load(process.argv[2]), ref=process.argv[3]?load(process.argv[3]):null;
setTimeout(()=>{ const w=dom.window;
 const get=W=>{let g=null; W.eval('STYLE_FAMILIES').forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="fus-accent-glisse") g=x; })); return g;};
 const gr=get(w); ok(!!gr,'grille trouvée');
 if(ref){ const g0=get(ref.window); ok(JSON.stringify(gr.chords.map(c=>[c.soloEcrit,c.soloEcrit2,c.voicing,c.scale]))===JSON.stringify(g0.chords.map(c=>[c.soloEcrit,c.soloEcrit2,c.voicing,c.scale])),'les croches de la guitare, les doigtés et les gammes ne bougent pas'); }
 const C=gr.chords, debut=[0]; C.forEach(c=>debut.push(debut[debut.length-1]+c.beats));
 w.__g=gr; const gamme=c=>{ w.__c=c; return w.eval('_phraseGammePcs(__g,__c)')||[]; };
 const PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11}, pc=n=>PC[n.replace(/\d+$/,'')], midi=n=>pc(n)+12*(1+parseInt(n.match(/\d+$/)[0]));
 const acc=t=>debut.findIndex((b,k)=>t>=b&&t<debut[k+1]);
 for(const [nom,ph,attendus] of [['1er tour',gr.phrase,[1,3,5]],['2e tour',gr.phrase2,[0,2,4]]]){
   const par={}; ph.forEach(e=>{ const i=acc(e[1]); (par[i]=par[i]||[]).push(e); });
   ok(JSON.stringify(Object.keys(par).map(Number))===JSON.stringify(attendus),nom+' : le sax répond sur les accords '+attendus.map(i=>C[i].name).join(', ')+' seulement');
   ok(Object.values(par).every(a=>a.length>=2&&a.length<=4),nom+' : réponses courtes (2 à 4 notes)');
   ok(Object.entries(par).every(([i,a])=>a.every(e=>e[1]>=debut[+i]+5-1e-6)),nom+' : en fin d\'accord, après les 5 premiers temps');
   ok(ph.every(e=>gamme(C[acc(e[1])]).includes(pc(e[0]))),nom+' : notes dans le mode de l\'accord');
   ok(Object.entries(par).every(([i,a])=>{ const l=a[a.length-1], j=(+i+1)%C.length; return gamme(C[j]).includes(pc(l[0])) && l[1]+l[2]>debut[+i+1]; }),nom+' : la note tenue tombe sur l\'accord suivant, dans son mode');
   ok(ph.every(e=>!(e[2]>3)),nom+' : plus de notes tenues tout l\'accord');
 }
 const haut=Math.max(...C.flatMap(c=>[...c.soloEcrit,...c.soloEcrit2].map(e=>midi(e[1]))));
 const sax=[...gr.phrase,...gr.phrase2].map(e=>midi(e[0]));
 ok(sax.filter(m=>m>=haut).length/sax.length>=0.7,'le sax reste surtout au-dessus de la guitare ('+sax.filter(m=>m>=haut).length+'/'+sax.length+')');
 ok(/répond en passant/.test(gr.desc) && !/tient une note par accord/.test(gr.desc),'description à jour');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
},1800);
