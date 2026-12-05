const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; var __p=[]; playMidiNotes=(m,a,v)=>__p.push(m.slice().sort((x,y)=>x-y).join(",")); _mcJouerCouleur=()=>{};');
 d.getElementById('homeModalColor').click();
 const et=[...d.querySelectorAll('#modalColorPanel .mc-etape')].map(e=>e.textContent);
 ok(et.join('|')==="1Écoute|2Vois|3Joue l'accord",'trois étapes ('+et.join('|')+')');
 const cartes=[...d.querySelectorAll('#modalColorChords .mc-chord')];
 ok(cartes.length===4 && !d.querySelector('#modalColorChords svg'),'4 cartes compactes, sans diagramme');
 ok(cartes.map(c=>c.querySelector('.mc-pill').textContent).join(' ')==='6 b7 repos #4','pastilles : 6 b7 repos #4');
 const reg=d.getElementById('modalColorReglages');
 ok(reg && reg.tagName==='DETAILS' && !reg.open && reg.contains(d.getElementById('modalColorTempo')) && reg.contains(d.getElementById('modalColorBand')),'tempo, durée, groupe repliés');
 const joue=d.getElementById('modalColorJoue');
 ok(/Ré m7 · .* · 1\/\d/.test(joue.textContent),'étape 3 : Ré m7, forme 1 ('+joue.querySelector('.mc-forme div').textContent+')');
 const n=+joue.textContent.match(/1\/(\d+)/)[1]; ok(n>=4,'au moins 4 formes ('+n+')');
 cartes[1].click(); ok(/Sol 13 · /.test(joue.textContent),'l\'étape 3 suit l\'accord touché');
 const avant=w.eval('__p[0]');
 const suiv=[...joue.querySelectorAll('button')].find(b=>b.textContent==='›'); suiv.click();
 ok(/ 2\/\d/.test(d.getElementById('modalColorJoue').textContent),'› : forme 2');
 const f2=w.eval('__p[__p.length-1]'); ok(f2!==avant,'› fait entendre la nouvelle forme');
 w.eval('__p=[]'); cartes[0].click(); cartes[1].click(); ok(w.eval('__p[1]')===f2,'Sol 7 rejoué : la forme choisie ('+w.eval('__p[1]')+')');
 ok(!!d.getElementById('modalColorJoue').querySelector('button[class="mc-transport"]') && /Arpège et gammes de Sol 13/.test(d.getElementById('modalColorJoue').textContent),'lien 🎓 vers Penta↔Accords');
 // toutes les progressions ont une forme par accord
 const vide=w.eval(`MODAL_COLOR_PROGS.flatMap((p,i)=>{ _modalColorProgIdx=i; renderModalColor(); return _modalSeq.steps.map((s,j)=>_mcJoueInfo(j).formes.length?null:p.name+"#"+j).filter(Boolean); })`);
 ok(vide.length===0,'chaque accord de chaque progression a une forme ('+vide.join(', ')+')');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0);
},4000);
