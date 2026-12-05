const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const fs=require('fs'); const html=fs.readFileSync(process.argv[2],'utf8');
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
const notes=()=>[...d.querySelectorAll('#kotoCordes .koto-note')].map(e=>e.textContent).join(' ');
const down=(el)=>{ const e=new w.Event('pointerdown',{bubbles:true,cancelable:true}); e.pointerId=1; e.clientX=0; e.clientY=0; el.dispatchEvent(e); };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; audioCtx={state:"running",currentTime:0,sampleRate:44100,createBufferSource(){return {playbackRate:{setValueAtTime(){},exponentialRampToValueAtTime(){},cancelScheduledValues(){},setTargetAtTime(){}},connect(){},start(){}}},createGain(){return {gain:{value:1},connect(){}}},createBiquadFilter(){return {frequency:{},Q:{},gain:{},connect(){}}},createBuffer(){return {getChannelData(){return new Float32Array(10)}}},destination:{}}; _kotoBuffer=()=>({b:{},rate:1});');
 w.eval('_kotoOuvrir(); _kotoChoisir({acc:"jp:hira", ton:2, suivre:false, chev:{}})'); const ov=d.getElementById('kotoOverlay');
 ok(notes()==='Ré Sol La Sib Ré Mib Sol La Sib Ré Mib Sol La','départ : hira en Ré');
 const btn=d.getElementById('kotoChevBtn'); ok(!!btn && /Chevalets/.test(btn.textContent),'bouton ✋ Chevalets nommé');
 ok(d.querySelectorAll('#kotoCordes .koto-up').length===13 && d.querySelectorAll('#kotoCordes .koto-dn').length===13,'▲ ▼ sur les 13 cordes');
 btn.click(); ok(ov.classList.contains('chev'),'mode chevalets allumé');
 // corde 4 (Sib) monte d'un demi-ton → Si : hira devient kokin… non : Si naturel
 down(d.querySelectorAll('#kotoCordes .koto-up')[3]);
 ok(notes().split(' ')[3]==='Si','corde 4 montée : Sib → Si ('+notes().split(' ')[3]+')');
 ok(d.querySelectorAll('#kotoCordes .koto-corde')[3].classList.contains('bouge'),'chevalet déplacé en vert');
 ok(d.querySelectorAll('#kotoCordes .koto-mvd')[3].textContent==='+½','marque +½');
 ok(/✋ · /.test(d.getElementById('kotoGamme').textContent),'titre : ✋ = chevalets réglés');
 ok(/Chevalets déplacés : corde 4 \+½/.test(d.getElementById('kotoFiche').textContent),'fiche dit quelle corde a bougé');
 down(d.querySelectorAll('#kotoCordes .koto-up')[3]); down(d.querySelectorAll('#kotoCordes .koto-up')[3]);
 ok(w.eval('_kotoCordes[3]')===58+2,'limite à +1 ton');
 down(d.querySelectorAll('#kotoCordes .koto-dn')[8]);
 ok(notes().split(' ')[8]==='La','corde 9 baissée : Sib → La');
 ok(d.getElementById('kotoFormule').textContent.split(' ').length>=4,'formule recalculée');
 ok(d.getElementById('kotoRemettre').style.display==='','bouton ↺ Remettre visible');
 const sv=JSON.parse(w.localStorage.getItem('gmmKoto')); ok(sv.chev && sv.chev['jp:hira:2'] && sv.chev['jp:hira:2'][3]===2,'chevalets sauvegardés');
 // autre accordage : chevalets à zéro, retour : retrouvés
 w.eval('_kotoChoisir({acc:"jp:gaku"})'); ok(notes()==='Ré Sol La Do Ré Mi Sol La Do Ré Mi Sol La','gaku sans chevalets de hira');
 w.eval('_kotoChoisir({acc:"jp:hira"})'); ok(w.eval('_kotoCordes[3]')===60,'hira retrouve ses chevalets');
 d.getElementById('kotoRemettre').click(); ok(notes()==='Ré Sol La Sib Ré Mib Sol La Sib Ré Mib Sol La','↺ Remettre');
 ok(d.querySelectorAll('#kotoCordes .koto-corde.bouge').length===0,'plus de vert');
 // suivre la grille + chevalets : bascule sur mon accordage
 w.eval('_kotoChoisir({suivre:true})'); btn.click(); btn.click(); ok(w.eval('_kotoEtat.suivre')===false,'allumer Chevalets passe sur Mon accordage');
 // repère de pression
 const v=w.eval('_kotoPincer(0)');
 w.eval('_kotoPresser(arguments[0],0.5)'.replace('arguments[0]','window.__v=window.__v||null,window.__v')); // noop
 w.__v=v; w.eval('_kotoPresser(__v,0.5)'); const c0=d.querySelectorAll('#kotoCordes .koto-corde')[0], n0=c0.querySelector('.koto-note');
 ok(c0.classList.contains('presse') && !c0.classList.contains('juste') && /½/.test(n0.textContent),'en route vers ½ : '+n0.textContent);
 w.eval('_kotoPresser(__v,1.05)'); ok(c0.classList.contains('juste') && n0.textContent==='Mib ½✓','½ ton juste : '+n0.textContent);
 w.eval('_kotoPresser(__v,2)'); ok(c0.classList.contains('juste') && n0.textContent==='Mi 1✓','1 ton juste : '+n0.textContent);
 w.eval('_kotoPresser(__v,0)'); ok(!c0.classList.contains('presse') && n0.textContent==='Ré','relâché : Ré');
 ok(d.querySelectorAll('.koto-aide span').length>=3,'gestes en cases');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },1500);
