const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 // faux contexte audio qui note les fréquences
 w.eval(`var __f=[], __g=[];
 function FP(v){ return {value:v, setValueAtTime(x){this.value=x;}, linearRampToValueAtTime(){}, exponentialRampToValueAtTime(){}, setTargetAtTime(x){this.value=x; __f.push(x);} }; }
 audioCtx={currentTime:1, createGain(){return {gain:FP(1),connect(){},disconnect(){}}}, createBiquadFilter(){return {type:'',frequency:FP(0),connect(){},disconnect(){}}},
  createOscillator(){return {type:'',frequency:FP(0),connect(){},disconnect(){},start(){},stop(){}}}};
 initAudio=()=>{}; playMidiNotes=()=>{}; _outBus=()=>({}); _mcJouerCouleur=(m,du,de)=>__g.push([m,du,de]);`);
 d.getElementById('homeModalColor').click();
 const ped=d.getElementById('modalColorPedal'), coul=d.getElementById('modalColorCoul');
 ok(coul && coul.textContent==='Note de couleur : oui','bouton Note de couleur, oui par défaut');
 w.eval('_modalSeq.activate(0)');   // Rém7, au toucher
 const g=w.eval('__g.slice()');
 ok(g.length===1 && g[0][0]%12===11,'au toucher, la guitare joue le Si ('+JSON.stringify(g)+')');
 ok(g[0][0]>=70 && g[0][0]<=81 && g[0][2]>0.3,'au-dessus, après l\'accord');
 w.eval('_modalSeq.activate(2)'); ok(w.eval('__g.length')===1,'Do maj7 (repos) : pas de note');
 w.eval('_modalSeq.activate(1,false,3.7)'); const g2=w.eval('__g[__g.length-1]');
 ok(g2[0]%12===5 && Math.abs(g2[2]-0.88)<0.02,'en lecture : le Fa sur le 2e temps ('+JSON.stringify(g2)+')');
 w.eval('_modalSeq.activate(0,true)'); ok(w.eval('__g.length')===2,'silencieux : rien');
 // pédale
 ped.click(); ok(ped.textContent==="Pédale : suit l'accord",'1er appui : suit l\'accord');
 const oscF=()=>w.eval('_modalPedalOscs.map(o=>o.osc.frequency.value)');
 const hz=m=>440*Math.pow(2,(m-69)/12);
 ok(Math.abs(oscF()[0]-hz(38))<0.5,'la pédale démarre sur Ré, l\'accord en cours ('+oscF()[0].toFixed(1)+')');
 w.eval('_modalSeq.activate(1,true)'); ok(Math.abs(oscF()[0]-hz(43))<0.5,'Sol7 : la pédale passe sur Sol2, pas plus grave que La1 ('+oscF()[0].toFixed(1)+')');
 ped.click(); ok(ped.textContent==='Pédale : tonique','2e appui : tonique');
 ok(Math.abs(oscF()[0]-hz(36))<0.5,'tonique : Do');
 w.eval('_modalSeq.activate(0,true)'); ok(Math.abs(oscF()[0]-hz(36))<0.5,'tonique : ne bouge pas sous Rém7');
 ped.click(); ok(ped.textContent==='Pédale : non' && w.eval('_modalPedalOscs.length')===0,'3e appui : coupée');
 coul.click(); ok(coul.textContent==='Note de couleur : non','Note de couleur : non');
 w.eval('_modalSeq.activate(0)'); ok(w.eval('__g.length')===2,'coupée : plus de note');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
