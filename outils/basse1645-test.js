// v1645 — « La tierce en dessous » : contrebasse +3 dB (Jérémy : « un peu plus forte ») ; mesuré : bande tél. −26,7 → −24,5 dB, guitare −21,6 inchangée
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const w=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}}).window;
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ let g=null; w.eval('STYLE_FAMILIES').forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="jz-tierce-dessous") g=x; }));
 ok(g && g.basseDb===3,'basseDb = 3');
 ok(g && g.nappeAccord===true,'nappeAccord allumé (sinon basseDb ne s\'applique pas)');
 ok(g && g.rythmeDb===15 && g.soloDb===7 && g.phraseDb===5,'guitare, Solo et sax inchangés');
 ok(/v16(4[5-9]|[5-9][0-9]) · /.test(w.document.getElementById('versionBadge').textContent),'badge ≥ v1645');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0); },1800);
