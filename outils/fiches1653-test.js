// v1653 — Couleurs modales : chaque doigté écrit est une forme des fiches d'accords de Jérémy (Djangolizer + jazz-guitar-licks),
// et les mécanismes des grilles retouchées tiennent toujours (note tenue, ligne qui descend, main qui ne saute pas).
// node outils/fiches1653-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8'); const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
const IV={R:0,b9:1,9:2,'#9':3,b3:3,3:4,b5:6,5:7,'#5':8,6:9,13:9,bb7:9,b7:10,7:11}, TUN=[40,45,50,55,59,64];
const CH={maj:['R 5 R 3 5 R','x R 5 R 3 x','3 x R 5 R x'],'6':['R x 6 3 5 x','R 5 R 3 6 x','x R 3 6 x 5'],maj7:['R x 7 3 5 x','x R 5 7 3 x'],
 maj9:['R? 3 7 9 5 x','x R 3 7 9 x','R 3 7 9 x x','x x R 3 7 9'],'6/9':['R x 6 9 5 x','R 5 R 3 6 9','x R 3 6 9 5'],m:['R 5 R b3 5 R','x R 5 R b3 5'],
 m6:['R x 6 b3 5 x','R 5 R b3 6 x','x 6 b3 5 R x'],m9:['R x b7 b3 5 9','5 R? b3 b7 9 x'],
 m7:['R x b7 b3 5 x','5 R? b3 b7 b3 x','x R x b7 b3 5','x R 5 b7 b3 x','x x R 5 b7 b3','x x R b3 5 b7'],mM7:['R 5 7 b3 5 R','x R x 7 b3 5'],
 m7b5:['R x b7 b3 b5 x','x R b5 b7 b3 x'],'7':['R x b7 3 5 x','5 x 3 b7 R x'],'7b9':['b9 x b7 3 5 x','5 R? 3 b7 b9 x'],
 '9':['R? 3 b7 9 5 x','x R 3 b7 9 5','x R 3 b7 9 x','R 3 b7 9 x x','x x R 3 b7 9'],'7#9':['R 3 b7 #9 5 x','x R 3 b7 #9 x'],
 '13':['R x b7 3 13 x','x R x b7 3 13'],dim7:['R x bb7 b3 b5 x','x R b5 bb7 b3 x']};
const TYP={'0,4,7':'maj','0,3,7':'m','0,4,7,11':'maj7','0,3,7,10':'m7','0,4,7,10':'7','0,3,6,10':'m7b5','0,3,6,9':'dim7','0,3,7,11':'mM7'};
function place(form,root){ const t=form.split(' '); let rs=t.findIndex(x=>x==='R'||x==='R?'); if(rs<0) rs=0; const out=[];
 for(let rf=0;rf<24;rf++){ if((TUN[rs]+rf)%12!==root) continue;
  const fr=t.map((x,s)=>{ if(x==='x'||x==='R?') return 'x'; const tg=(TUN[rs]+rf+IV[x])%12; let best=null; for(let f=rf-4;f<=rf+4;f++) if(((TUN[s]+f)%12+12)%12===tg&&(best===null||Math.abs(f-rf)<Math.abs(best-rf))) best=f; return best; });
  out.push(fr.join('-')); } return out; }
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; _mcJouerCouleur=()=>{};');
 if(SAB) w.eval('MODAL_COLOR_PROGS.find(p=>p.name==="Montée jazz").steps[3].voicing="x-3-x-2-4-3"');
 const P=w.eval(`MODAL_COLOR_PROGS.map(p=>{ const F=SCALES[p.parent.family].modes[p.parent.idx].formula, n=F.length;
   return {name:p.name, steps:p.steps.map(st=>{ let rel,iv; if(st.explicit){ rel=st.rootPc!==undefined?st.rootPc:F[st.rootDeg]; iv=st.iv; }
     else { const ix=st.seventh?[0,2,4,6]:[0,2,4]; const se=ix.map(i=>F[(st.deg+i)%n]+12*Math.floor((st.deg+i)/n)); rel=F[st.deg]; iv=se.map(x=>((x-se[0])%12+12)%12); }
     return {root:((rel%12)+12)%12, iv, nom:st.nom||null, v:st.voicing}; })}; })`);
 const hors=[];
 P.forEach(p=>p.steps.forEach((st,i)=>{ const k=[...new Set(st.iv.map(x=>x%12))].sort((a,b)=>a-b).join(','); const typ=st.nom||TYP[k];
   const forms=CH[typ]||[]; if(!forms.some(f=>place(f,st.root).includes(st.v))) hors.push(p.name+' #'+(i+1)+' '+typ+' '+st.v); }));
 ok(hors.length===0,'les 23 grilles : tous les doigtés sont des formes des fiches'+(hors.length?' — hors fiches : '+hors.join(' ; '):''));
 const g=n=>P.find(p=>p.name===n).steps.map(s=>s.v.split('-'));
 // note tenue
 ok(g('Tension altérée').every(v=>v[2]==='7'),'Tension altérée : le La tenu sous les 8 accords (corde de Ré, case 7)');
 ok(g('Mineur-majeur signature').every(v=>v[3]==='8'),'Mineur-majeur signature : le Mib tenu sous les 8 accords (corde de Sol, case 8)');
 const mj=g('Montée jazz'); ok(mj[2][2]==='9'&&mj[3][2]==='7','Montée jazz : le Si (corde de Ré, case 9) descend sur le La (case 7)');
 ok(g('Modale montante').map(v=>v[1]).join(',')==='3,5,7,9','Modale montante : fondamentale sur la corde de La, 3 → 5 → 7 → 9');
 // la main ne saute pas dans Tension altérée
 const c=v=>{ const n=v.filter(x=>x!=='x').map(Number); return n.reduce((a,b)=>a+b,0)/n.length; };
 const ta=g('Tension altérée'); let saut=0; for(let i=1;i<ta.length;i++) saut=Math.max(saut,Math.abs(c(ta[i])-c(ta[i-1])));
 ok(saut<=1.5,'Tension altérée : la main reste en case 6-8 (plus grand déplacement '+saut.toFixed(2)+' case)');
 // notes justes : chaque doigté ne joue que des notes de son accord
 const faux=[]; P.forEach(p=>p.steps.forEach((st,i)=>{ const pc=st.v.split('-').map((x,s)=>x==='x'?null:(TUN[s]+ +x)%12).filter(x=>x!==null);
   const acc=st.iv.map(x=>(st.root+x)%12); if(!pc.every(x=>acc.includes(x))) faux.push(p.name+' #'+(i+1)); }));
 ok(faux.length===0,'chaque doigté ne joue que les notes de son accord'+(faux.length?' : '+faux.join(', '):''));
 ok(w.document.body.innerHTML.includes('v1653 · 11/12'),'badge v1653 · 11/12');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
