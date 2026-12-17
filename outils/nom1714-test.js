// v1714 — le nom sous le manche dit l'arpège montré : « Arpège de Sol m7 sur Sol m11 » en 7e, « Arpège de Sol m11 » en 11e.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace('(arpN===accN ? arpN : arpN+" sur "+accN)','accN');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 const titre=(id,i,ext)=>{ w.eval(`enterApp(); var __g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="${id}"); _loadGridOntoBoard(__g); renderGridChords(__g); _activeGrid=__g; _fbArpMode=2; _fbArpQual="auto"; _fbArpDepuis=0; _fbArpExt=${ext}; _gridAudibleIdx=${i}; _fbArp=null; renderFretboard();`);
   return [...d.querySelectorAll('#board text')].map(t=>t.textContent).find(t=>/^Arpège/.test(t))||""; };
 const t7=titre("fus-quartes-sowhat",4,4), t9=titre("fus-quartes-sowhat",4,5), t11=titre("fus-quartes-sowhat",4,6), t3=titre("fus-quartes-sowhat",4,3);
 ok(/^Arpège de Sol m7 sur Sol m11 : Sol · Si♭ · Ré · Fa$/.test(t7),'7e : « '+t7+' »');
 ok(/^Arpège de Sol m9 sur Sol m11 : /.test(t9),'9e : « '+t9+' »');
 ok(/^Arpège de Sol m11 : /.test(t11),'11e : « '+t11+' » (l\'arpège = l\'accord)');
 ok(/^Arpège de Sol m sur Sol m11 : /.test(t3),'triade : « '+t3+' »');
 const lyd=titre("fus-quartes-glissent",0,6); ok(/^Arpège de Mi maj9\(#11\) sur Mi maj7#11 : /.test(lyd),'lydien en 11e : « '+lyd+' »');
 ok(/v(171[4-9]|17[2-9]\d) · /.test(d.body.innerHTML),'badge ≥ v1714');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
