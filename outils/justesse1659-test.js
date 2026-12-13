// v1659 — « Montée jazz » : justesse avec basse, nappe et chœurs. node outils/justesse1659-test.js essai/complet.html [sabotage]
// Mesures (outils/justesse-symbolique.py, spectre-couches.py, couches.py) dans docs/ETAT.md, journal du 13/12.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="jz-montee-jazz")'); if(SAB) delete gr.fondamentale;
 // basse : la fondamentale de l'accord, pas la note grave du doigté (Sol 7 10-x-9-10-8-x a le Ré en bas)
 const T=[40,45,50,55,59,64]; const grave=v=>Math.min(...v.split('-').map((x,i)=>x==='x'?999:T[i]+ +x));
 const racine={Dm7:2,G7:7,CmMaj7:0,Cm6:0};
 const bas=gr.chords.map(c=>{ const b=w._basseRegistre(grave(c.voicing)-12); return (gr.fondamentale==="nom" ? w._bassDepuisNom(c,b) : b)%12; });
 ok(gr.chords.every((c,i)=>bas[i]===racine[c.name]),'la basse part de la fondamentale de chaque accord ('+bas.join(' ')+')');
 ok(gr.nappeAccord===true,'la nappe joue les notes du doigté (plus de La sur Do m(maj7), plus de Ré + Mi♭ collés sur Do m6)');
 ok(gr.basseHarmoniques<=-24,'harmoniques de contrebasse discrètes (plus de Mi contre le Mi♭)');
 ok(gr.rythmeDb===16 && gr.basseDb===13 && gr.phraseDb===2 && gr.soloDb===9.5,'niveaux mesurés : rythmique devant, Solo et sax juste dessous, basse en dessous');
 // la nappe = les notes du doigté : aucune paire de notes à un demi-ton
 const pcs=v=>v.split('-').map((x,i)=>x==='x'?null:(T[i]+ +x)).filter(x=>x!==null).sort((a,b)=>a-b);
 ok(gr.chords.every(c=>{ const p=pcs(c.voicing); return p.every((x,i)=>i===0||x-p[i-1]!==1); }),'aucun demi-ton collé dans les accords joués');
 ok(/v16(59|[6-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1659');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
