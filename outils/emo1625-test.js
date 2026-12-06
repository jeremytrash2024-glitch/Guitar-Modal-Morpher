const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); const errs=[]; vc.on('jsdomError',e=>errs.push(String(e.message||e)));
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(async ()=>{ const w=dom.window,d=w.document; const tick=(ms)=>new Promise(r=>setTimeout(r,ms||0));
 w.eval('initAudio=()=>{}; playMidiNotes=()=>{}; toggleGridPlay=function(gr,btn){ window.__joue=gr&&gr.id; };');
 const gid=()=>w.eval('_activeGrid&&_activeGrid.id');
 // 1) depuis la palette : Triste → Corelli
 w.eval('openEmotions()'); await tick();
 const cartes=[...d.querySelectorAll('#emoGrid .home-card')];
 cartes[cartes.findIndex(c=>c.textContent.includes('Triste'))].click(); await tick();
 d.getElementById('emoGrillesBtn').click(); await tick();
 [...d.querySelectorAll('#emoPlayList .emo-grille')][2].click(); await tick(300);
 ok(gid()==='cla-folia-corde-si','Corelli joue');
 const es=d.getElementById('emoSwitch'), ew=d.getElementById('emoSwitchWrap');
 ok(es && ew && ew.style.display!=='none','menu Émotion visible sur l\'écran de jeu');
 ok(es && /Triste/.test(es.selectedOptions[0].textContent) && es.options.length===16,'il est sur « Triste », 16 émotions');
 ok(ew && ew.nextSibling===d.getElementById('vampSwitchWrap'),'juste au-dessus du choix de grille');
 const vs=d.getElementById('vampSwitch');
 ok(vs && vs.options.length===4 && /Corelli/.test(vs.selectedOptions[0].textContent),'choix de grille = les 4 grilles de Triste');
 // 2) changer d'émotion par ▷ : Héroïque → 1re grille lancée
 w.__joue=null; ew.querySelectorAll('button')[1].click(); await tick(300);
 ok(gid()==='rock-echelle-mixolydien' && w.__joue==='rock-echelle-mixolydien','▷ : Héroïque, sa 1re grille chargée et lancée ('+gid()+'/'+w.__joue+')');
 ok(/Héroïque/.test(d.getElementById('emoSwitch').selectedOptions[0].textContent),'le menu suit');
 ok(d.getElementById('vampSwitch').options.length===3,'choix de grille = les 3 de Héroïque');
 // par le menu : Oriental
 const s2=d.getElementById('emoSwitch'); const io=[...s2.options].findIndex(o=>/Oriental/.test(o.textContent));
 s2.selectedIndex=io; s2.dispatchEvent(new w.Event('change')); await tick(300);
 ok(gid()==='prog-brosh-fa-immobile' && w.__joue==='prog-brosh-fa-immobile','menu : Oriental lancé');
 // ◁ depuis la 1re émotion boucle sur la dernière
 const s3=d.getElementById('emoSwitch'); s3.selectedIndex=0; s3.dispatchEvent(new w.Event('change')); await tick(300);
 d.getElementById('emoSwitchWrap').querySelectorAll('button')[0].click(); await tick(300);
 ok(gid()==='jz-echmel-altere','◁ sur la 1re : boucle sur « Tension maximale »');
 // 3) écran Jouer : rangé par émotion
 ok(d.getElementById('axeToggle').textContent==='Ranger par : émotion','écran Jouer : « Ranger par : émotion »');
 ok(/Tension/.test(d.getElementById('famSelect').selectedOptions[0].textContent) && d.getElementById('axeLabelTexte').textContent==='Émotion','menu de gauche = émotion en cours');
 // cycle du bouton
 w.eval('_axe="style"; _remplirAxe();'); const at=d.getElementById('axeToggle');
 at.click(); const a1=at.textContent; at.click(); const a2=at.textContent; at.click(); const a3=at.textContent;
 ok(a1==='Ranger par : leçon' && a2==='Ranger par : émotion' && a3==='Ranger par : style','bouton : style → leçon → émotion → style');
 // 4) une grille de style normale : pas de menu Émotion
 w.eval('_axe="style"; _remplirAxe(); enterPlay();'); await tick(200);
 const ew2=d.getElementById('emoSwitchWrap'); ok(!ew2 || ew2.style.display==='none','grille par style : pas de menu Émotion');
 ok(errs.length===0,'aucune erreur JS'+(errs.length?' : '+errs.slice(0,2).join(' | '):''));
 console.log(fail?fail+' ÉCHEC(S)':'TOUT VERT'); process.exit(fail?1:0); },3500);
