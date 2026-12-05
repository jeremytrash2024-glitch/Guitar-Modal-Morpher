const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; _kotoPincer=()=>({src:null,rate:1,presse:0,i:0}); _kotoBuffer=()=>({b:{},rate:1});');
 w.eval('_kotoOuvrir()'); const ov=d.getElementById('kotoOverlay'), gb=d.getElementById('kotoGestesBtn');
 ok(!!gb && /Gestes/.test(gb.textContent),'bouton ❔ Gestes nommé');
 ok(ov.classList.contains('gestes'),'première ouverture : gestes montrés');
 const e=new w.Event('pointerdown',{bubbles:true,cancelable:true}); e.pointerId=1; e.clientX=10; e.clientY=10;
 d.getElementById('kotoCordes').dispatchEvent(e);
 ok(!ov.classList.contains('gestes') && w.eval('_kotoEtat.vu')===true,'premier pincement : gestes rangés, retenu');
 ok(JSON.parse(w.localStorage.getItem('gmmKoto')).vu===true,'« vu » sauvegardé');
 gb.click(); ok(ov.classList.contains('gestes') && gb.classList.contains('on'),'❔ Gestes les remontre');
 gb.click(); ok(!ov.classList.contains('gestes'),'et les range');
 w.eval('_kotoFermer(); _kotoOuvrir()'); ok(!ov.classList.contains('gestes'),'réouverture : rangés');
 const src=[...d.querySelectorAll('script')].map(s=>s.textContent).join('\n');
 ok(src.split('\n').some(l=>/^\s*try\{ zone\.setPointerCapture\(e\.pointerId\); \}catch/.test(l)),'capture du doigt active (pas cachée dans un commentaire)');
 const css=[...d.querySelectorAll('style')].map(s=>s.textContent).join('\n');
 ok(/\n#kotoCordes\{flex:1 1 0;min-height:0\}\n#kotoManche\{flex:0 1 30vh/.test(css),'les cordes prennent ce qui reste, sans hauteur imposée');
 ok(/\.koto-regl \.koto-fiche\{white-space:nowrap/.test(css),'fiche sur une ligne en portrait');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },1500);
