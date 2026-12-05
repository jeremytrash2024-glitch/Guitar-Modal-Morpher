const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{};'); d.getElementById('homeModalColor').click();
 const coul=()=>{ const e=d.getElementById('modalColorCouleur'); return e?e.textContent:''; };
 const btn=d.getElementById('modalColorDegToggle');
 ok(/^Chiffres : depuis l'accord$/.test(btn.textContent),'bouton : Chiffres depuis l\'accord par défaut ('+btn.textContent+')');
 ok(/anneau violet/.test(coul()),'invite avant le premier accord');
 w.eval('_modalSeq.activate(0,true)');
 ok(coul()==='Ré m7 → Dorien · sa couleur : la 6 (Si)','Rém7 : la 6 dorienne ('+coul()+')');
 const svg=d.querySelector('#modalColorBoard svg');
 const viol=[...svg.querySelectorAll('circle')].filter(c=>c.getAttribute('stroke')==='#b56cff');
 ok(viol.length>=2,'Si en anneau violet ('+viol.length+')');
 ok(![...svg.querySelectorAll('circle')].some(c=>c.getAttribute('fill')==='#2ecc71'),'plus de pastille verte');
 const lab=c=>{ let t=c.nextSibling; return t&&t.textContent; };
 ok(viol.every(c=>lab(c)==='6'),'la pastille violette dit 6');
 const gold=[...svg.querySelectorAll('circle')].filter(c=>c.getAttribute('fill')==='#f5c518');
 ok(gold.length && gold.every(c=>lab(c)==='R'),'le R doré est la fondamentale comptée');
 btn.click(); ok(btn.textContent==='Chiffres : depuis Do','bascule : depuis Do');
 const svg2=d.querySelector('#modalColorBoard svg');
 ok([...svg2.querySelectorAll('circle')].filter(c=>c.getAttribute('stroke')==='#b56cff').every(c=>lab(c)==='7'),'depuis Do, le Si se lit 7');
 w.eval('_modalSeq.activate(1,true)'); ok(coul()==='Sol 13 → Mixolydien · sa couleur : la b7 (Fa)','Sol13 : la b7 ('+coul()+')');
 w.eval('_modalSeq.activate(2,true)'); ok(/repos/.test(coul()),'Do maj7 : le repos');
 w.eval('_modalSeq.activate(3,true)'); ok(coul()==='Fa maj7 → Lydien · sa couleur : la #4 (Si)','Fa maj7 : la #4 ('+coul()+')');
 const ps=d.getElementById('modalColorProg'); ps.value=String(w.eval('MODAL_COLOR_PROGS.findIndex(p=>p.name==="Boucle phrygienne")')); ps.dispatchEvent(new w.Event('change'));
 w.eval('_modalSeq.activate(1,true)'); ok(coul()==='Réb → bII · sa couleur : la b2 de Do (Réb)','bII : Réb ('+coul()+')');
 const rs=d.getElementById('modalColorRoot'); rs.value='D'; rs.dispatchEvent(new w.Event('change'));
 btn.click(); btn.click(); ok(/depuis l'accord|depuis Ré/.test(btn.textContent),'le bouton suit la tonique ('+btn.textContent+')');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
