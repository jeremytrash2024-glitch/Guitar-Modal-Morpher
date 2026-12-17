// v1717 — les arpèges ★ de l'outil Arpèges apparaissent dans « Qualité » du manche de la grille, et s'y dessinent sur la fondamentale de l'accord.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace('if(P) return {pcs:new Set(Object.keys(P.labels)','if(false) return {pcs:new Set(Object.keys(P.labels)');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{};
  w.localStorage.setItem('gmmArpPerso',JSON.stringify([{k:'p1',nom:'m9',iv:[0,2,3,7,10]}])); }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 w.eval('enterApp(); var __g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-sowhat"); _loadGridOntoBoard(__g); renderGridChords(__g); _activeGrid=__g; _gridAudibleIdx=0; _fbArpMode=2; _fbArpDepuis=0; _fbArpExt=4; _fbArpQual="auto"; _syncArpBtn(); renderFretboard();');
 const N=w.eval('NOTES'), pcs=()=>{ const a=w.eval('_fbArpCourant()'); return a?[...a.pcs].map(p=>N[p]).sort().join(' '):''; }, labs=()=>[...new Set([...d.querySelectorAll('#board g.note-hit text')].map(t=>t.textContent))].sort().join(' ');
 const q=d.getElementById('boardQualSel'), opts=()=>[...q.options].map(o=>o.textContent);
 ok(opts().includes('Qualité : ★ m9'),'« Qualité : ★ m9 » dans le menu ('+q.options.length+' choix)');
 q.value='p1'; q.dispatchEvent(new w.Event('change'));
 ok(pcs()==="A C D E F",'★ m9 sur Ré m11 : Ré Mi Fa La Do — '+pcs());
 ok(labs()==="5 9 R b3 b7",'pastilles R 9 b3 5 b7 — '+labs());
 ok(w.localStorage.getItem('gmmArpQual')==='p1','gardé au rechargement');
 // un nouvel arpège gardé dans l'outil arrive dans le menu
 w.localStorage.setItem('gmmArpPerso',JSON.stringify([{k:'p1',nom:'m9',iv:[0,2,3,7,10]},{k:'p2',nom:'7(b9,#11)',iv:[0,1,4,6,7,10]}])); w.eval('_syncArpBtn()');
 ok(opts().includes('Qualité : ★ 7(b9,#11)'),'un ★ ajouté ensuite arrive dans le menu');
 q.value='p2'; q.dispatchEvent(new w.Event('change')); ok(labs()==="#11 3 5 R b7 b9",'★ 7(b9,#11) : '+labs());
 // effacé dans l'outil : le menu le retire et repasse en auto
 w.localStorage.setItem('gmmArpPerso',JSON.stringify([{k:'p1',nom:'m9',iv:[0,2,3,7,10]}])); w.eval('_syncArpBtn(); renderFretboard();');
 ok(!opts().includes('Qualité : ★ 7(b9,#11)') && q.value==='auto' && w.eval('_fbArpQual')==='auto','★ effacé : retiré du menu, retour à « auto »');
 ok(opts().filter(t=>/★ m9/.test(t)).length===1,'pas de doublon dans le menu');
}catch(e){ console.log('FAIL exception',e.message); fail++; }
console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); },1500);
