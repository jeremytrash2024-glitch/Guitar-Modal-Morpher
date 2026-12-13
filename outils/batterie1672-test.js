// v1672 — batterie enregistrée (Drum vs Party, kit Rock) pour toutes les grilles, au niveau du son calculé.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const B=w.BATT_ECH_ROCK; if(SAB) w.eval('_battEchNom=(t,k)=>t');
 const K=["kick","kickMetal","kickJazz","snare","snareJazz","rim","clap","hihat","hihatO","tomL","tomH","ride","woodblock","tamb","doum","tek","palmas","krakeb"];
 ok(B && K.every(k=>typeof B[k]==="string" && B[k].startsWith("T2dnUw")),'banque BATT_ECH_ROCK : 18 sons Opus (Ogg)');
 const T=["clap","doum","hihat","hihatO","kick","krakeb","palmas","ride","rim","snare","tamb","tek","tomH","tomL","woodblock"];
 const kits=w.eval('Object.keys(DRUM_KITS)');
 ok(kits.every(k=>T.every(t=>!!B[w.eval(`_battEchNom("${t}","${k}")`)])),'chaque frappe de chaque kit a son échantillon');
 ok(w.eval('_battEchNom("kick","jazz")')==="kickJazz" && w.eval('_battEchNom("snare","jazz")')==="snareJazz" && w.eval('_battEchNom("kick","metal")')==="kickMetal" && w.eval('_battEchNom("kick","rock")')==="kick",'jazz et metal gardent leur grosse caisse');
 const src=w.eval('playDrum.toString()'); ok(/_battEchBuf\(type,kitName\)/.test(src) && /ech \? ech\.g : 1/.test(src),'playDrum joue l\'échantillon mis au niveau');
 ok(w.eval('(()=>{ _battEch=null; const ac=audioCtx; audioCtx={}; const r=_battEchBuf("kick","rock"); audioCtx=ac; return r; })()')===null,'banque pas prête : le son calculé joue');
 ok(/Batterie : FluidR3 Mono/.test(w.document.getElementById('homeCredits').textContent),'crédit MIT de la batterie');
 ok(/v16(7[2-9]|[8-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1672');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
