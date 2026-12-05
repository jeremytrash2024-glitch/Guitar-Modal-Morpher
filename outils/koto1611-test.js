const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
const bul=()=>d.getElementById('kotoBulle')?d.getElementById('kotoBulle').textContent:'';
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; var __joue=[]; _kotoJouerNote=m=>__joue.push(m); _kotoPincer=()=>({src:null,rate:1,presse:0,i:0}); _kotoBuffer=()=>({b:{},rate:1}); _kotoEtat.vu=true; _kotoOuvrir();');
 const ov=d.getElementById('kotoOverlay');
 ok(!!d.getElementById('kotoDefisBtn') && /Défis/.test(d.getElementById('kotoDefisBtn').textContent),'bouton 🎯 Défis');
 ok(w.eval('KOTO_DEFIS.length')===14,'14 défis');
 // tous faisables à ±2 demi-tons (octave ignorée)
 ok(w.eval('KOTO_DEFIS.every((D,n)=>{ _kotoDefiLancer(n); return _kotoDefi.cible.every((m,i)=>Math.abs(((m-_kotoDefi.depart[i])%12+18)%12-6)<=2); })'),'chaque défi est faisable avec les chevalets');
 w.eval('_kotoEtat.defiN=0'); d.getElementById('kotoDefisBtn').click();
 ok(ov.classList.contains('defi') && ov.classList.contains('chev'),'défi lancé, chevalets ouverts');
 ok(/1\/14 → Kokin-jōshi/.test(d.getElementById('kotoDefiTxt').textContent),'défi 1 : hira → kokin ('+d.getElementById('kotoDefiTxt').textContent+')');
 ok(w.eval('_kotoEtat.acc')==='jp:hira' && w.eval('_kotoEtat.ton')===2,'le koto part de hira en Ré');
 const ind=d.getElementById('kotoDefiIndice');
 ind.click(); ok(bul()==='Une seule note change','indice 1 ('+bul()+')');
 ind.click(); ok(bul()==='Sib s\'en va · Do arrive','indice 2 ('+bul()+')');
 ind.click(); ok(bul()==='Cordes : 4 ▲▲, 9 ▲▲','indice 3 ('+bul()+')');
 w.eval('_kotoBouger(3,1); _kotoBouger(3,1)'); ok(!w.eval('_kotoDefi.reussi'),'à moitié : pas encore');
 w.eval('_kotoBouger(8,1); _kotoBouger(8,1)'); ok(w.eval('_kotoDefi.reussi'),'cordes 4 et 9 +1 ton : réussi');
 ok(/^Réussi ! Tu es en Kokin-jōshi/.test(bul()),'bulle de réussite ('+bul()+')');
 ok(/✓ Réussi/.test(d.getElementById('kotoDefiTxt').textContent) && d.getElementById('kotoDefiSuiv').style.display==='','Suivant › proposé');
 setTimeout(()=>{ try{
  const j=w.eval('__joue.slice()'); ok(j.length===26,'avant puis après joués (26 notes, '+j.length+')');
  ok(j[3]===58 && j[16]===60,'avant : Sib sur la corde 4, après : Do');
  d.getElementById('kotoDefiSuiv').click(); ok(/2\/14 → Gaku-jōshi/.test(d.getElementById('kotoDefiTxt').textContent),'défi suivant : hira → gaku');
  ok(JSON.parse(w.localStorage.getItem('gmmKoto')).defiN===1,'progression retenue');
  // défi à l'oreille : cible non nommée, ▶ Cible joue, pas de bulle qui trahit
  w.eval('_kotoDefiLancer(5)'); const t=d.getElementById('kotoDefiTxt').textContent;
  ok(/écoute la cible/.test(t) && !/Kumoi/.test(t),'à l\'oreille : cible non nommée ('+t+')');
  ok(d.getElementById('kotoDefiCible').style.display==='','▶ Cible visible');
  w.eval('__joue=[]'); d.getElementById('kotoDefiCible').click();
  setTimeout(()=>{ try{
   ok(w.eval('__joue.length')===13 && w.eval('__joue[5]')===64,'▶ Cible joue les 13 cordes (corde 6 sur Mi)');
   w.eval('_kotoBouger(5,1)'); ok(!/Tu es en/.test(bul()) || /Réussi/.test(bul()),'pas de nom qui trahit à mi-chemin');
   w.eval('_kotoBouger(10,1)'); ok(w.eval('_kotoDefi.reussi') && /Réussi ! Tu es en Kumoi depuis Sol/.test(bul()),'oreille réussie : Kumoi depuis Sol ('+bul()+')');
   // modes : dorien → éolien
   w.eval('_kotoDefiLancer(8)'); ok(/9\/14 → Éolien/.test(d.getElementById('kotoDefiTxt').textContent),'mode : Dorien → Éolien');
   w.eval('_kotoBouger(5,-1); _kotoBouger(12,-1)'); ok(w.eval('_kotoDefi.reussi'),'dorien → éolien réussi (la 6 descend)');
   d.getElementById('kotoDefiQuitter').click(); ok(!ov.classList.contains('defi') && w.eval('_kotoDefi')===null,'✕ Quitter');
   w.eval('_kotoBouger(5,1)'); ok(true,'après Quitter, les chevalets marchent toujours');
  }catch(e){ ok(false,'exception '+e.message); }
  console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },1800);
 }catch(e){ ok(false,'exception '+e.message); console.log(fail+' ÉCHEC(S)'); process.exit(1); } },4800);
 }catch(e){ ok(false,'exception '+e.message); console.log(fail+' ÉCHEC(S)'); process.exit(1); }
},1500);
