// v1660 — « Montée jazz » : Solo et Phrase réécrits (rythme décalé, grands intervalles, cellule qui mute, approches chromatiques)
// en gardant la justesse. node outils/montee1660-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
setTimeout(()=>{ const w=dom.window; try{
 const gr=w.eval('STYLE_FAMILIES.flatMap(f=>f.grids||[]).find(g=>g.id==="jz-montee-jazz")'), C=gr.chords;
 if(SAB) gr.phrase=gr.phrase.map(([n,t,d])=>[n,Math.floor(t),d]);   // tout posé sur le temps
 const PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11};
 const mid=n=>{ const m=n.match(/^([A-G]#?)(-?\d)$/); return PC[m[1]]+12*(+m[2]+1); };
 const MM=[0,2,3,5,7,9,11], R={Dm7:2,G7:7,CmMaj7:0,Cm6:0};
 const TONS={Dm7:[2,5,9,0,11],G7:[7,11,2,5,9],CmMaj7:[0,3,7,11,2],Cm6:[0,3,7,9,2]};   // notes de l'accord + couleur (13 sur Ré m7, 9 ailleurs)
 const deb=[]; let a=0; C.forEach(c=>{ deb.push(a); a+=c.beats; });
 const acc=t=>{ let k=C.length-1; while(deb[k]>t+1e-6) k--; return k; };
 const basse=[]; C.forEach((c,k)=>c.basseLigne.forEach(([b,o,d])=>basse.push([deb[k]+b, deb[k]+b+d, ((R[c.name]+o)%12+12)%12])));
 const bAt=t=>(basse.find(([x,y])=>t>=x-1e-6 && t<y-1e-6)||[])[2];
 const parts={'tour 1 sax':gr.phrase.map(([n,t,d])=>[t,n,d]), 'tour 2 sax':gr.phrase2.map(([n,t,d])=>[t,n,d]),
   'tour 1 guitare':C.flatMap((c,k)=>c.soloEcrit.map(([b,n,d])=>[deb[k]+b,n,d])), 'tour 2 guitare':C.flatMap((c,k)=>c.soloEcrit2.map(([b,n,d])=>[deb[k]+b,n,d]))};
 for(const [nom,P] of Object.entries(parts)){
   const p=P.slice().sort((x,y)=>x[0]-y[0]);
   // 1. temps forts (0, 2 de chaque mesure) : une note de l'accord ou sa couleur
   const forts=[]; for(let t=Math.floor(p[0][0]/2)*2; t<p[p.length-1][0]+p[p.length-1][2]; t+=2){ const n=p.find(([s,_,d])=>t>=s-1e-6 && t<s+d-1e-6); if(n){ const k=acc(t); if(!TONS[C[k].name].includes(mid(n[1])%12)) forts.push(t+':'+n[1]); } }
   ok(forts.length===0, nom+' : temps forts sur l\'accord '+forts.join(' '));
   // 2. chromatiques : à contretemps, une croche au plus, résolues d'un demi-ton sur la note suivante
   const chro=p.map((n,i)=>[n,p[i+1]]).filter(([n])=>!MM.includes(mid(n[1])%12));
   ok(chro.every(([n,nx])=>Math.abs(n[0]%1-0.5)<1e-6 && n[2]<=0.5+1e-6 && nx && Math.abs(mid(nx[1])-mid(n[1]))===1), nom+' : '+chro.length+' approches chromatiques, à contretemps et résolues');
   // 3. jamais à un demi-ton de la basse qui sonne
   // (sauf la 7e majeure de l'accord sur sa fondamentale, et une croche à contretemps qui monte d'un demi-ton sur la note suivante)
   const frot=p.map((n,i)=>[n,p[i+1]]).filter(([[t,n,d],nx])=>{ const k=acc(t), pc=mid(n)%12;
     if(Math.abs(t%1-0.5)<1e-6 && d<=0.5+1e-6 && nx && mid(nx[1])-mid(n)===1) return false;
     for(let u=t;u<t+d-1e-6;u+=0.5){ const b=bAt(u); if(b===undefined) continue; const iv=(pc-b+12)%12; if(iv===1 || (iv===11 && !(C[k].name==='CmMaj7' && b===0))) return true; } return false; }).map(x=>x[0]).filter(([t,n])=>MM.includes(mid(n)%12));
   ok(frot.length===0, nom+' : rien à un demi-ton de la basse '+frot.map(x=>x[0]+':'+x[1]).join(' '));
   // 4. originalité : départs à contretemps, grands sauts
   const contre=p.filter(([t])=>Math.abs(t%1-0.5)<1e-6).length/p.length, sauts=p.slice(1).filter((n,i)=>Math.abs(mid(n[1])-mid(p[i][1]))>=8).length;
   ok(contre>=0.35, nom+' : départs à contretemps '+Math.round(contre*100)+' %'); ok(sauts>=2, nom+' : grands sauts (6te ou plus) : '+sauts);
   // 5. la cellule : approche d'un demi-ton → note de l'accord → saut d'au moins une 6te (dans un sens ou l'autre)
   const cell=p.slice(2).filter((n,i)=>Math.abs(mid(p[i+1][1])-mid(p[i][1]))===1 && Math.abs(mid(n[1])-mid(p[i+1][1]))>=8).length;
   ok(cell>=1, nom+' : la cellule revient ('+cell+')');
   if(nom.includes('sax')) ok(p.every(([t,n])=>mid(n)<82), nom+' : sous La#5');
   ok(p.filter(([t,n,d])=>n==='D#5' && acc(t)%4===1 && (t%2<1e-6 || (t%2)+d>2+1e-6)).length===0, nom+' : le Ré# (♭13) de Sol 7 ne tient pas sur le temps');
 }
 const sig=x=>JSON.stringify(x.map(e=>e[1]));
 ok(new Set(Object.values(parts).map(sig)).size===4,'les quatre parties sont différentes');
 ok(gr.phrase2.slice(-1)[0][0]==='C5','le sax finit sur Do');
 ok(/v16(6\d|[7-9]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1660');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4000);
