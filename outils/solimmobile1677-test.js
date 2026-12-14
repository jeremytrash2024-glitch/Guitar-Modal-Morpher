// v1677 — « Le Sol qui ne bouge pas — néo-soul en Do mineur » : la grille de Gemini arrangée en néo-soul (Fusion / Néo-Soul)
// node outils/solimmobile1677-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const ID="fus-sol-immobile-neosoul";
setTimeout(()=>{ const w=dom.window; try{
 if(SAB) w.eval(`STYLE_FAMILIES.find(f=>f.id==="fusion").grids.find(g=>g.id==="${ID}").chords[2].voicing="x-6-5-7-6-x"`);   // l'Ebmaj9 de Gemini : le Sol quitte le haut
 const fam=w.eval('STYLE_FAMILIES.find(f=>f.id==="fusion")');
 const gr=fam && fam.grids.find(g=>g.id===ID);
 ok(!!gr && fam.grids[fam.grids.length-1].id===ID,'grille trouvée, en fin de famille Fusion / Néo-Soul');
 if(!gr) throw new Error('grille absente');
 const C=gr.chords;
 ok(gr.tempo===76 && gr.root==="C" && gr.feel==="laid" && gr.groove==="fusionDroit",'Do mineur, 76, laid-back, Fusion droite');
 ok(C.reduce((a,c)=>a+c.beats,0)===32,'8 mesures');
 ok(C.map(c=>c.name).join(' ')==='Cm11 F9 Ebmaj7 Fm9 Abmaj7 G7b9 Cm11 Bb13sus4 Bb13','les accords (Fa m9 en mesure 4, choisi par Jérémy)');
 // notes réelles des doigtés
 const OPEN=[40,45,50,55,59,64], PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11};
 const midis=v=>v.split('-').map((x,i)=>x==='x'?null:OPEN[i]+(+x)).filter(x=>x!==null);
 const FORM={Cm11:[0,[0,3,7,10,5]],F9:[5,[0,4,10,2]],Ebmaj7:[3,[0,4,7,11]],Fm9:[5,[0,3,10,2]],Abmaj7:[8,[0,4,7,11]],G7b9:[7,[0,4,10,1]],Bb13sus4:[10,[0,10,5,9]],Bb13:[10,[0,4,10,9]]};
 const juste=C.map(c=>{ const [r,f]=FORM[c.name], m=midis(c.voicing), deg=new Set(m.map(x=>((x-r)%12+12)%12));
   return m[0]%12===r && f.every(d=>deg.has(d)) && [...deg].every(d=>f.includes(d)); });
 ok(juste.every(Boolean),'chaque doigté a exactement les notes de son nom, fondamentale en basse ('+juste.map(x=>x?'✓':'✗').join('')+')');
 // le mécanisme : le Sol4 en haut, corde de Si case 8 ; La♭4 (case 9) sur Sol 7♭9 seulement
 const haut=C.map(c=>{ const f=c.voicing.split('-'); return f[5]==='x' && f[4]!=='x' ? +f[4] : null; });
 ok(haut.every((h,i)=>h===(C[i].name==="G7b9"?9:8)),'note du haut corde de Si : case 8 partout, case 9 sur Sol 7♭9 ('+haut.join(' ')+')');
 ok(C.every(c=>Math.max(...midis(c.voicing))===(c.name==="G7b9"?68:67)),'le Sol4 ne bouge pas, il ne monte au La♭4 qu\'une fois');
 // jouable : pas de corde à vide, écart ≤ 3 cases, main entre les cases 6 et 11
 const fr=C.map(c=>c.voicing.split('-').filter(x=>x!=='x').map(Number));
 ok(fr.every(f=>!f.includes(0) && Math.max(...f)-Math.min(...f)<=3),'pas de corde à vide, écart ≤ 3 cases');
 ok(fr.every(f=>Math.min(...f)>=6 && Math.max(...f)<=11),'la main reste entre les cases 6 et 11');
 ok(C[7].voicing==="6-x-6-8-8-x" && C[8].voicing==="6-x-6-7-8-x",'Si♭ 13sus4 → Si♭ 13 : corde de Sol, case 8 → 7 (la quarte descend sur la tierce)');
 // Solo et sax : jamais ensemble, un accord chacun
 const deb=[]; let t=0; C.forEach(c=>{ deb.push(t); t+=c.beats; });
 const fenetres=k=>C.map((c,i)=>[deb[i],deb[i]+c.beats,i]);
 const dans=(t0,t1)=>fenetres().find(([a,b])=>t0>=a-1e-6 && t1<=b+1e-6);
 const saxAcc=p=>p.map(([n,t0,d])=>{ const f=dans(t0,t0+d); return f?f[2]:-1; });
 const s1=saxAcc(gr.phrase), s2=saxAcc(gr.phrase2), SAX=[0,2,4,6], GUIT=[1,3,5,7,8];
 ok(s1.every(i=>SAX.includes(i)) && s2.every(i=>SAX.includes(i)),'le sax reste sur Do m11, Mi♭ maj7, La♭ maj7, Do m11 (les deux tours)');
 ok(C.every((c,i)=>GUIT.includes(i) ? (c.soloEcrit||[]).length && (c.soloEcrit2||[]).length : !(c.soloEcrit||[]).length && !(c.soloEcrit2||[]).length),'la guitare répond sur Fa 9, Fa m9, Sol 7♭9, Si♭ 13 seulement');
 ok(C.every(c=>[...(c.soloEcrit||[]),...(c.soloEcrit2||[])].every(([b,n,d])=>b+d<=c.beats+1e-6)),'le Solo ne déborde pas sur l\'accord suivant');
 // notes justes : chaque note dans la gamme de son accord ; sur les temps, une note de l'accord
 const SC={"C:major:1":[0,2,3,5,7,9,10],"F:major:4":[5,7,9,10,0,2,3],"D#:major:0":[3,5,7,8,10,0,2],"F:major:1":[5,7,8,10,0,2,3],"G#:major:3":[8,10,0,2,3,5,7],"G:harmonicMinor:4":[7,8,11,0,2,3,5],"A#:major:4":[10,0,2,3,5,7,8]};
 const cle=c=>typeof c.scale==="string" ? c.scale.replace(/^([A-G]#?):(\d)$/,"$1:major:$2") : c.scale.root+":"+c.scale.family+":"+c.scale.idx;
 const TONS={Cm11:[0,3,5,7,10],F9:[5,9,0,3,7],Ebmaj7:[3,7,10,2],Fm9:[5,8,0,3,7],Abmaj7:[8,0,3,7],G7b9:[7,11,2,5,8],Bb13sus4:[10,3,5,8,7],Bb13:[10,2,5,8,7]};
 const pc=n=>PC[n.replace(/\d+$/,'')];
 const notes=[];
 const saxN=p=>p.forEach(([n,t0])=>{ const f=dans(t0,t0+0.01); notes.push([n,C[f[2]],Math.abs(t0-Math.round(t0))<1e-6]); });
 saxN(gr.phrase); saxN(gr.phrase2);
 C.forEach(c=>[...(c.soloEcrit||[]),...(c.soloEcrit2||[])].forEach(([b,n])=>notes.push([n,c,Math.abs(b-Math.round(b))<1e-6])));
 const horsGamme=notes.filter(([n,c])=>!(SC[cle(c)]||[]).includes(pc(n)));
 ok(!horsGamme.length,'Solo et sax dans la gamme de chaque accord'+(horsGamme.length?' : '+horsGamme.map(x=>x[0]+'/'+x[1].name).join(' '):''));
 const temps=notes.filter(([n,c,f])=>f && !TONS[c.name].includes(pc(n)));
 ok(!temps.length,'sur les temps, toujours une note de l\'accord'+(temps.length?' : '+temps.map(x=>x[0]+'/'+x[1].name).join(' '):''));
 ok(notes.every(([n])=>{ const m=(+n.slice(-1)+1)*12+pc(n); return m>=55 && m<=82; }),'registre : du Sol3 au Si♭5');   // guitare et sax alto
 // le motif du sax ne revient jamais pareil (rythme + intervalles)
 const grp=p=>{ const g={}; p.forEach(e=>{ const i=dans(e[1],e[1]+0.01)[2]; (g[i]=g[i]||[]).push(e); }); return Object.entries(g).map(([i,x])=>x.map(e=>(e[1]-deb[i])+':'+e[2]).join(',')+'|'+x.map((e,k)=>k?((pc(e[0])-pc(x[k-1][0]))+12)%12:'').join(',')); };
 const motifs=[...grp(gr.phrase),...grp(gr.phrase2)];
 ok(motifs.length===8 && new Set(motifs).size===8,'huit entrées du sax, toutes différentes (rythme, place dans la mesure, intervalles)');
 ok(gr.phrase.filter(e=>e[0]==="G5").length===4,'au 1er tour, chaque entrée du sax arrive sur le Sol');
 // la basse : fondamentale sur le 1, mène à l'accord suivant, remplit l'accord ; s'anime au 2e tour
 const R={Cm11:0,F9:5,Ebmaj7:3,Fm9:5,Abmaj7:8,G7b9:7,Bb13sus4:10,Bb13:10};
 const mene=L=>C.map((c,i)=>{ const nx=C[(i+1)%C.length], l=c[L][c[L].length-1]; const p=((R[c.name]+l[1])%12+12)%12, d=((R[nx.name]-p)%12+12)%12; return [0,1,11].includes(d); });
 ok(mene('basseLigne').every(Boolean) && mene('basseLigne2').every(Boolean),'la basse finit à un demi-ton de l\'accord suivant (ou dessus)');
 ok(C.every(c=>c.basseLigne[0][0]===0 && c.basseLigne[0][1]===0 && c.basseLigne2[0][0]===0 && c.basseLigne2[0][1]===0),'fondamentale sur le 1');
 const plein=L=>C.every(c=>c[L].reduce((s,e)=>Math.max(s,e[0]+(e[2]==="x"?0.5:e[2])),0)===c.beats);
 ok(plein('basseLigne') && plein('basseLigne2'),'la basse remplit chaque accord');
 ok(C.every(c=>c.basseLigne2.length>c.basseLigne.length),'au 2e tour, la basse s\'anime');
 // affichage et Nouveautés
 ok(w.eval('_accFr("Bb13sus4")')==="Si♭ 13sus4" && w.eval('_accFr("G7b9")')==="Sol 7♭9",'noms affichés en français');
 const N=w.eval('NOUVEAUTES'); ok(N[0][0]===ID,'en tête des Nouveautés');
 ok(/v16(7[7-9]|[89]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1677');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
