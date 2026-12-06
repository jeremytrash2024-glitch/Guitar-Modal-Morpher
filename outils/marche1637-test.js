// v1637 — « L'arpège qui marche » : Solo et Phrase qui se répondent, un accord chacun, après un tour de basse seule
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window;
 const gr=w.eval('(()=>{let g=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="jz-basse-marche") g=x; })); return g;})()');
 ok(!!gr,'grille trouvée');
 ok(gr.intro===1 && gr.soloAuto===true,'1 tour de basse seule, Solo allumé d\'office');
 const C=gr.chords, debut=[0]; C.forEach(c=>debut.push(debut[debut.length-1]+c.beats));
 const gtr=[0,2,4], sax=[1,3,5];
 ok(gtr.every(i=>C[i].soloEcrit&&C[i].soloEcrit.length&&C[i].soloEcrit2&&C[i].soloEcrit2.length) && sax.every(i=>!(C[i].soloEcrit||[]).length&&!(C[i].soloEcrit2||[]).length),'guitare sur Mi m7, Ré 7, Do maj7 aux deux tours, muette ailleurs');
 const PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11};
 const pc=n=>PC[n.replace(/\d+$/,'')], midi=n=>pc(n)+12*(1+parseInt(n.match(/\d+$/)[0]));
 w.__gr0=gr; const gamme=c=>{ w.__c=c; return w.eval('_phraseGammePcs(__gr0,__c)')||[]; };
 for(const [nom,ph] of [['tour 1',gr.phrase],['tour 2',gr.phrase2]]){
   const dans=ph.every(([n,t,d])=>{ const i=debut.findIndex((b,k)=>t>=b&&t<debut[k+1]); return sax.includes(i) && t+d<=debut[i+1]+1e-6; });
   ok(ph.length>0 && dans,'Phrase '+nom+' : le sax ne joue que sur La m7, Sol maj7, Si 7, sans déborder');
   ok(ph.every(([n,t])=>{ const i=debut.findIndex((b,k)=>t>=b&&t<debut[k+1]); return gamme(C[i]).includes(pc(n)); }),'Phrase '+nom+' : toutes les notes dans le mode de l\'accord');
 }
 for(const k of ['soloEcrit','soloEcrit2']){
   ok(gtr.every(i=>C[i][k].every(([b,n,d])=>gamme(C[i]).includes(pc(n)) && b+d<=C[i].beats+1e-6)),k+' : notes dans le mode, sans déborder sur l\'accord du sax');
 }
 const tous=[...gtr.flatMap(i=>[...C[i].soloEcrit,...C[i].soloEcrit2].map(e=>e[1])),...gr.phrase.map(e=>e[0]),...gr.phrase2.map(e=>e[0])];
 const basseMax=Math.max(...C.flatMap(c=>[...c.basseLigne,...c.basseLigne2].map(e=>e[1])));
 ok(Math.min(...tous.map(midi))>=midi('E4'),'Solo et Phrase au-dessus de Mi4 : la contrebasse reste libre en dessous (plus aiguë : +'+basseMax+' demi-tons)');
 const nb=[...gtr.flatMap(i=>[C[i].soloEcrit.length,C[i].soloEcrit2.length])];
 ok(Math.min(...nb)<=3 && Math.max(...nb)>=5,'aéré : parfois 3 notes, parfois 5 ('+nb.join(',')+')');
 ok(C[0].soloEcrit[C[0].soloEcrit.length-1][1]==="B4" && gr.phrase[0][0]==="C5",'la guitare finit sur Si, le sax entre un demi-ton au-dessus');
 // moteur : pendant l'intro, ni Solo ni Phrase
 w.eval('window.__s=[]; window.__p=[]; _soloEcritBar=function(ch){ window.__s.push(ch.soloEcrit); return []; }; _phraseNote=function(m){ window.__p.push(m); }; _gridSoloOn=true; _soloMode="ecrit"; initAudio=()=>{}; _phraseBus=()=>({gain:{value:1}}); _swingLag=()=>0;');
 try{ w.eval('if(typeof audioCtx==="undefined"||!audioCtx){ audioCtx={currentTime:0,createGain(){return{gain:{value:1,cancelScheduledValues(){},setValueAtTime(){}},connect(){}}},destination:{}}; }'); }catch(e){}
 w.__gr=gr;
 const solo=i=>{ w.__s=[]; w.eval('_scheduleSoloBar(0,__gr.chords['+(i%6)+'],__gr,'+i+',0,4,0.6,0)'); return w.__s.length?w.__s[0]:null; };
 const phr=i=>{ w.__p=[]; w.eval('_phrasePlanifier(__gr,'+i+',0,8,0.6)'); return w.__p.length; };
 ok(solo(0)===null && solo(2)===null && phr(1)===0 && phr(5)===0,'1er tour : la guitare et le sax se taisent');
 ok(solo(6)===C[0].soloEcrit && phr(7)>0 && solo(7)===null,'2e tour : guitare sur Mi m7, sax sur La m7');
 const s12=solo(12); ok(s12 && s12.length===C[0].soloEcrit2.length && s12[0][1]==="E4",'3e tour : la variante, Mi m7 monté comme la basse');
 ok(/doc.*|/.test('') && /se répondent/.test(gr.desc) && !/Pas de Solo/.test(gr.desc),'description à jour');
 ok(gamme(C[5]).join()===[11,0,3,4,6,7,9].join(),'Si 7 : Si phrygien dominant (Si Do Ré# Mi Fa# Sol La), plus Mi phrygien dominant');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
},1500);
