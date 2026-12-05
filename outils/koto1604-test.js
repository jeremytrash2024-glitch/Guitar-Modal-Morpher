const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const fs=require('fs');
const html=fs.readFileSync(process.argv[2],'utf8'), store=process.argv[3]||null;
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ if(store) w.localStorage.setItem('gmmKoto',store); w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0;
const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
const N=["Do","Do#","Ré","Mib","Mi","Fa","Fa#","Sol","Lab","La","Sib","Si"];
const notes=()=>[...d.querySelectorAll('#kotoCordes .koto-note')].map(e=>e.textContent).join(' ');
const ev=(el,t)=>el.dispatchEvent(new w.Event(t,{bubbles:true}));
setTimeout(()=>{
 try{
 ok(errs.filter(e=>/koto/i.test(e)).length===0,'pas d\'erreur koto '+errs.slice(0,2).join('|'));
 w.eval('_kotoOuvrir()'); const ov=d.getElementById('kotoOverlay');
 if(store){ // persistance
   ok(notes()==='Mi La Si Do Mi Fa La Si Do Mi Fa La Si','accordage retenu après rechargement (hira en Mi) : '+notes());
   ok(d.getElementById('kotoAcc').value==='jp:hira','menu sur hira');
   ok(d.querySelector('.koto-qui button.on').dataset.s==='0','interrupteur sur Mon accordage');
   process.exit(fail?1:0);
 }
 ok(notes()==='Ré Sol Lab Do Ré Mib Sol Lab Do Ré Mib Sol La','défaut inchangé : kumoi en Ré '+notes());
 ok(!!ov.querySelector('.koto-qui') && ov.querySelectorAll('.koto-qui button').length===2,'interrupteur Suivre la grille / Mon accordage');
 ok(d.querySelector('.koto-qui button.on') && d.querySelector('.koto-qui button.on').dataset.s==='1','par défaut : Suivre la grille');
 ok(/Aucune grille ne joue/.test(d.getElementById('kotoFiche').textContent),'fiche : aucune grille → mon accordage');
 ok(/Retour/.test(ov.querySelector('.koto-fermer').textContent),'bouton Retour nommé');
 const sel=d.getElementById('kotoAcc');
 ok(sel.querySelectorAll('optgroup').length>=2 && sel.querySelector('option[value="jp:gaku"]') && sel.querySelector('option[value="mode:major:1"]'),'menu : accordages du koto + modes');
 // hira en Ré
 sel.value='jp:hira'; ev(sel,'change');
 ok(notes()==='Ré Sol La Sib Ré Mib Sol La Sib Ré Mib Sol La','hira en Ré (Bangor) : '+notes());
 ok(d.querySelector('.koto-qui button.on').dataset.s==='0','choisir un accordage passe sur Mon accordage');
 ok(d.getElementById('kotoFormule').textContent==='1 b2 4 5 b6','formule hira depuis Ré : '+d.getElementById('kotoFormule').textContent);
 ok(/calme et sombre/.test(d.getElementById('kotoFiche').textContent) && /phrygien/.test(d.getElementById('kotoFiche').textContent),'fiche hira');
 // kokin, kumoi, gaku
 sel.value='jp:kokin'; ev(sel,'change'); ok(notes()==='Ré Sol La Do Ré Mib Sol La Do Ré Mib Sol La','kokin : '+notes());
 ok(w.eval('_kotoCordes[0]===_kotoCordes[4] && _kotoCordes[1]===_kotoCordes[6]'),'kokin : 1=5 et 2=7');
 sel.value='jp:gaku'; ev(sel,'change'); ok(notes()==='Ré Sol La Do Ré Mi Sol La Do Ré Mi Sol La','gaku : '+notes());
 ok(d.getElementById('kotoFormule').textContent==='1 2 4 5 b7','formule gaku');
 sel.value='jp:honkumoi'; ev(sel,'change'); ok(/Lab$/.test(notes()),'hon-kumoi : 13e sur Lab');
 // tonique
 sel.value='jp:hira'; ev(sel,'change');
 d.getElementById('kotoTonP').click(); d.getElementById('kotoTonP').click();
 ok(d.getElementById('kotoTon').textContent==='Mi','tonique Mi');
 ok(notes()==='Mi La Si Do Mi Fa La Si Do Mi Fa La Si','hira en Mi : '+notes());
 ok(w.eval('_kotoCordes[0]')===52,'1re corde Mi3');
 ok(d.querySelectorAll('#kotoCordes .koto-corde.tonique').length===3,'toniques marquées (3 cordes Mi)');
 ok(w.eval('_kotoRef()')===4,'degrés comptés depuis Mi');
 const ton=w.eval('[..."x"].length') && w.eval('_kotoMien().cordes'); ok(Math.min(...ton)>=45 && Math.max(...ton)<=88,'tessiture tenue');
 // toutes les toniques : tessiture
 let tess=true; for(let t=0;t<12;t++){ const c=w.eval(`(_kotoEtat.ton=${t},_kotoMien().cordes)`); if(Math.min(...c)<45||Math.max(...c)>88) tess=false; } ok(tess,'12 toniques dans la tessiture');
 w.eval('_kotoChoisir({ton:4})');
 const sv=JSON.parse(w.localStorage.getItem('gmmKoto')); ok(sv.acc==='jp:hira' && sv.ton===4 && sv.suivre===false,'réglage sauvegardé');
 // mode de l'app : La dorien
 w.eval('_kotoChoisir({acc:"mode:major:1", ton:9})');
 ok(notes().split(' ').slice(0,7).join(' ')==='La Si Do Ré Mi Fa# Sol','La dorien sur les cordes : '+notes());
 ok(d.getElementById('kotoFormule').textContent==='1 2 b3 4 5 6 b7','formule dorien');
 // suivre la grille : on simule une grille en Mi phrygien en pause
 w.eval(`_activeGrid={name:"t",scale:"E:major:2",chords:[{name:"Em"}]}; _gridReprise=0;`);
 w.eval('_kotoCle=null; _kotoAccorder()');
 ok(notes().startsWith('La Si Do'),'Mon accordage ignore la grille');
 d.querySelector('.koto-qui button[data-s="1"]').click();
 ok(notes().startsWith('Mi Fa Sol La Si Do Ré'),'Suivre la grille : Mi phrygien '+notes());
 ok(/suit la grille/.test(d.getElementById('kotoFiche').textContent),'fiche : suit la grille');
 ok(ov.querySelector('.koto-mien').classList.contains('dim'),'réglages grisés quand la grille accorde');
 ok(w.eval('_kotoRef()')===4,'degrés depuis la tonique de la grille');
 d.querySelector('.koto-qui button[data-s="0"]').click();
 ok(notes().startsWith('La Si Do'),'retour à mon accordage');
 ok(/Grille/.test(d.getElementById('kotoPP').textContent),'bouton lecture nommé');
 w.eval('_kotoChoisir({acc:"jp:hira", ton:4})');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},1500);
