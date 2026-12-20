// v1705 — arpèges superposés (Jack Gardiner) sur le manche de la grille : depuis la 3, la 5, la 7 de l'accord → 9, 11, 13.
// v1731 : So What en quartes a maintenant un arpège fixé (arpJoue) ; on le retire ici pour tester le menu sur Ré m11.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace('const ton=[0,2,4,6].map(j=>L[(_fbArpDepuis+j)%7])','const ton=[0,2,4,6].map(j=>L[(j)%7])');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 w.eval('enterApp(); var __g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-sowhat"); __g.chords.forEach(c=>{ delete c.arpJoue; }); _loadGridOntoBoard(__g); renderGridChords(__g); _activeGrid=__g; _gridAudibleIdx=0; _fbArpMode=0; _fbArpDepuis=0; _syncArpBtn(); renderFretboard();');
 const btn=d.getElementById('boardDepuisBtn'); ok(!!btn,'bouton « Arpège depuis »'); ok(btn && btn.style.display==="none",'caché quand le manche montre la gamme');
 w.eval('_fbArpMode=2; _syncArpBtn(); renderFretboard();'); ok(btn.style.display==="" && /depuis : R/.test(btn.options[btn.selectedIndex].textContent),'visible avec l\'arpège : « Arpège depuis : R »');
 const N=w.eval('NOTES'), pcs=()=>{ const a=w.eval('_fbArpCourant()'); return [...a.pcs].map(p=>N[p]).sort().join(' '); };
 btn.value='2'; btn.dispatchEvent(new w.Event('change')); ok(pcs()==="A C E F" && /depuis : 3/.test(btn.options[btn.selectedIndex].textContent),'Ré m11, depuis la 3 : Fa La Do Mi (b3 5 b7 9)');
 btn.value='4'; btn.dispatchEvent(new w.Event('change')); ok(pcs()==="A C E G",'depuis la 5 : La Do Mi Sol (5 b7 9 11)');
 btn.value='6'; btn.dispatchEvent(new w.Event('change')); ok(pcs()==="B C E G",'depuis la 7 : Do Mi Sol Si (b7 9 11 13)');
 const labs=[...d.querySelectorAll('#board g.note-hit text')].map(t=>t.textContent); ok(labs.length && labs.every(l=>["b7","9","11","13"].includes(l)),'étiquettes : b7 9 11 13 ('+[...new Set(labs)].join(' ')+')');
 ok(/(Do maj7|Cmaj7) depuis la 7/.test(d.getElementById('board').textContent),'nom sous le manche : « Arpège de Do maj7 depuis la 7 »');
 btn.value='0'; btn.dispatchEvent(new w.Event('change')); ok(pcs()==="A C D F" && /depuis : R/.test(btn.options[btn.selectedIndex].textContent),'un 4e toucher revient à l\'accord (v1708 : son arpège de 7e, Ré Fa La Do)');
 // toutes les grilles : un arpège de 4 notes de la gamme de l'accord, empilé en tierces
 let n=0, faux=[]; w.eval('STYLE_FAMILIES.flatMap(f=>f.grids)').forEach(g=>{ w._activeGrid_tmp=g; w.eval('_activeGrid=_activeGrid_tmp'); (g.chords||[]).forEach(c=>{ [2,4,6].forEach(k=>{ w.eval('_fbArpDepuis='+k); const a=w._arpSuperpose(c); if(!a) return; n++;
   const sc=new Set(w._soloScalePcs(c,g)); if(a.pcs.size!==4 || ![...a.pcs].every(p=>sc.has(p))) { if(faux.length<3) faux.push(g.id+' '+c.name+' '+k); } }); }); });
 ok(n>3000 && !faux.length,'toutes les grilles ('+n+' arpèges) : 4 notes, toutes dans la gamme de l\'accord '+faux.join(', '));
 w.eval('_fbArpDepuis=0; _fbArpMode=0;');
 ok(/v(170[5-9]|17[1-9]\d) · /.test(d.body.innerHTML),'badge ≥ v1705');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
