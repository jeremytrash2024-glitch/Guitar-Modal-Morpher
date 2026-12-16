// v1682 — « Le mineur à tiroirs » : nappe, basse, Solo et sax écrits, qui laissent chanter le haut (Playwright + Chrome).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-mineur-tiroirs-la"), o={};
  if(SAB && gr.phrase) gr.phrase[0][0]="G4";
  o.phrase=(gr.phrase||[]).map(x=>x[0]).join(" "); o.solo=gr.chords.map(c=>(c.soloEcrit2||[]).map(x=>x[1]).join(" ")).join(" | ");
  o.nappe=gr.chords.map(c=>c.nappeNotes);
  o.basseTierce=gr.chords.some(c=>!(c.basseLigne||[]).length || c.basseLigne.some(x=>[3,4].includes(((x[1]%12)+12)%12)));
  // la nappe joue les notes écrites
  const jou=[]; const vf=window.voiceFn; window.voiceFn=()=>(m)=>jou.push(m); try{ initAudio(); _gridNappeOn=true; _scheduleNappeBar(audioCtx.currentTime+0.1, gr.chords[0], [45,52,55,60,64], 4, 0.6, "fusion", gr); }catch(e){ o.err=e.message; } window.voiceFn=vf;
  o.nappeJouee=jou.join(" ");
  // pas de demi-ton (ni ♭9, ni 7M) entre une note tenue du sax / Solo et la note du haut de la rythmique, avec et sans Note en tête
  const starts=[0,8,12,16], bc=[0,0,1,2,3,3], notes=[]; (gr.phrase||[]).forEach(([n,t,d])=>notes.push({tour:0,n,t,d})); gr.chords.forEach((c,i)=>(c.soloEcrit2||[]).forEach(([t,n,d])=>notes.push({tour:1,n,t:starts[i]+t,d})));
  const fr=[]; for(const cordes of ["aigu","milieu","off"]){ window._nt.etat.cordes=cordes==="off"?"milieu":cordes;
   notes.forEach(x=>{ const bar=Math.floor(x.t/4), bi=x.tour*6+bar, ch=gr.chords[bc[bar]]; const top=cordes==="off"?64:window._nt.formeAccord(ch,gr,bi).midis[3];
     const iv=Math.abs(top-_phraseMidi(x.n))%12; if(x.d>=1 && (iv===1||iv===11)) fr.push(cordes+" "+x.n); }); }
  o.frottements=fr; o.auto=!!(gr.phraseAuto && gr.soloAuto); o.desc=/Fa# → Mi, Fa → Mi, Sib → La/.test(gr.desc);
  return o; }, SAB);
 ok(/F#4.*F4.*A#4.*B4/.test(r.phrase),'sax (1er tour) : Fa#, Fa, Sib, Si — la note de chaque tiroir ('+r.phrase+')');
 ok(/F#5/.test(r.solo) && /F5/.test(r.solo) && /A#4/.test(r.solo) && /B4/.test(r.solo),'guitare Solo (2e tour) : les mêmes notes, ailleurs');
 ok(r.nappe.every(n=>Array.isArray(n) && n.length===2) && r.nappeJouee==="45 52",'nappe : 1 et 5 tenus (La2 Mi3 joués : '+r.nappeJouee+')');
 ok(!r.basseTierce,'basse écrite sur les 4 accords, jamais la tierce');
 ok(!r.frottements.length,'aucune note tenue à un demi-ton de la note du haut (cordes aiguës, du milieu, sans Note en tête) '+r.frottements.join(", "));
 ok(r.auto && r.desc,'Phrase et Solo allumés d\'office, description à jour');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1682,'badge ≥ v1682');
 ok(!errs.length,'pas d\'erreur JS');
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
