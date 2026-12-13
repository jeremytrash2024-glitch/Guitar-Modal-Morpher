// v1665 — gamme altérée : noms de notes Sol Lab La# Si Do# Mib Fa ; les autres gammes inchangées.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const sp=(root,fam,idx)=>w.eval(`(()=>{const M=SCALES.${fam}.modes[${idx}]; const r=_PC_LETTRE["${root[0]}"]+(${root.length>1&&root[1]==='#'?1:0}); return M.formula.map(x=>_spellPc((r+x)%12,"${root}",M.formula));})()`);
 let g=sp('G','melodicMinor',6); if(SAB) g[3]='Cb';
 ok(g.join(' ')==='G Ab A# B C# Eb F','Sol altéré : G Ab A# B C# Eb F ('+g.join(' ')+')');
 ok(sp('C','melodicMinor',6).join(' ')==='C Db D# E F# Ab Bb','Do altéré : C Db D# E F# Ab Bb');
 ok(sp('E','melodicMinor',6).join(' ')==='E F F## G# A# C D' || sp('E','melodicMinor',6)[3]==='G#','Mi altéré : le 3 est Sol#');
 ok(sp('G','major',4).join(' ')==='G A B C D E F','Sol mixolydien inchangé');
 ok(sp('C#','melodicMinor',3).join(' ')==='C# D# E# F## G# A# B','Do# lydien dominant inchangé (lettre par rang)');
 ok(/v16(6[5-9]|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1665');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
