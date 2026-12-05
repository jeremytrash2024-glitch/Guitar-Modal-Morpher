const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; _mcJouerCouleur=()=>{};');
 d.getElementById('homeModalColor').click();
 const P=w.eval('MODAL_COLOR_PROGS.map(p=>({name:p.name,style:p.style,ecrits:p.steps.filter(s=>s.voicing).length,n:p.steps.length}))');
 ok(!P.some(p=>p.style==='Manouche'),'plus d\'étiquette « Manouche »');
 const lot=[['Respiration dorienne',9,2,7],['Groove mixolydien',2,4,3],['Mineur-majeur signature',3,3,8],['Tension altérée',9,3,2]];
 lot.forEach(([n,immo,corde,caseF])=>{
  const p=P.find(x=>x.name===n); ok(p && p.n===8 && p.ecrits===8 && p.style==='Jazz',n+' : 8 accords écrits, Jazz');
  const i=P.indexOf(p); const ps=d.getElementById('modalColorProg'); ps.value=String(i); ps.dispatchEvent(new w.Event('change'));
  const rs=d.getElementById('modalColorRoot'); rs.value='C'; rs.dispatchEvent(new w.Event('change'));
  const r=w.eval(`_modalSeq.steps.map((st,i)=>{ const J=_mcJoueInfo(i); const pcs=voicingToMidi(J.forme.voicing,J.tun).map(m=>((m%12)+12)%12);
    const acc=st.semis.map(x=>(st.rootPc+x)%12); return {ok:pcs.every(p=>acc.includes(p)), basse:pcs[0]===st.rootPc, immo:st.voicing.split("-")[${corde}]==="${caseF}" && pcs.includes(${immo}), lab:J.forme.label}; })`);
  ok(r.every(x=>x.lab==='Doigté de la grille' && x.ok && x.basse),n+' : doigtés justes, fondamentale en basse');
  ok(r.every(x=>x.immo),n+' : la note immobile au même endroit sous les 8 accords');
  ok(![...d.querySelectorAll('#modalColorChords .mc-sym')].some(e=>/\?|#[^4911]/.test(e.textContent)),n+' : noms '+[...d.querySelectorAll('#modalColorChords .mc-sym')].map(e=>e.textContent).join(' · '));
 });
 // Sim7b5 n'est plus un « passage »
 const i=P.findIndex(x=>x.name==='Respiration dorienne'); const ps=d.getElementById('modalColorProg'); ps.value=String(i); ps.dispatchEvent(new w.Event('change'));
 w.eval('_modalSeq.activate(4,true)'); ok(/Locrien · sa couleur : la b5 \(Fa\)/.test(d.getElementById('modalColorCouleur').textContent),d.getElementById('modalColorCouleur').textContent);
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
