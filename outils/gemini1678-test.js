// v1678 — « La grille de Gemini — néo-soul en Do mineur » (grille v1677) : retour aux doigtés de Gemini, noms corrigés, Ré m7♭5 en mesure 4 (choix de Jérémy)
// node outils/gemini1678-test.js essai/complet.html [sabotage]
const {JSDOM,VirtualConsole}=require('/tmp/jsd/node_modules/jsdom');
const vc=new VirtualConsole(); vc.on('jsdomError',()=>{});
const SAB=process.argv[3]==='sabotage';
const dom=new JSDOM(require('fs').readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.test/',
 beforeParse(w){ w.HTMLCanvasElement.prototype.getContext=()=>null; w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}}); w.scrollTo=()=>{}; }});
let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
const ID="fus-sol-immobile-neosoul";
setTimeout(()=>{ const w=dom.window; try{
 if(SAB) w.eval(`STYLE_FAMILIES.find(f=>f.id==="fusion").grids.find(g=>g.id==="${ID}").chords[0].voicing="8-8-8-8-8-x"`);   // le barré de v1677 au lieu du Do m9 de Gemini
 const fam=w.eval('STYLE_FAMILIES.find(f=>f.id==="fusion")');
 const gr=fam && fam.grids.find(g=>g.id===ID);
 ok(!!gr && fam.grids.slice(-4).some(g=>g.id===ID),'grille trouvée, en fin de famille Fusion / Néo-Soul');   // v1693 : assoupli (les quartes passent après)
 if(!gr) throw new Error('grille absente');
 const C=gr.chords;
 ok(gr.tempo===76 && gr.root==="C" && gr.feel==="laid" && gr.groove==="fusionDroit",'Do mineur, 76, laid-back, Fusion droite');
 ok(C.length===8 && C.every(c=>c.beats===4),'8 mesures, un accord par mesure');
 ok(C.map(c=>c.voicing).join(' ')==='x-3-1-3-3-3 1-x-1-2-3-3 x-6-5-7-6-x x-5-6-5-6-x 4-x-5-5-3-x 3-x-3-4-4-4 8-x-8-8-6-8 6-x-6-7-8-8','les doigtés de Gemini, tels quels');
 ok(C.map(c=>c.name).join(' ')==='Cm9 F13 Ebmaj9 Dm7b5 Abmaj7#11 G7(b9,b13) Cm11 Bb13','noms corrigés : Sol 7(♭9,♭13) et Si♭ 13 (pas de #9, pas de sus4)');
 const OPEN=[40,45,50,55,59,64], PC={C:0,"C#":1,D:2,"D#":3,E:4,F:5,"F#":6,G:7,"G#":8,A:9,"A#":10,B:11};
 const midis=v=>v.split('-').map((x,i)=>x==='x'?null:OPEN[i]+(+x)).filter(x=>x!==null);
 const FORM={Cm9:[0,[0,3,10,2,7]],F13:[5,[0,10,4,9,2]],Ebmaj9:[3,[0,4,11,2]],Dm7b5:[2,[0,6,10,3]],"Abmaj7#11":[8,[0,11,4,6]],"G7(b9,b13)":[7,[0,10,4,8,1]],Cm11:[0,[0,10,3,5]],Bb13:[10,[0,10,4,9,2]]};
 const juste=C.map(c=>{ const [r,f]=FORM[c.name], m=midis(c.voicing), deg=new Set(m.map(x=>((x-r)%12+12)%12));
   return m[0]%12===r && f.every(d=>deg.has(d)) && [...deg].every(d=>f.includes(d)); });
 ok(juste.every(Boolean),'chaque doigté a exactement les notes de son nom, fondamentale en basse ('+juste.map(x=>x?'✓':'✗').join('')+')');
 ok(C.map(c=>w.eval('_bassDepuisNom')({name:c.name},null)).every(x=>x!==null),'l\'app lit la fondamentale de chaque nom');
 ok(C.every(c=>!c.voicing.split('-').includes('0')),'pas de corde à vide');
 // Solo et sax : jamais ensemble, un accord chacun
 const deb=[]; let t=0; C.forEach(c=>{ deb.push(t); t+=c.beats; });
 const fenetres=k=>C.map((c,i)=>[deb[i],deb[i]+c.beats,i]);
 const dans=(t0,t1)=>fenetres().find(([a,b])=>t0>=a-1e-6 && t1<=b+1e-6);
 const saxAcc=p=>p.map(([n,t0,d])=>{ const f=dans(t0,t0+d); return f?f[2]:-1; });
 const s1=saxAcc(gr.phrase), s2=saxAcc(gr.phrase2), SAX=[0,2,4,6], GUIT=[1,3,5,7];
 ok(s1.every(i=>SAX.includes(i)) && s2.every(i=>SAX.includes(i)),'le sax reste sur Do m9, Mi♭ maj9, La♭ maj7#11, Do m11 (les deux tours)');
 ok(C.every((c,i)=>GUIT.includes(i) ? (c.soloEcrit||[]).length && (c.soloEcrit2||[]).length : !(c.soloEcrit||[]).length && !(c.soloEcrit2||[]).length),'la guitare répond sur Fa 13, Ré m7♭5, Sol 7(♭9,♭13), Si♭ 13 seulement');
 ok(C.every(c=>[...(c.soloEcrit||[]),...(c.soloEcrit2||[])].every(([b,n,d])=>b+d<=c.beats+1e-6)),'le Solo ne déborde pas sur l\'accord suivant');
 // notes justes : chaque note dans la gamme de son accord ; sur les temps, une note de l'accord
 const SC={"D:major:6":[2,3,5,7,8,10,0],"C:major:1":[0,2,3,5,7,9,10],"F:major:4":[5,7,9,10,0,2,3],"D#:major:0":[3,5,7,8,10,0,2],"F:major:1":[5,7,8,10,0,2,3],"G#:major:3":[8,10,0,2,3,5,7],"G:harmonicMinor:4":[7,8,11,0,2,3,5],"A#:major:4":[10,0,2,3,5,7,8]};
 const cle=c=>typeof c.scale==="string" ? c.scale.replace(/^([A-G]#?):(\d)$/,"$1:major:$2") : c.scale.root+":"+c.scale.family+":"+c.scale.idx;
 const TONS={Cm9:[0,3,7,10,2],F13:[5,9,0,3,7,2],Ebmaj9:[3,7,10,2,5],Dm7b5:[2,5,8,0],"Abmaj7#11":[8,0,3,7,2],"G7(b9,b13)":[7,11,5,8,3],Cm11:[0,3,5,7,10],Bb13:[10,2,5,8,7,0]};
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
 // la basse : fondamentale sur le 1, mène à l'accord suivant, remplit l'accord ; s'anime au 2e tour
 const R={Cm9:0,F13:5,Ebmaj9:3,Dm7b5:2,"Abmaj7#11":8,"G7(b9,b13)":7,Cm11:0,Bb13:10};
 const mene=L=>C.map((c,i)=>{ const nx=C[(i+1)%C.length], l=c[L][c[L].length-1]; const p=((R[c.name]+l[1])%12+12)%12, d=((R[nx.name]-p)%12+12)%12; return [0,1,11].includes(d); });
 ok(mene('basseLigne').every(Boolean) && mene('basseLigne2').every(Boolean),'la basse finit à un demi-ton de l\'accord suivant (ou dessus)');
 ok(C.every(c=>c.basseLigne[0][0]===0 && c.basseLigne[0][1]===0 && c.basseLigne2[0][0]===0 && c.basseLigne2[0][1]===0),'fondamentale sur le 1');
 const plein=L=>C.every(c=>c[L].reduce((s,e)=>Math.max(s,e[0]+(e[2]==="x"?0.5:e[2])),0)===c.beats);
 ok(plein('basseLigne') && plein('basseLigne2'),'la basse remplit chaque accord');
 ok(C.every(c=>c.basseLigne2.length>c.basseLigne.length),'au 2e tour, la basse s\'anime');
 // affichage et Nouveautés
 ok(w.eval('_accFr("G7(b9,b13)")')==="Sol 7(♭9,♭13)" && w.eval('_accFr("Abmaj7#11")')==="La♭ maj7#11",'noms affichés en français');
 const N=w.eval('NOUVEAUTES'); ok(N.slice(0,60).some(e=>e[0]===ID),'dans les 3 premières Nouveautés');   // v1686 : assoupli (le mineur à tiroirs passe devant)
 ok(/v16(7[8-9]|[89]\d) · /.test(w.document.body.innerHTML),'badge ≥ v1678');
}catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?`${fail} ÉCHEC(S)`:'TOUT VERT'); process.exit(fail?1:0); },4500);
