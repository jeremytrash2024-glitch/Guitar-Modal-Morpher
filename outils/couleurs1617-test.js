const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; _mcJouerCouleur=()=>{};');
 d.getElementById('homeModalColor').click();
 const P=w.eval('MODAL_COLOR_PROGS.map(p=>({name:p.name,n:p.steps.length,e:p.steps.filter(s=>s.voicing).length,style:p.style}))');
 const attendu={'Les quatre couleurs':['Ré m7 · Sol 13 · Do maj7 · Fa maj7','10-x-10-10-10-x|3-x-3-4-5-x|8-x-9-9-8-x|x-8-10-9-10-x'],
  'Tour ii-V-I':['Ré m7 · Sol 13 · Do maj7 · Do 6/9','x-5-7-5-6-x|3-x-3-4-5-x|x-3-5-4-5-x|x-3-2-2-3-3'],
  'Backdoor':['Ré m7 · Sib 7 · Do maj7 · Do 6/9','x-5-7-5-6-x|6-x-6-7-6-x|x-3-5-4-5-x|x-3-2-2-3-3'],
  'Montée jazz':['Ré m7 · Sol 7 · Do mMaj7 · Do m6','x-5-x-5-6-5|3-x-3-4-3-x|x-3-x-4-4-3|x-3-x-2-4-3']};
 Object.entries(attendu).forEach(([n,[noms,vv]])=>{
  const p=P.find(x=>x.name===n); ok(p&&p.n===4&&p.e===4&&p.style==='Jazz',n+' : 4 accords écrits, Jazz');
  const ps=d.getElementById('modalColorProg'); ps.value=String(P.indexOf(p)); ps.dispatchEvent(new w.Event('change'));
  const rs=d.getElementById('modalColorRoot'); rs.value='C'; rs.dispatchEvent(new w.Event('change'));
  const nm=[...d.querySelectorAll('#modalColorChords .mc-sym')].map(e=>e.textContent).join(' · '); ok(nm===noms,n+' : '+nm);
  ok(w.eval('_modalSeq.steps.map(s=>s.voicing).join("|")')===vv,n+' : doigtés');
  const r=w.eval(`_modalSeq.steps.map((st,i)=>{ const J=_mcJoueInfo(i); const pcs=voicingToMidi(J.forme.voicing,J.tun).map(m=>((m%12)+12)%12);
    const acc=st.semis.map(x=>(st.rootPc+x)%12); return pcs.every(p=>acc.includes(p)) && pcs[0]===st.rootPc && J.forme.label==='Doigté de la grille'; })`);
  ok(r.every(Boolean),n+' : notes justes, fondamentale en basse, forme 1 écrite');
 });
 // gamme fixe respectée : aucune note hors gamme sauf les accords marqués « emprunté »
 const hors=w.eval(`MODAL_COLOR_PROGS.flatMap((p,i)=>{ _modalColorProgIdx=i; renderModalColor(); const pm=SCALES[p.parent.family].modes[p.parent.idx]; const g=pm.formula.map(x=>(_modalSeq.rootIdx+x)%12);
   return _modalSeq.steps.map((st,j)=>{ if(p.steps[j].borrowed||!st.voicing) return null; const J=_mcJoueInfo(j); const out=voicingToMidi(J.forme.voicing,J.tun).map(m=>((m%12)+12)%12).filter(x=>!g.includes(x)); return out.length? p.name+"#"+j : null; }).filter(Boolean); })`);
 ok(hors.length===0,'aucun doigté écrit hors de la gamme fixe ('+hors.join(', ')+')');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
