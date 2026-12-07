// v1644 — « La tierce en dessous » : 3e tour, le sax chante seul (phrase3), la guitare se tait ; les autres grilles gardent leurs deux tours
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const load=f=>new JSDOM(require('fs').readFileSync(f,'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const dom=load(process.argv[2]), ref=process.argv[3]?load(process.argv[3]):null;
setTimeout(()=>{ const w=dom.window;
 const get=(W,id)=>{let g=null; W.eval('STYLE_FAMILIES').forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id===id) g=x; })); return g;};
 const gr=get(w,"jz-tierce-dessous"); ok(!!gr && Array.isArray(gr.phrase3) && gr.phrase3.length>40,'phrase3 présente');
 w.__g=gr; const ph=v=>w.eval('_phraseDeBrut(__g,'+v+')').length;
 ok(ph(0)===gr.phrase.length && ph(1)===gr.phrase2.length && ph(2)===gr.phrase3.length && ph(3)===gr.phrase.length && ph(5)===gr.phrase3.length,'le sax suit le cycle phrase → phrase2 → phrase3 → phrase…');
 if(ref){ const g0=get(ref.window,"jz-tierce-dessous"); ok(JSON.stringify([gr.phrase,gr.phrase2])===JSON.stringify([g0.phrase,g0.phrase2]),'tours 1 et 2 inchangés'); ok(JSON.stringify(gr.chords)===JSON.stringify(g0.chords),'accords et phrases de guitare inchangés'); }
 // moteur du Solo : quel texte la guitare joue à chaque tour
 w.eval('var __vu=[]; _soloEcritBar=function(c){ __vu.push(JSON.stringify(c.soloEcrit||[])); return []; }; _gridSoloOn=true; _soloMode="ecrit";');
 const joue=(g,idx)=>{ w.__g2=g; w.eval('__vu=[]'); try{ w.eval('_scheduleSoloBar(0,__g2.chords['+(idx%g.chords.length)+'],__g2,'+idx+',0,4,0.8,0)'); }catch(e){} return w.eval('__vu.slice()'); };
 const n=gr.chords.length;
 ok(JSON.stringify(joue(gr,0))===JSON.stringify([JSON.stringify(gr.chords[0].soloEcrit)]),'tour 1 : la guitare joue Ré m7');
 ok(JSON.stringify(joue(gr,n+1))===JSON.stringify([JSON.stringify(gr.chords[1].soloEcrit2)]),'tour 2 : la guitare joue Sol 7 (soloEcrit2)');
 ok(joue(gr,2*n).length===0 && joue(gr,2*n+1).length===0,'tour 3 : la guitare se tait');
 ok(JSON.stringify(joue(gr,3*n))===JSON.stringify([JSON.stringify(gr.chords[0].soloEcrit)]),'tour 4 : on recommence comme au tour 1');
 const autre=get(w,"jz-basse-marche"), m=autre.chords.length, i0=autre.intro|0;
 ok(JSON.stringify(joue(autre,(i0+1)*m))===JSON.stringify([JSON.stringify(autre.chords[0].soloEcrit2)]) && JSON.stringify(joue(autre,(i0+2)*m))===JSON.stringify([JSON.stringify(autre.chords[0].soloEcrit)]),'grille à deux tours (L\'arpège qui marche) : inchangée');
 w.__g=autre; ok(w.eval('_phraseDeBrut(__g,2)').length===autre.phrase.length,'sa Phrase garde le cycle de deux tours');
 ok(/Au 3e tour, la guitare se tait et le sax chante seul/.test(gr.desc),'description à jour');
 ok(/v16(4[4-9]|[5-9][0-9]) · /.test(w.document.getElementById('versionBadge').textContent),'badge v1644');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
},1800);
