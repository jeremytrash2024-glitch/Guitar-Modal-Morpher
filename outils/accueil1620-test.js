const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(async ()=>{ const w=dom.window,d=w.document; w.eval('initAudio=()=>{}; playMidiNotes=()=>{};');
 const vis=()=>["pentaMapPanel","modalColorPanel","chordMelodyPanel","voiceLeadingPanel","emotionsPanel","playPanel"].filter(id=>!d.getElementById(id).classList.contains("hidden"));
 const tick=()=>new Promise(r=>setTimeout(r,0));
 // situation de Jérémy : Penta↔Accords resté ouvert, puis on ouvre Couleurs modales depuis l'accueil
 d.getElementById('pentaMapPanel').classList.remove('hidden'); await tick();
 d.getElementById('homeCards').classList.remove('hidden');
 d.getElementById('homeModalColor').click(); await tick();
 ok(vis().join()==='modalColorPanel','Couleurs modales seul ouvert ('+vis().join()+')');
 // et dans l'autre sens : 🎓 depuis Couleurs modales puis retour
 w.eval('openPentaMapAtChord("D","m7")'); await tick(); ok(vis().join()==='pentaMapPanel','🎓 : Penta↔Accords seul');
 d.getElementById('pentaMapBackBtn').click(); await tick(); ok(vis().join()==='modalColorPanel','retour : Couleurs modales seul');
 console.log(fail?fail+' ÉCHEC(S)':'TOUT VERT'); process.exit(fail?1:0); },3500);
