const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e)));
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(async ()=>{ const w=dom.window,d=w.document; const tick=ms=>new Promise(r=>setTimeout(r,ms||0));
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; toggleGridPlay=function(){}; window.__sons=[]; playGuitarMidi=function(m,dur,rel,v){ window.__sons.push([m,rel]); };');
 // grille SANS Solo écrit : bouton caché
 w.eval('_emoJouerGrille("cla-folia-corde-si","eolien")'); await tick(300);
 const lb=d.getElementById('leconBtn');
 ok(lb && lb.classList.contains('sans-solo'),'grille sans Solo écrit : bouton caché ('+w.eval('_soloEcritDispo(_activeGrid)')+')');
 // grille AVEC Solo écrit
 w.eval('_emoJouerGrille("rock-timmons-lumiere-la","ionien")'); await tick(300);
 ok(!lb.classList.contains('sans-solo'),'« Lumière en La » : bouton « Apprendre le Solo » visible');
 lb.click(); await tick(100);
 ok(w.eval('!!_lecon'),'la leçon s\'ouvre');
 const pan=d.getElementById('leconPanel');
 ok(!pan.classList.contains('hidden') && /Apprendre le Solo/.test(pan.textContent),'panneau sous le manche');
 const N=w.eval('_leconNotes(_lecon.gr.chords[_lecon.accords[0]]).length');
 const nums=[...d.querySelectorAll('#leconLayer text')].flatMap(t=>t.textContent.split('·').map(Number)).sort((a,b)=>a-b);
 ok(N>0 && nums.length===N && nums.every((x,k)=>x===k+1),'chemin : '+N+' notes numérotées 1…'+N+' sur le manche');
 ok(d.querySelectorAll('#leconLayer polyline').length===1,'pointillé qui relie les notes');
 ok(d.querySelectorAll('#leconLayer .lecon-cur').length===0,'aucune note en cours au départ');
 // pas à pas
 const bt=t=>[...pan.querySelectorAll('button')].find(b=>b.textContent.trim()===t);
 w.__sons=[]; bt('note ▷').click(); await tick();
 const m0=w.eval('_leconNotes(_lecon.gr.chords[_lecon.accords[0]])[0].midi');
 ok(w.__sons.length===1 && w.__sons[0][0]===m0,'« note ▷ » : la 1re note sonne ('+m0+')');
 ok(d.querySelectorAll('#leconLayer .lecon-cur').length===1 && d.querySelector('#leconLayer .lecon-cur').getAttribute('data-k').split(',').includes('0'),'… et se remplit en rose');
 bt('note ▷').click(); await tick(); ok(w.eval('_lecon.n')===Math.min(1,N-1),'« note ▷ » encore : note 2');
 bt('◁ note').click(); await tick(); ok(w.eval('_lecon.n')===0,'« ◁ note » : retour à la 1re');
 w.__sons=[]; bt('▶ cette note').click(); await tick(); ok(w.__sons.length===1 && w.__sons[0][0]===m0,'« ▶ cette note » la rejoue');
 w.__sons=[]; [...pan.querySelectorAll('button')].find(b=>/lentement/.test(b.textContent)).click(); await tick();
 ok(w.__sons.length===N,'« les notes, lentement » : '+w.__sons.length+' notes planifiées');
 const rels=w.__sons.map(s=>s[1]); ok(rels.every((r,k)=>k===0||r>=rels[k-1]),'dans l\'ordre');
 // accord suivant
 const a0=w.eval('_lecon.accords[0]'); bt('Accord suivant ▷').click(); await tick(50);
 ok(w.eval('_lecon.i')===1 && w.eval('_lecon.n')===-1,'« Accord suivant » : accord 2, on repart de zéro');
 ok([...d.querySelectorAll('#leconLayer text')].flatMap(t=>t.textContent.split('·')).length===w.eval('_leconNotes(_lecon.gr.chords[_lecon.accords[1]]).length'),'nouveau chemin');
 // le chemin survit à un redessin du manche
 w.eval('renderFretboard()'); await tick(); ok(d.querySelectorAll('#leconLayer').length===1,'le chemin reste après un redessin du manche');
 // quitter
 bt('Quitter la leçon').click(); await tick();
 ok(w.eval('_lecon')===null && !d.querySelector('#leconLayer') && pan.classList.contains('hidden'),'« Quitter » : tout disparaît');
 ok(errs.length===0,'aucune erreur JS'+(errs.length?' : '+errs.slice(0,2).join(' | '):''));
 console.log(fail?fail+' ÉCHEC(S)':'TOUT VERT'); process.exit(fail?1:0); },3500);
