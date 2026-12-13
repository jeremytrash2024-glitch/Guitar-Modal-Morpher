// v1673 — un kit de Drum vs Party par style (tableau validé par Jérémy, Prog → Room).
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 if(SAB) w.eval('BATT_KIT_GROOVE.prog5="power"');
 const B=w.BATT_ECH_KITS, K=w.eval('BATT_KITS'), kit=(g,k)=>w.eval(`_battKitPour("${k||'rock'}","${g}")`), nom=(t,g,k)=>w.eval(`_battEchNom("${t}","${k||'rock'}","${g}")`);
 ok(B && Object.keys(B).length===26 && Object.values(B).every(d=>d.startsWith("T2dnUw")),'banque BATT_ECH_KITS : 26 sons Opus');
 ok(Object.values(K).every(k=>Object.values(k).every(id=>!!B[id])),'chaque kit ne cite que des sons de la banque');
 const attendu={power:"rock punk ballade80 funkrock ska psychobilly boogieShuffle shuffleHalf",metal:"metal gallop doom blast djent16 breakdown",std:"funk funkJB disco fusionDroit fusionEgrene progCycle3 progGhost progDemi ringo ringo7 shuffleBlues rockabilly",room:"ballad cinema cinema68 cinema5 cinema7 cinemaOst atmos atmos3 prog7 prog5 prog9 prog9b prog6 prog3",jazz:"jazz swingLent",brush:"balladeBrosses bossa pompe pompeSeche pompeSwing pompeModerne valse",cajon:"solea alegria tientos zambra sevillanas",darbouka:"karsilama maqsum chaabi tarentelle nouba gnaoua caravane xian doira tombak venise"};
 for(const k in attendu){ const g=attendu[k].split(" "); ok(g.every(x=>kit(x)===k),'kit '+k+' : '+g.length+' grooves'); }
 ok(w.eval('Object.keys(DRUM_GROOVES)').filter(g=>!["none","classique"].includes(g)).every(g=>!!w.eval(`BATT_KIT_GROOVE["${g}"]`)),'chaque groove du Morpher a son kit');
 ok(nom("kick","prog5")==="f8_36" && nom("kick","rock")==="f16_36" && nom("snare","bossa")==="f40_38" && nom("doum","solea")==="cjb" && nom("doum","maqsum")==="dbd" && nom("kick","jazz","jazz")==="f32_36" && nom("kick","metal","metal")==="f16_35",'les bons sons : Room, Power, Balais, Cajón, Darbouka, Jazz, Metal');
 ok(kit("","jazz")==="jazz" && kit("","rock")==="power" && kit("","acoustic")==="std",'kit forcé ou groove inconnu : équivalent du kit calculé');
 ok(/playDrum\(type, _safeTime\(barStartTime\+beat\*beatSec\+lag\), vel, kit, kitOverride==="auto" \? _gName : null\)/.test(w.eval('_scheduleDrumBar.toString()')),'le groove passe à playDrum');
 ok(/v16(7[3-9]|[8-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1673');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
