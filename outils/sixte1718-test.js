// v1718 — « Arpège depuis » de la grille devient un menu R 3 5 6 7 ; depuis la 6 : l'arpège de 4 notes bâti sur la 6 de l'accord.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace('const d0=[0,2,4,5,6].includes(_fbArpDepuis)','const d0=[0,2,4,6].includes(_fbArpDepuis)');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 const charge=(id,i)=>w.eval(`enterApp(); var __g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="${id}"); _loadGridOntoBoard(__g); renderGridChords(__g); _activeGrid=__g; _gridAudibleIdx=${i}; _fbArp=null; _fbArpMode=2; _fbArpExt=4; _fbArpQual="auto"; _syncArpBtn(); renderFretboard();`);
 charge("fus-quartes-sowhat",0);
 const N=w.eval('NOTES'), pcs=()=>[...w.eval('_fbArpCourant()').pcs].map(p=>N[p]).sort().join(' '), labs=()=>[...new Set([...d.querySelectorAll('#board g.note-hit text')].map(t=>t.textContent))].sort().join(' ');
 const titre=()=>[...d.querySelectorAll('#board text')].map(t=>t.textContent).find(t=>/^Arpège/.test(t))||"";
 const D=d.getElementById('boardDepuisBtn');
 ok(D && D.tagName==="SELECT" && [...D.options].map(o=>o.textContent.replace("Arpège depuis : ","")).join(" ")==="R 3 5 6 7",'menu « Arpège depuis » : R 3 5 6 7');
 const pick=v=>{ D.value=v; D.dispatchEvent(new w.Event('change')); };
 pick('5'); ok(pcs()==="A B D F",'Ré m11 (Ré dorien), depuis la 6 : Si Ré Fa La — '+pcs());
 ok(labs()==="13 5 R b3",'étiquettes 13 R b3 5 — '+labs());
 ok(/depuis la 6/.test(titre()),'nom : « '+titre()+' »');
 ok(w.localStorage.getItem('gmmArpDepuis')==='5' && D.value==='5','gardé au rechargement');
 pick('2'); ok(pcs()==="A C E F",'depuis la 3 marche toujours : Fa La Do Mi');
 pick('6'); ok(pcs()==="B C E G",'depuis la 7 : Do Mi Sol Si');
 pick('0'); ok(pcs()==="A C D F",'R : l\'accord, Ré Fa La Do');
 // sur un accord majeur (Mi lydien) depuis la 6 : Do# Mi Sol# Si
 pick('5'); charge("fus-quartes-glissent",0); ok(pcs()==="B C# E G#",'Mi lydien, depuis la 6 : Do# Mi Sol# Si — '+pcs());
}catch(e){ console.log('FAIL exception',e.message); fail++; }
console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); },1500);
