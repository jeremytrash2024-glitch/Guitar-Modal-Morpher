const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const html=require('fs').readFileSync(process.argv[2],'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; w.Element.prototype.scrollIntoView=function(){}; }});
const w=dom.window, d=w.document; let fail=0; const ok=(c,m)=>{ console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++; };
const gam=()=>d.getElementById('kotoGamme').textContent, bul=()=>{ const b=d.getElementById('kotoBulle'); return b && b.classList.contains('vue') ? b.textContent : ''; };
setTimeout(()=>{ try{
 w.eval('initAudio=()=>{}; _kotoPincer=()=>({src:null,rate:1,presse:0,i:0}); _kotoBuffer=()=>({b:{},rate:1});');
 w.eval('_kotoOuvrir(); _kotoChoisir({acc:"jp:hira", ton:2, suivre:false, chev:{}})');
 ok(typeof w._kotoReconnaitre==='function','fonction de reconnaissance');
 // hira → kokin : cordes 4 et 9 montent d'un ton
 w.eval('_kotoBouger(3,1); _kotoBouger(3,1); _kotoBouger(8,1)');
 ok(/réglé/.test(gam()) && !/Kokin/.test(gam()),'étape intermédiaire : réglé ('+gam()+')');
 w.eval('_kotoBouger(8,1)');
 ok(gam()==='Kokin-jōshi · Ré','reconnu : Kokin ('+gam()+')');
 ok(bul()==='→ Tu es en Kokin-jōshi','bulle Kokin ('+bul()+')');
 ok(/Guitare : phrygien sans tierce, la b2 puis la b7/.test(d.getElementById('kotoFiche').textContent),'conseil guitare de kokin');
 ok(/→ Tu es en Kokin-jōshi/.test(d.getElementById('kotoFiche').textContent) && /Base : Hira/.test(d.getElementById('kotoFiche').textContent),'fiche : reconnu + base');
 // puis cordes 6 et 11 +½ → gaku
 w.eval('_kotoBouger(5,1); _kotoBouger(10,1)');
 ok(gam()==='Gaku-jōshi · Ré','reconnu : Gaku ('+gam()+')');
 // retour à la base : plus rien de reconnu
 d.getElementById('kotoRemettre').click(); ok(gam()==='Hira-jōshi · Ré','remis : Hira');
 // une gamme de l'app (même tonique) : hira Ré, corde 4 et 9 −½ (Sib→La)… on cherche simplement un cas connu : Ré phrygien = cordes ? on teste la fonction
 const r1=w.eval('_kotoReconnaitre([62,64,65,67,69,71,72].map(x=>x+0),2)'); ok(r1 && r1.nom==='Dorien' && r1.depuis===2,'Ré Mi Fa Sol La Si Do depuis Ré = Dorien');
 const r2=w.eval('_kotoReconnaitre([64,65,69,71,74],0)'); ok(r2 && r2.depuis!==0,'gamme reconnue depuis une autre note que la tonique ('+(r2&&r2.nom)+' depuis '+(r2&&r2.depuis)+')');
 const r3=w.eval('_kotoReconnaitre([60,61,62,63,66],0)'); ok(r3===null,'rien de connu → null');
 // affichage « = X depuis Mi » : on force un réglage dont la gamme part d'une autre note
 // hira Ré (Ré Mib Sol La Sib) ; corde 1 et 5 et 10 (Ré) −½ → Do# : Do# Mib Sol La Sib
 w.eval('_kotoChoisir({chev:{}})');
 w.eval('_kotoBouger(0,-1); _kotoBouger(4,-1); _kotoBouger(9,-1)');
 const g=gam(), rec=w.eval('_kotoMienRegle().reconnu');
 ok(rec===null || /depuis/.test(rec) ? true : g.indexOf(rec)===0,'nom cohérent ('+g+' / '+rec+')');
 if(rec && /depuis/.test(rec)) ok(g==='= '+rec,'titre « = … depuis … »');
 // la tonique ne fait pas partie des notes : on cherche depuis les autres
 w.eval('_kotoChoisir({chev:{}})'); w.eval('_kotoBouger(5,1)'); w.eval('_kotoBouger(10,1)');
 ok(gam()==='= Kumoi depuis Sol','hira, les deux Mib +½ : titre « = Kumoi depuis Sol » ('+gam()+')');
 ok(bul()==='→ Tu es en Kumoi depuis Sol','bulle depuis Sol ('+bul()+')');
 ok(/Guitare : joue Kumoi depuis Sol/.test(d.getElementById('kotoFiche').textContent),'conseil : joue Kumoi depuis Sol');
 ok(w.eval('_kotoRef()')===2,'les degrés restent comptés depuis Ré');
 ok(w.eval('_kotoCatalogue().length')>=5+60,'catalogue : koto + gammes ('+w.eval('_kotoCatalogue().length')+')');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },1500);
