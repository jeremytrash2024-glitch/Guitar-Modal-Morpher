const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};w.Element.prototype.scrollIntoView=function(){};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{ w.eval('initAudio=()=>{}; playMidiNotes=()=>{};');
 const nom=r=>w.eval(`SCALES["${r.family}"].modes[${r.idx}].name`);
 // chaîne laissée par l'Étude modale : Lydien → Lydien dominant
 w.eval('appState.chain=[{family:"major",idx:3,root:"D"},{family:"melodicMinor",idx:3,root:"D"}]; appState.chainStep=0; _pentaMapRoot="D"');
 const cas=[["major",3,"Ionien (Majeur)"],["major",1,null],["major",4,null],["harmonicMinor",4,null]];
 cas.forEach(([f,i,att])=>{ w.eval(`_pentaMapOpenTraining("${f}",${i})`);
   const a=w.eval('appState.source'), b=w.eval('appState.target');
   const fa=new Set(w.eval(`SCALES["${a.family}"].modes[${a.idx}].formula`)), fb=w.eval(`SCALES["${b.family}"].modes[${b.idx}].formula`);
   const diff=fb.filter(x=>!fa.has(x)).length;
   ok(nom(a)===w.eval(`SCALES["${f}"].modes[${i}].name`) && diff===1 && b.root==='D' && (att===null||nom(b)===att), `${nom(a)} → ${nom(b)} : une seule note change`);
 });
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?fail+' ÉCHEC(S)':'TOUT VERT'); process.exit(fail?1:0); },3500);
