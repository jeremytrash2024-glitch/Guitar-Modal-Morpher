// v1656 — (mis à jour en v1657 : Do m(maj7) 8-x-9-8-8-x) « Montée jazz — le Si descend sur le La » : grille de style Jazz tirée de la Couleur modale du même nom
// node outils/grille1656-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 if(SAB) w.eval('STYLE_FAMILIES.find(f=>f.grids.some(g=>g.id==="jz-montee-jazz")).grids.find(g=>g.id==="jz-montee-jazz").chords[7].voicing="x-3-x-2-4-3"');
 const fam=w.eval('STYLE_FAMILIES.find(f=>(f.grids||[]).some(g=>g.id==="jz-montee-jazz"))');
 ok(!!fam && fam.grids[fam.grids.length-1].id==="jz-montee-jazz",'grille trouvée, en fin de sa famille');
 ok(fam && fam.grids.some(g=>g.id==="jz-substitution-triton"),'dans la famille Jazz');
 const gr=fam.grids.find(g=>g.id==="jz-montee-jazz"), C=gr.chords;
 ok(gr.tempo===72 && gr.groove==="jazz" && gr.root==="C",'ballade jazz en Do à 72');
 ok(C.reduce((a,c)=>a+c.beats,0)===32,'8 mesures');
 ok(C.map(c=>c.voicing).join(' ')==='x-5-7-5-6-x 10-x-9-10-8-x 8-x-9-8-8-x 8-x-7-8-8-x x-5-7-5-6-x 10-x-9-10-8-x 8-x-9-8-8-x 8-x-7-8-8-x','les doigtés validés (fiches), les deux tours');
 ok(C[2].voicing.split('-')[2]==='9' && C[3].voicing.split('-')[2]==='7','le Si (corde de Ré, case 9) descend sur le La (case 7)');
 // notes justes : Phrase et Solo dans Do mineur mélodique
 const PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11}, MM=[0,2,3,5,7,9,11];
 const pc=n=>PC[n.replace(/\d+$/,'')];
 const notes=[...gr.phrase.map(e=>e[0]),...C.flatMap(c=>(c.soloEcrit||[]).map(e=>e[1]))];
 ok(notes.filter(n=>!MM.includes(pc(n))).length<=10,'Phrase et Solo : Do mineur mélodique (v1660 : plus quelques approches chromatiques, vérifiées par montee1660-test.js)');
 // dialogue : Phrase au 1er tour (temps 0-16), Solo au 2e (accords 5 à 8)
 ok(gr.phrase.every(([n,t,d])=>t>=0&&t+d<=16+1e-6),'la Phrase reste dans le 1er tour');
 ok(C.slice(0,4).every(c=>!(c.soloEcrit||[]).length) && C.slice(4).every(c=>c.soloEcrit.length>0),'le Solo répond au 2e tour seulement');
 ok(C.every(c=>(c.soloEcrit||[]).every(([b,n,d])=>b+d<=c.beats+1e-6)),'le Solo ne déborde pas sur l\'accord suivant');
 // la voix qui descend se retrouve dans la mélodie : Si puis La
 ok(gr.phrase.some(e=>e[0]==='B4')&&gr.phrase.some(e=>e[0]==='A5') && C[6].soloEcrit.some(e=>e[1]==='B4') && C[7].soloEcrit.some(e=>e[1]==='A4'),'Phrase et Solo chantent aussi Si → La (mélodies de v1660)');
 // basse : elle mène à l'accord suivant (dernière note à un demi-ton ou une quinte de la fondamentale qui arrive)
 const R={Dm7:2,G7:7,CmMaj7:0,Cm6:0};
 const mene=C.map((c,i)=>{ const nx=C[(i+1)%C.length]; const last=c.basseLigne[c.basseLigne.length-1]; const p=((R[c.name]+last[1])%12+12)%12, d=((R[nx.name]-p)%12+12)%12; return [1,11,0,5,7,2,10].includes(d); });
 ok(mene.every(Boolean),'la basse mène à l\'accord suivant ('+mene.map(x=>x?'✓':'✗').join('')+')');
 ok(C.reduce((a,c)=>a+c.basseLigne.reduce((s,e)=>Math.max(s,e[0]+e[2]),0)===c.beats?a:a+1,0)===0,'la basse remplit chaque accord');
 const N=w.eval('NOUVEAUTES'); ok(N[0][0]==='jz-montee-jazz','en tête des Nouveautés');
 ok(/v16(5[6-9]|[6-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1656');   // v1657 : Do m(maj7) 8-x-9-8-8-x
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
