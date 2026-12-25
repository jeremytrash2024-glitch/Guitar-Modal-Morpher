// v1731 — « So What en quartes » : l'arpège ne bouge pas quand l'accord glisse (Do maj7 sous Ré m11 et Mi m11, Fa maj7 sous Sol m11 et La m11).
// node outils/sowhatarp1731-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['{name:"Em11",arpJoue:"Cmaj7"','{name:"Em11",arpJoue:"Em7"'],      // l'arpège suit l'accord au lieu de rester
             sabotage2:['{name:"Gm11",arpJoue:"Fmaj7"','{name:"Gm11",arpJoue:"Cmaj7"'] };  // pas de saut d'une quarte avec la main
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1731.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1731.html'; }
const PC={C:0,D:2,E:4,F:5,G:7,A:9,B:11}; const pc=n=>(PC[n[0]]+(n[1]==='#'?1:n[1]==='b'?-1:0)+12)%12;
const OPEN=[40,45,50,55,59,64];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage(); p.on('pageerror',e=>errs.push(e.message)); await p.goto('http://127.0.0.1:8766/'+F+'?brut',{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const r=await p.evaluate(()=>{ let gr=null; STYLE_FAMILIES.forEach(f=>(f.grids||[]).forEach(x=>{ if(x.id==="fus-quartes-sowhat" && !gr) gr=x; }));
    const arps=gr.chords.map(c=>{ const a=_fbArpDepuisAccord(c); return a&&{nom:a.nom,pcs:[...a.pcs].sort((x,y)=>x-y)}; });
    return {gr:JSON.parse(JSON.stringify(gr)), arps}; });
  const gr=r.gr;
  ok(JSON.stringify(gr.chords.map(c=>c.arpJoue))==='["Cmaj7","Cmaj7","Cmaj7","Cmaj7","Fmaj7","Fmaj7","Fmaj7","Fmaj7"]','arpège choisi : Do maj7 sous Ré m11 et Mi m11, puis Fa maj7 sous Sol m11 et La m11');
  ok(gr.chords.every((c,i)=>i===0 || c.name===gr.chords[i-1].name || c.arpJoue===gr.chords[i-1].arpJoue || i===4),'l\'arpège ne bouge pas quand l\'accord glisse d\'un ton');
  ok((pc(gr.chords[4].arpJoue)-pc(gr.chords[0].arpJoue)+12)%12===5,'l\'arpège saute d\'une quarte avec la main (Do → Fa)');
  const sc={"D:1":[2,4,5,7,9,11,0],"G:1":[7,9,10,0,2,4,5]};
  ok(gr.chords.every((c,i)=>r.arps[i] && r.arps[i].pcs.length===4 && r.arps[i].pcs.every(x=>sc[i<4?"D:1":"G:1"].includes(x))),'4 notes, toutes dans le mode de l\'accord');
  ok(gr.chords.every((c,i)=>{ if(!/^[DG]m11$/.test(c.name)) return true; const R=pc(c.name); const iv=r.arps[i].pcs.map(x=>(x-R+12)%12).sort((a,b)=>a-b).join();
      const vo=c.voicing.split('-').map((f,k)=>f==='x'?null:(OPEN[k]+ +f)%12).filter(x=>x!==null);
      return iv==="2,5,9,10" && r.arps[i].pcs.some(x=>!vo.includes(x)); }),'sur Ré m11 et Sol m11 : b7 · 9 · 11 · 13, avec les couleurs que la forme n\'a pas');
  ok(gr.chords.every((c,i)=>r.arps[i].nom===c.arpJoue+" sur "+c.name),'le manche nomme l\'arpège : '+r.arps[0].nom+' / '+r.arps[1].nom+' / '+r.arps[4].nom);
  ok(/Do maj7/.test(gr.desc) && /Fa maj7/.test(gr.desc),'la description le dit, en court');
  ok(gr.soloDb===1 && gr.phraseDb===-1 && gr.nappe==="sho" && gr.voix==="nylon" && gr.groove==="funkFusion" && gr.soloTour1Muet===true,'le son de la grille ne change pas');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1731.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
