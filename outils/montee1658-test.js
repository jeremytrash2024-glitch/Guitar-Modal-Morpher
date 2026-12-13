// v1658 — « Montée jazz » : 2e tour différent. Tour 1 : sax mesures 1-4, guitare 5-8 (inchangé).
// Tour 2 : guitare mesures 1-4 (soloEcrit2), sax 5-8 (phrase2), autres notes, finit sur Do. node outils/montee1658-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="jz-montee-jazz")'); const C=gr.chords;
 if(SAB) gr.phrase2=gr.phrase;
 const PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11}, MM=[0,2,3,5,7,9,11], pc=n=>PC[n.replace(/\d+$/,'')];
 const DEB=[0,4,8,12,16,18,20,24], TONS={Dm7:[2,5,9,0],G7:[7,11,2,5],CmMaj7:[0,3,7,11],Cm6:[0,3,7,9]};
 ok(Array.isArray(gr.phrase2) && gr.phrase2.length>0,'le sax a une Phrase de 2e tour');
 ok(gr.phrase2.every(([n,t,d])=>t>=16-1e-6 && t+d<=32+1e-6),'au 2e tour, le sax joue les mesures 5 à 8');
 ok(C.every(c=>Array.isArray(c.soloEcrit2)),'chaque accord dit ce que la guitare joue au 2e tour');
 ok(C.slice(0,4).every(c=>c.soloEcrit2.length>0) && C.slice(4).every(c=>c.soloEcrit2.length===0),'au 2e tour, la guitare ouvre (mesures 1 à 4) et se tait ensuite');
 ok(C.every(c=>c.soloEcrit2.every(([b,n,d])=>b+d<=c.beats+1e-6)),'la guitare ne déborde pas sur l\'accord suivant');
 const tout=[...gr.phrase2.map(e=>e[0]),...C.flatMap(c=>c.soloEcrit2.map(e=>e[1]))];
 ok(tout.filter(n=>!MM.includes(pc(n))).length<=6,'2e tour : Do mineur mélodique (v1660 : plus des approches chromatiques, vérifiées par montee1660-test.js)');
 // temps forts (temps entiers) sur une note de l'accord ou la couleur du mode (b13 sur Sol 7)
 const accA=t=>{ let k=DEB.length-1; while(DEB[k]>t+1e-6) k--; return C[k]; };
 const fortsP=gr.phrase2.filter(([n,t])=>Math.abs(t-Math.round(t))<1e-6 && Math.round(t)%2===0).filter(([n,t])=>{ const c=accA(t); return !(TONS[c.name].includes(pc(n)) || (c.name==='G7'&&pc(n)===3)); });
 ok(fortsP.length===0,'sax : les temps forts tombent sur l\'accord '+JSON.stringify(fortsP));
 ok(JSON.stringify(gr.phrase2.map(e=>e[0]))!==JSON.stringify(gr.phrase.map(e=>e[0])) && JSON.stringify(C.slice(0,4).map(c=>c.soloEcrit2.map(e=>e[1])))!==JSON.stringify(C.slice(4).map(c=>c.soloEcrit.map(e=>e[1]))),'le 2e tour ne répète pas le 1er');
 ok(gr.phrase2.some(e=>e[0]==='B4') && gr.phrase2.some(e=>e[0]==='A4') && gr.phrase2[gr.phrase2.length-1][0]==='C5','le sax garde le Si → La et finit sur Do');
 ok(C[2].soloEcrit2.some(e=>e[1]==='B4') && C[3].soloEcrit2.some(e=>/^A\d$/.test(e[1])),'la guitare aussi : Si sur Do m(maj7), La sur Do m6');
 ok(/seule la corde de Ré bouge/.test(gr.desc) && /au 2e, la guitare ouvre et le sax répond/.test(gr.desc),'description juste');
 ok(/v16(5[8-9]|[6-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1658');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
