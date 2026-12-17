// v1713 — gamme + arpège : les pastilles pâles sont comptées depuis la fondamentale de l'accord (un seul système de chiffres).
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace('if(_labelMode==="deg"){   // v1713','if(false){   // v1713');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 w.eval('enterApp(); var __g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-sowhat"); _loadGridOntoBoard(__g); renderGridChords(__g); _activeGrid=__g; _fbArpMode=1; _fbArpExt=4; _fbArpQual="auto"; _fbArpDepuis=0; _gridAudibleIdx=5; _fbArp=null; renderFretboard();');
 const parPc={}; [...d.querySelectorAll('#board g.note-hit')].forEach(g=>{ const pc=(+g.getAttribute('data-midi'))%12, t=g.querySelector('text'); (parPc[pc]=parPc[pc]||new Set()).add(t?t.textContent:''); });
 const N=w.eval('NOTES'), lab=pc=>[...(parPc[pc]||[])].join('/');
 ok(lab(9)==="R" && lab(0)==="b3" && lab(4)==="5" && lab(7)==="b7",'La m7 (vives) : La R, Do b3, Mi 5, Sol b7');
 ok(lab(2)==="11" && lab(11)==="9" && lab(5)==="b13",'pâles comptées depuis La (gamme du manche : Ré dorien) : Ré 11, Si 9, Fa b13 ('+lab(2)+', '+lab(11)+', '+lab(5)+')');
 const tous={}; Object.entries(parPc).forEach(([pc,S])=>S.forEach(l=>{ (tous[l]=tous[l]||new Set()).add(pc); }));
 ok(Object.values(tous).every(S=>S.size===1),'un même chiffre = une seule note');
 ok(/v(171[3-9]|17[2-9]\d) · /.test(d.body.innerHTML),'badge ≥ v1713');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
