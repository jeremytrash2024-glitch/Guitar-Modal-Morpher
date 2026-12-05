const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; var __p=[]; playMidiNotes=(m)=>__p.push(m.slice().sort((a,b)=>a-b)); _mcJouerCouleur=()=>{};');
 d.getElementById('homeModalColor').click();
 const noms=w.eval('MODAL_COLOR_PROGS.map(p=>p.name)');
 ok(noms.length===23 && !noms.includes('Cadence phrygienne') && noms.includes('Boucle phrygienne'),'doublon phrygien retiré (23 progressions)');
 ok(['Vamp dorien-mixo','Vamp éolien-lydien','Flottement lydien'].every(n=>!noms.includes(n)),'les trois vamps remplacées');
 const ouvrir=(n,root)=>{ const ps=d.getElementById('modalColorProg'); ps.value=String(noms.indexOf(n)); ps.dispatchEvent(new w.Event('change'));
   if(root){ const rs=d.getElementById('modalColorRoot'); rs.value=root; rs.dispatchEvent(new w.Event('change')); } };
 const cartes=()=>[...d.querySelectorAll('#modalColorChords .mc-sym')].map(e=>e.textContent).join(' · ');
 // chaque doigté écrit sonne bien les notes de son accord, et garde la note immobile
 const verif=(n,immo)=>{ ouvrir(n,'C');
  const r=w.eval(`_modalSeq.steps.map((st,i)=>{ const J=_mcJoueInfo(i); const pcs=voicingToMidi(J.forme.voicing,J.tun).map(m=>((m%12)+12)%12);
    const acc=st.semis.map(x=>(st.rootPc+x)%12); return {lab:J.forme.label, ok:pcs.every(p=>acc.includes(p)), basse:pcs[0]===st.rootPc, immo:pcs.includes(${immo})}; })`);
  ok(r.every(x=>x.lab==='Doigté de la grille'),n+' : forme 1 = doigté de la grille');
  ok(r.every(x=>x.ok),n+' : chaque doigté ne joue que des notes de son accord');
  ok(r.every(x=>x.basse),n+' : fondamentale en basse partout');
  ok(r.every(x=>x.immo),n+' : la note immobile est dans chaque accord'); };
 verif('Le Si reste au cœur',11); ok(cartes()==='Ré m6 · Sol 9 · Ré m6 · Sol 9 · Fa maj7#11 · Mi m7 · Do maj7 · Sol 9','noms : '+cartes());
 verif('Le Sol ne bouge pas',7); ok(cartes()==='Do m7 · La♭ maj7 · Do m7 · La♭ maj7 · Si♭ 6 · Mi♭ 6/9 · La♭ maj7 · Si♭ 6' || /Do m7 · .*6\/9/.test(cartes()),'noms : '+cartes());
 verif('Le Mi suspendu',4); ok(/Fa maj7 · Do maj7 .* Sol 6\/9$/.test(cartes()),'noms : '+cartes());
 // même case pour la note immobile : corde de Ré case 9
 ouvrir('Le Si reste au cœur','C'); ok(w.eval('_modalSeq.steps.every(st=>st.voicing.split("-")[2]==="9")'),'le Si toujours sur la corde de Ré, case 9');
 // transposition : en Ré, tout monte de 2 cases
 ouvrir('Le Si reste au cœur','D'); ok(w.eval('_modalSeq.steps[0].voicing')==='12-x-11-12-12-x','en Ré : Mim6 12-x-11-12-12-x');
 ouvrir('Le Si reste au cœur','A'); ok(w.eval('_modalSeq.steps[0].voicing')==='7-x-6-7-7-x','en La : descend de 3 cases (7-x-6-7-7-x)');
 // la lecture joue le doigté écrit
 ouvrir('Le Si reste au cœur','C'); w.eval('__p=[]; _modalSeq.activate(1)'); ok(w.eval('__p[0].join(",")')==='55,59,65,69,74','Sol9 joué : x-10-9-10-10-10 ('+w.eval('__p[0].join(",")')+')');
 // Montée jazz : la b6
 ouvrir('Montée jazz','C'); w.eval('_modalSeq.activate(1,true)'); ok(/la b6 \(Mib\)/.test(d.getElementById('modalColorCouleur').textContent),'Montée jazz : '+d.getElementById('modalColorCouleur').textContent);
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
