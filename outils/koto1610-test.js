const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; _kotoBuffer=()=>({b:{},rate:1}); audioCtx={state:"running",currentTime:0,createBufferSource(){return {playbackRate:{setValueAtTime(){},exponentialRampToValueAtTime(){},cancelScheduledValues(){},setTargetAtTime(){}},connect(){},start(){}}},createGain(){return {gain:{value:1},connect(){}}}}; _kotoSortie=()=>({}); _kotoEtat.vu=true;');
 w.eval('_kotoOuvrir(); _kotoChoisir({acc:"jp:hira", ton:4, suivre:false, chev:{"jp:hira:4":[0,0,0,1,0,0,0,0,0,0,0,0,0]}})');
 const g=d.getElementById('kotoGamme').textContent; ok(g==='Hira-jōshi ✋ · Mi','titre court, tonique visible ('+g+')');
 w.__v=w.eval('_kotoPincer(0)'); w.eval('_kotoPresser(__v,1.0)'); const n=d.querySelectorAll('#kotoCordes .koto-note')[0];
 ok(n.textContent==='Fa ½✓','½ juste, étiquette courte ('+n.textContent+')');
 w.eval('_kotoPresser(__v,2)'); ok(n.textContent==='Fa# 1✓','1 ton juste ('+n.textContent+')');
 w.eval('_kotoPresser(__v,0.6)'); ok(n.textContent==='→½','en route ('+n.textContent+')');
 const css=[...d.querySelectorAll('style')].map(s=>s.textContent).join('\n');
 ok((css.match(/#kotoOverlay \.koto-aide\{flex-wrap:nowrap;gap:4px;overflow:hidden\}/g)||[]).length===2,'boutons sur une ligne (paysage et portrait)');
 ok(/#kotoOverlay\.chev \.koto-aide \.koto-aide-chev\{display:none\}/.test(css),'portrait : texte d\'aide chevalets caché');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },1500);
