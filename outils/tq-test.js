const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const fs=require('fs');
const html=fs.readFileSync(process.argv[2],'utf8');
const vc=new VirtualConsole(); const errs=[];
vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ try{ w.localStorage.setItem('gmm.paires', JSON.stringify({actif:true})); }catch(e){}  w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0;
const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{
 ok(errs.filter(e=>/tq|_tq/.test(e)).length===0,'pas d\'erreur liée au module : '+errs.slice(0,3).join(' | '));
 const card=d.getElementById('homePaires'); ok(card && card.dataset.tq==='1','carte d\'accueil rebranchée');
 ok(/deux accords/.test(card.querySelector('.hc-desc').textContent),'texte de la carte');
 // forcer La dorien
 w._tq.etat.fam='major'; w._tq.etat.idx=1; w._tq.etat.ton='A';
 card.click();
 const P=d.getElementById('tqPanel'); ok(P && !P.classList.contains('hidden'),'panneau ouvert');
 ok(d.getElementById('homeCards').classList.contains('hidden'),'accueil masqué');
 const txt=P.textContent;
 ok(/La m \+ Si m donnent 6 des 7 notes de La dorien/.test(txt),'phrase ① La dorien');
 ok(/Il ne manque que le Sol/.test(txt),'il manque le Sol');
 ok(/Le Fa#, la note qui fait sonner ce mode, est dans Si m/.test(txt),'note caractéristique');
 ok(P.querySelectorAll('.tq-note').length===7,'7 pastilles');
 ok(P.querySelectorAll('.tq-absente').length===1,'1 absente');
 const chips=[...P.querySelectorAll('.tq-chip')].map(b=>b.textContent); ok(chips.join(',')==='1-2-3,2-3-4,3-4-5,4-5-6','chips cordes '+chips);
 const c=w._tq.calculer(); 
 ok(c.triades.map(f=>f.frets.join('')).slice(0,6).join(' ')==='210 432 555 777 9108 111210'.replace('9108','9108'),'échelle triades '+c.triades.map(f=>f.frets.join('-')).join(' '));
 ok(P.querySelectorAll('#tqMancheT .tq-forme').length===c.triades.length,'formes triades dessinées');
 ok(/quartes ramènent le Sol/.test(txt),'quartes ramènent le Sol');
 ok(/quarte augmentée \(Do–Fa#\)/.test(txt),'quarte augmentée Do–Fa# : '+(txt.match(/\d+ formes? \S+ une quarte augmentée[^:]*/)||[''])[0]);
 // tap forme
 P.querySelector('#tqMancheT .tq-forme[data-tk="t2"]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
 ok(/Forme 3 sur \d+ : La m, 1er renversement/.test(d.getElementById('tqLegT').textContent),'légende forme 3 : '+d.getElementById('tqLegT').textContent);
 ok(d.querySelector('#tqMancheT .tq-sel').getAttribute('data-tk')==='t2','forme 3 allumée');
 // chips change
 P.querySelector('.tq-chip:nth-child(4)').click();
 ok(w._tq.etat.s0===0,'cordes 4-5-6 -> s0=0');
 ok(P.querySelector('.tq-chip.tq-on').textContent==='4-5-6','chip actif');
 // mode change: ionien
 const sm=d.getElementById('tqMode'); sm.value='major:0'; sm.dispatchEvent(new w.Event('change'));
 ok(/Do# m \+ Ré donnent 6 des 7 notes de La ionien/.test(P.textContent),'ionien : '+(P.textContent.match(/\S+ \S* ?\+ [^.]*\./)||[''])[0]);
 // manuel : dehors
 const sr=d.getElementById('tqRacineB'); sr.value='3'; sr.dispatchEvent(new w.Event('change'));  // Do
 ok(w._tq.etat.manuel && d.getElementById('tqLoin').open,'manuel + plus loin ouvert');
 ok(/sort du mode|sortent du mode/.test(P.textContent),'paire hors mode signalée');
 ok(d.getElementById('tqSuggestions') && d.getElementById('tqSuggestions').children.length>0,'modes suggérés');
 d.getElementById('tqDefaut').click(); ok(!w._tq.etat.manuel,'retour paire du mode');
 // pentatonique : pas de paire ?
 sm.value='pentatonic:0'; sm.dispatchEvent(new w.Event('change'));
 ok(P.querySelectorAll('.tq-carte').length===4,'penta : écran rendu sans planter');
 // tous les modes
 let bad=[];
 for(const f in w.eval('SCALES')) w.eval('SCALES')[f].modes.forEach((m,i)=>{ try{ sm.value=f+':'+i; sm.dispatchEvent(new w.Event('change')); }catch(e){ bad.push(f+i+e.message);} });
 ok(!bad.length && !errs.some(e=>/tq/.test(e)),'tous les modes rendus '+bad.slice(0,2));
 ok(!d.querySelector('#npsModeSwitch [data-mode="paires"]'),'v1603 : plus de Paires dans l\'Entraînement');
 ok(w.eval('npsMode')!=='paires','v1603 : une ancienne sauvegarde ne rouvre pas Paires');
 // retour
 d.getElementById('tqBackBtn').click(); ok(P.classList.contains('hidden') && !d.getElementById('homeCards').classList.contains('hidden'),'retour à l\'accueil');
 console.log(fail?fail+' échec(s)':'TOUT OK'); process.exit(fail?1:0);
},2500);
