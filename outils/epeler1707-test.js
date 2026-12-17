// v1707 — noms des notes de l'arpège sous le manche : une lettre par degré (Sol m11 : Si♭, pas La#).
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace('.map(s=>_arpEpeler(_an, _o, s) || fr((_o+s)%12));','.map(s=>fr((_o+s)%12));');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 const nom=(id,i,dep)=>{ w.eval(`enterApp(); var __g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="${id}"); _loadGridOntoBoard(__g); renderGridChords(__g); _activeGrid=__g; _gridAudibleIdx=${i}; _fbArpMode=2; _fbArpDepuis=${dep||0}; renderFretboard();`);
   return ([...d.querySelectorAll('#board text')].map(t=>t.textContent).find(t=>/^Arpège/.test(t))||"").split(' : ')[1]||""; };
 w.eval("_fbArpExt=6"); ok(nom("fus-quartes-sowhat",4)==="Sol · La · Si♭ · Do · Ré · Fa",'Sol m11 en 11e (v1708) : Sol · La · Si♭ · Do · Ré · Fa ('+nom("fus-quartes-sowhat",4)+')');
 ok(nom("fus-quartes-sowhat",0)==="Ré · Mi · Fa · Sol · La · Do",'Ré m11 en 11e : Ré · Mi · Fa · Sol · La · Do'); w.eval("_fbArpExt=4");
 ok(nom("fus-quartes-glissent",0)==="Mi · Sol# · Si · Ré#",'Mi maj7#11 (lydien), arpège de 7e : Mi · Sol# · Si · Ré# ('+nom("fus-quartes-glissent",0)+')');
 ok(!/La#|Ré#|Sol#/.test(nom("fus-quartes-sowhat",5)) && /Si♭|Fa/.test(nom("fus-quartes-sowhat",5)+nom("fus-quartes-sowhat",4,6)),'La m11 en Sol dorien / Sol m11 depuis la 7 : pas de dièse ('+nom("fus-quartes-sowhat",5)+' | '+nom("fus-quartes-sowhat",4,6)+')');
 // toutes les grilles : chaque note écrite avec une lettre différente par degré (pas deux fois la même lettre)
 let faux=[], n=0; w.eval('STYLE_FAMILIES.flatMap(f=>f.grids)').forEach(g=>{ w.__g2=g; w.eval('_activeGrid=__g2'); (g.chords||[]).forEach((c,i)=>{ const an=w._fbArpDepuisAccord(c); if(!an||!an.pcs) return; const o=(typeof an.ordrePc==="number")?an.ordrePc:an.rootPc;
   const parts=[...an.pcs].map(pc=>((pc-o)%12+12)%12).sort((a,b)=>a-b).map(s=>w._arpEpeler(an,o,s)); if(parts.some(x=>!x)) return; const S=new Set([...an.pcs].map(pc=>((pc-o)%12+12)%12)); if(S.has(3)&&S.has(4)) return;   /* 7#9 : la #9 s'écrit comme une b3, lisible */
   const t=parts.join(' · '); n++; const L=t.split(' · ').map(x=>x.replace(/[#♭b]+$/,'')); if(new Set(L).size!==L.length && faux.length<3) faux.push(g.id+' #'+i+' '+t); }); });
 ok(n>500 && !faux.length,'toutes les grilles ('+n+' accords) : jamais deux fois la même lettre dans un arpège (sauf 7#9) '+faux.join(' | '));
 w.eval('_fbArpMode=0; _fbArpDepuis=0;');
 ok(/v(170[7-9]|17[1-9]\d) · /.test(d.body.innerHTML),'badge ≥ v1707');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
