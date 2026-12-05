const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; var __joue=[]; audioCtx={state:"running",currentTime:0,sampleRate:44100,createBufferSource(){return {playbackRate:{value:1},connect(){},start(){ __joue.push(this.buffer.m); }}},createGain(){return {gain:{value:1},connect(){}}},destination:{}}; _kotoBuffer=m=>({b:{m},rate:1}); _kotoSortie=()=>({});');
 w.eval('_kotoOuvrir(); _kotoChoisir({acc:"jp:hira", ton:4, suivre:false, chev:{}}); _kotoMancheRef=-1; _kotoManche();');
 const kd=d.querySelectorAll('#kotoManche .kd'); ok(kd.length>20,'pastilles du manche ('+kd.length+')');
 const g=[...kd].find(x=>+x.dataset.m===57), e=new w.Event('pointerdown',{bubbles:true,cancelable:true});
 (g.querySelector('circle')||g).dispatchEvent(e);
 ok(w.eval('__joue.join()')==='57','toucher la pastille La2 la fait sonner ('+w.eval('__joue.join()')+')');
 ok(g.classList.contains('on'),'la pastille s\'allume');
 const vide=new w.Event('pointerdown',{bubbles:true,cancelable:true}); d.getElementById('kotoManche').dispatchEvent(vide);
 ok(w.eval('__joue.length')===1,'toucher hors pastille : rien');
 ok(/paysage/.test(d.querySelector('.koto-portrait').textContent) && d.querySelector('.koto-portrait').textContent.length<45,'message portrait court');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },1500);
