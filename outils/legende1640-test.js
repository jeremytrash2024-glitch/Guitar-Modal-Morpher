// v1640 — la légende sous le manche ne répète plus le nom de gamme (déjà dans le bandeau 🎯 du haut, qui le joue au tap).
// Elle garde les annonces d'étapes (pays) des grilles qui en ont. Lancer : node outils/legende1640-test.js complet.html
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const PAYS=process.env.PAYS_GRID;
setTimeout(async ()=>{ const w=dom.window, d=w.document, tick=ms=>new Promise(r=>setTimeout(r,ms||0));
 const lab=()=>(d.getElementById('paysLabel')||{}).textContent||'';
 w.eval('initAudio=()=>{}; toggleGridPlay=function(){};');
 w.eval('_emoJouerGrille("jz-basse-marche")'); await tick(400);
 w.eval('_paysPause=0; _paysDernier=null;');
 const vus=[];
 for(let k=0;k<6;k++){ w.eval('_paysAfficher(_activeGrid.chords['+k+'])'); vus.push(lab()); }
 ok(vus.every(x=>x===''),'en lecture, six accords : la légende reste vide ('+JSON.stringify(vus)+')');
 const h=d.getElementById('gridScaleNow').textContent;
 ok(/^🎯 \S+ /.test(h),'le bandeau du haut donne toujours la gamme : « '+h+' »');
 // une légende restée d'avant (nom de grille, vieille annonce) se vide sur une grille sans étapes
 w.eval('var e=document.getElementById("paysLabel")||document.body.appendChild(Object.assign(document.createElement("div"),{id:"paysLabel"})); e.textContent="Ré mixolydien"; _paysDernier=null;');
 w.eval('_paysAfficher(_activeGrid.chords[1])'); ok(lab()==='','un texte resté d\'avant s\'efface au changement d\'accord');
 w.eval('document.getElementById("paysLabel").textContent="La dorien";'); w.eval('_paysAfficher(null); _gammeVoir(1)'); await tick();
 ok(lab()==='','à l\'arrêt, ‹ › ne réécrit pas de nom de gamme');
 w.eval('_gridMontrerGamme(_activeGrid.chords[1])'); await tick(); ok(lab()==='','carte touchée à l\'arrêt : rien en bas');
 // grille à étapes : l'annonce reste
 const id='cin-tour-du-monde-mi';   // grille à étapes (pays)
 if(id){ w.eval('_emoJouerGrille('+JSON.stringify(id)+')'); await tick(400); w.eval('_paysPause=0; _paysDernier=null; _paysTexte=null;');
   const i=w.eval('_activeGrid.chords.findIndex(c=>c.pays)'); const p=w.eval('_activeGrid.chords['+i+'].pays');
   w.eval('_paysAfficher(_activeGrid.chords['+i+'])'); ok(lab()===p,'grille « '+id+' » : l\'étape s\'annonce (« '+lab()+' »)');
   w.eval('_paysAfficher(null); _gammeVoir(1)'); await tick(); ok(lab()===p,'à l\'arrêt, ‹ › laisse l\'annonce d\'étape en place');
 } else ok(false,'aucune grille à étapes trouvée');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
},1500);
