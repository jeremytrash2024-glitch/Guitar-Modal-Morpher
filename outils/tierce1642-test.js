// OBSOLÈTE depuis v1643 (la guitare ne joue plus qu'un accord sur deux par tour) : voir tierce1643-test.js
// v1642 — « La tierce en dessous » : à la 2e moitié, plus deux accords avec le même dessin d'arpège (Jérémy : « les derniers accords ont le même schéma d'arpège »)
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const load=f=>new JSDOM(require('fs').readFileSync(f,'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:new VirtualConsole(),url:'https://x.test/',beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.scrollTo=()=>{};}});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const dom=load(process.argv[2]), ref=process.argv[3]?load(process.argv[3]):null;
setTimeout(()=>{ const w=dom.window;
 const get=W=>{let g=null; W.eval('STYLE_FAMILIES').forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="jz-tierce-dessous") g=x; })); return g;};
 const gr=get(w); ok(!!gr,'grille trouvée'); const C=gr.chords;
 ok(C.length===12,'12 accords');
 const PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,Bb:10,B:11}, pc=n=>PC[n.replace(/\d+$/,'')], midi=n=>pc(n)+12*(1+parseInt(n.match(/\d+$/)[0]));
 const Q={maj7:[0,4,7,11],m7:[0,3,7,10],m7b5:[0,3,6,10]}, arp=c=>{const m=c.arpJoue.match(/^([A-G][#b]?)(.*)$/); return Q[m[2]].map(i=>(PC[m[1]]+i)%12);};
 if(ref){ const g0=get(ref.window);
   ok(JSON.stringify(C.slice(0,6).map(c=>c.soloEcrit))===JSON.stringify(g0.chords.slice(0,6).map(c=>c.soloEcrit)),'1re moitié (tierce dessous) inchangée');
   ok(JSON.stringify(C.map(c=>[c.name,c.arpJoue,c.voicing,c.basseLigne,c.scale]))===JSON.stringify(g0.chords.map(c=>[c.name,c.arpJoue,c.voicing,c.basseLigne,c.scale])),'accords, arpèges affichés, doigtés et basse inchangés');
   ok(JSON.stringify([gr.phrase,gr.phrase2])===JSON.stringify([g0.phrase,g0.phrase2]),'le sax ne change pas'); }
 const H=C.slice(6);
 ok(H.every(c=>c.soloEcrit.every(e=>e[0]+e[2]<=c.beats+1e-6)),'2e moitié : chaque phrase tient dans son accord');
 ok(H.every(c=>c.soloEcrit.every(e=>e[0]%1!==0 ? true : arp(c).includes(pc(e[1])))),'2e moitié : sur chaque temps, une note de l\'arpège joué');
 ok(H.every(c=>c.soloEcrit.every(e=>arp(c).includes(pc(e[1])) || (e[0]%1===0.5 && e[2]===0.5))),'notes hors arpège = croches à contretemps seulement (approches)');
 const appr=H.flatMap(c=>c.soloEcrit.map((e,k)=>[e,c.soloEcrit[k+1]]).filter(([e,n])=>n && !arp(c).includes(pc(e[1])))).every(([e,n])=>Math.abs(midi(e[1])-midi(n[1]))===1);
 ok(appr,'chaque approche dans l\'accord se résout d\'un demi-ton');
 const fin=H.map(c=>c.soloEcrit[c.soloEcrit.length-1]).map((e,k,a)=>[e,H[k],C[(6+k+1)%12]]).filter(([e,c])=>!arp(c).includes(pc(e[1])));
 ok(fin.every(([e,c,n])=>{const p=n.soloEcrit[0]; return p && p[0]===0 && Math.abs(midi(p[1])-midi(e[1]))===1;}),'une approche en fin d\'accord tombe un demi-ton à côté de la 1re note du suivant');
 const sig=c=>c.soloEcrit.map(e=>e[0]+':'+e[2]).join(' '), dir=c=>{const m=c.soloEcrit.map(e=>midi(e[1])); return m.slice(1).map((x,i)=>x>m[i]?'u':x<m[i]?'d':'=').join('');};
 ok(new Set(H.map(sig)).size===6,'2e moitié : six rythmes différents');
 ok(new Set(H.map(dir)).size===6,'2e moitié : six contours différents');
 const moule=c=>{const s=c.soloEcrit; return s.some(e=>e[0]===2&&e[2]>=1.5) && s.some(e=>e[0]===6&&e[2]===2) && dir(c).startsWith('uuu');};
 ok(H.filter(moule).length===0,'plus d\'accord dans l\'ancien moule (montée de 4 croches, longue au temps 3, longue au temps 7) : '+H.filter(moule).map(c=>c.name).join(', '));
 ok(H.filter(c=>dir(c).startsWith('d')).length>=1,'au moins un arpège qui commence en descendant');
 const silence=c=>{const s=c.soloEcrit; let t=0,max=0; s.forEach(e=>{max=Math.max(max,e[0]-t); t=e[0]+e[2];}); return Math.max(max,c.beats-t);};
 ok(H.filter(c=>silence(c)>=2).length>=2,'au moins deux accords laissent deux temps de silence');
 ok(H.every(c=>c.soloEcrit.every(e=>midi(e[1])<=72)),'rien au-dessus de Do5 (case 8)');
 ok(/le dessin change à chaque accord/.test(gr.desc),'description à jour');
 ok(/v1642 · /.test(w.document.getElementById('versionBadge').textContent),'badge v1642');
 console.log(fail?'ÉCHECS : '+fail:'TOUT OK'); process.exit(fail?1:0);
},1800);
