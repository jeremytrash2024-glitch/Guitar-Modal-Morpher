const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; _mcJouerCouleur=()=>{};');
 d.getElementById('homeModalColor').click();
 const sans=w.eval('MODAL_COLOR_PROGS.filter(p=>p.steps.some(s=>!s.voicing)).map(p=>p.name)');
 ok(sans.length===0,'toutes les progressions ont leurs doigtés écrits ('+sans.join(', ')+')');
 const attendu={'Andalouse diatonique':'Do m7 · Sib m7 · Lab maj7 · Sol m7♭5','Andalouse flamenco':'Do m7 · Sib m7 · Lab maj7 · Sol 7','Boucle phrygienne':'Do m · Réb · Do m',
  'Cadence classique mineure':'Do mMaj7 · Fa m · Sol 7♭9 · Do mMaj7','Couleur augmentée':'Do m · Lab maj7 · Sol 7','Flamenco tendu':'Sol 7 · Lab maj7 · Sol 7',
  'Cadence andalouse harmonique':'Do m · Si dim7 · Lab maj7 · Sol 7','Épique cinématique':'Do m · Lab · Sib · Sol 7 · Do m'};
 const noms=w.eval('MODAL_COLOR_PROGS.map(p=>p.name)');
 Object.entries(attendu).forEach(([n,a])=>{ const ps=d.getElementById('modalColorProg'); ps.value=String(noms.indexOf(n)); ps.dispatchEvent(new w.Event('change'));
  const rs=d.getElementById('modalColorRoot'); rs.value='C'; rs.dispatchEvent(new w.Event('change'));
  const nm=[...d.querySelectorAll('#modalColorChords .mc-sym')].map(e=>e.textContent).join(' · '); ok(nm===a,n+' : '+nm); });
 // contrôle général sur les 23 progressions
 const r=w.eval(`MODAL_COLOR_PROGS.flatMap((p,i)=>{ _modalColorProgIdx=i; renderModalColor(); const pm=SCALES[p.parent.family].modes[p.parent.idx]; const g=pm.formula.map(x=>(_modalSeq.rootIdx+x)%12);
   return _modalSeq.steps.map((st,j)=>{ const J=_mcJoueInfo(j); const pcs=voicingToMidi(J.forme.voicing,J.tun).map(m=>((m%12)+12)%12); const acc=st.semis.map(x=>(st.rootPc+x)%12);
     const pb=[]; if(J.forme.label!=='Doigté de la grille') pb.push('forme'); if(!pcs.every(x=>acc.includes(x))) pb.push('notes'); if(pcs[0]!==st.rootPc) pb.push('basse');
     if(!p.steps[j].borrowed && pcs.some(x=>!g.includes(x))) pb.push('hors gamme');
     const fr=J.forme.voicing.filter(v=>v&&!v.muted&&v.fret!=null).map(v=>v.fret); if(Math.max(...fr)-Math.min(...fr)>3) pb.push('écart'); if(fr.some(x=>x===0)) pb.push('corde à vide');
     return pb.length? p.name+"#"+j+":"+pb.join("/") : null; }).filter(Boolean); })`);
 ok(r.length===0,'23 progressions : doigté écrit, notes justes, fondamentale en basse, dans la gamme, écart ≤ 3, sans corde à vide ('+r.join(', ')+')');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
