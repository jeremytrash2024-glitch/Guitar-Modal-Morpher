// v1708 — le manche de la grille montre un vrai arpège : par tierces (triade → 13e), depuis R/3/5/7, ou une qualité choisie ; les réglages s'appliquent tout de suite.
// v1731 : So What en quartes a maintenant un arpège fixé (arpJoue) ; on le retire ici pour tester le menu sur Ré m11.
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
let html=require('fs').readFileSync(process.argv[2],'utf8'); if(process.argv[3]==='sabotage') html=html.replace("if(_fbArp){ if(_fbArp._ch){ try{ const r=_fbArpDepuisAccord(_fbArp._ch); if(r){ r._ch=_fbArp._ch; return r; } }catch(e){} } return _fbArp; }","if(_fbArp) return _fbArp;");
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window, d=w.document; try{
 w.eval('enterApp(); var __g=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-quartes-sowhat"); __g.chords.forEach(c=>{ delete c.arpJoue; }); _loadGridOntoBoard(__g); renderGridChords(__g); _activeGrid=__g; _gridAudibleIdx=0; _fbArpMode=2; _fbArpDepuis=0; _fbArpExt=4; _fbArpQual="auto"; _syncArpBtn(); renderFretboard();');
 const N=w.eval('NOTES'), pcs=()=>[...w.eval('_fbArpCourant()').pcs].map(p=>N[p]).join(' '), labs=()=>[...new Set([...d.querySelectorAll('#board g.note-hit text')].map(t=>t.textContent))].sort().join(' ');
 ok(pcs()==="D F A C" && labs()==="5 R b3 b7",'Ré m11, par défaut : l\'arpège de 7e, Ré Fa La Do (R b3 5 b7)');
 const e=d.getElementById('boardExtBtn'); ok(e && e.style.display==="" && /7e/.test(e.textContent),'bouton « Arpège : 7e »');
 e.click(); ok(pcs()==="D F A C E" && /9e/.test(e.textContent) && labs().includes("9"),'9e : + Mi (9)');
 e.click(); ok(pcs()==="D F A C E G" && labs().includes("11"),'11e : + Sol (11)');
 e.click(); ok(pcs()==="D F A C E G B" && labs().includes("13"),'13e : + Si (13)');
 e.click(); ok(pcs()==="D F A" && /triade/.test(e.textContent),'triade');
 e.click(); ok(/7e/.test(e.textContent),'retour à la 7e');
 // le réglage « depuis » s'applique tout de suite, même avec l'arpège gardé de la lecture (_fbArp)
 w.eval('_fbArp=_fbArpDepuisAccord(__g.chords[0]); _fbArp._ch=__g.chords[0];');
 { const D=d.getElementById('boardDepuisBtn'); D.value='6'; D.dispatchEvent(new w.Event('change')); }  /* v1718 : menu */
 ok(pcs()==="C E G B" && labs()==="11 13 9 b7",'« Arpège depuis : 7 » change bien le manche pendant la lecture : Do Mi Sol Si (b7 9 11 13)');
 ok(e.style.display==="none",'avec « depuis », le bouton 7e/9e… s\'efface (l\'arpège Gardiner fait 4 notes)');
 { const D=d.getElementById('boardDepuisBtn'); D.value='0'; D.dispatchEvent(new w.Event('change')); }
 const q=d.getElementById('boardQualSel'); ok(q && q.options.length===19 && q.style.display==="",'choix de la qualité (auto + 18)');
 q.value="m7b5"; q.dispatchEvent(new w.Event('change')); ok(pcs()==="D F G# C" && labs().includes("b5"),'Qualité m7♭5 sur Ré : Ré Fa La♭ Do');
 q.value="13"; q.dispatchEvent(new w.Event('change')); ok(pcs().split(' ').sort().join(' ')==="B C D E F#" && labs().includes("13"),'Qualité 13 sur Ré : Ré Fa# Do Mi Si');
 q.value="auto"; q.dispatchEvent(new w.Event('change')); ok(pcs()==="D F A C",'auto : retour à l\'arpège par tierces');
 w.eval('_gridAudibleIdx=4; _fbArp=null; renderFretboard();'); ok(pcs()==="G A# D F",'Sol m11 (Sol dorien) : Sol Si♭ Ré Fa');
 w.eval('_fbArpMode=0; _syncArpBtn();'); ok(['boardExtBtn','boardQualSel','boardDepuisBtn'].every(id=>d.getElementById(id).style.display==="none"),'en « Manche : gamme », les réglages d\'arpège se cachent');
 ok(/v(170[8-9]|17[1-9]\d) · /.test(d.body.innerHTML),'badge ≥ v1708');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
