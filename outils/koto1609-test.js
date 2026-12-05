const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; w.requestAnimationFrame=f=>setTimeout(f,0); }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; _kotoBuffer=()=>({b:{},rate:1}); _kotoEtat.vu=true; _kotoOuvrir()'); const ov=d.getElementById('kotoOverlay'), rb=d.getElementById('kotoReglBtn');
 ok(!!rb && /Réglages/.test(rb.textContent),'bouton ⚙ Réglages nommé');
 rb.click(); ok(ov.classList.contains('regl-ouvert') && rb.classList.contains('on'),'⚙ ouvre les réglages');
 rb.click(); ok(!ov.classList.contains('regl-ouvert'),'et les referme');
 ok(/chevalet ½ ton/.test(d.querySelector('.koto-aide-chev').textContent),'aide chevalets raccourcie');
 const css=[...d.querySelectorAll('style')].map(s=>s.textContent).join('\n');
 const bloc=(css.split('v1609 — PAYSAGE CÔTE À CÔTE')[1]||'');
 ok(/#kotoOverlay\.ouvert\{display:grid;grid-template-columns:minmax\(0,46fr\) minmax\(0,54fr\)/.test(bloc),'paysage court : deux colonnes');
 ok(/#kotoManche\{grid-column:1;grid-row:3 \/ 5;width:100%;height:100%/.test(bloc),'manche à gauche sur toute la hauteur');
 ok(/#kotoCordes\{grid-column:2;grid-row:4/.test(bloc),'cordes à droite');
 ok(/#kotoOverlay\.regl-ouvert \.koto-regl\{display:flex\}/.test(bloc) && /\.koto-regl\{grid-column:1 \/ -1;grid-row:2;display:none\}/.test(bloc),'réglages cachés en paysage, ⚙ les montre');
 ok(/max-height:520px\)\{\s*#kotoOverlay\.ouvert\{display:grid/.test(bloc),'seulement en paysage court');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },1500);
