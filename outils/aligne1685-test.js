// v1685 — Note en tête sur « Le mineur à tiroirs », 12 mesures × 2 jeux de cordes : la position affichée contient les 4 cases
// de la forme jouée, et chaque pastille du sax / Solo écrit s'y pose (Playwright).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const path=require('path'); const F='file://'+path.resolve(process.argv[2]); const SAB=process.argv[3]==='sabotage';
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); const p=await b.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;};
 try{ await p.goto(F); await p.waitForTimeout(1200);
 const r=await p.evaluate((SAB)=>{ const gr=STYLE_FAMILIES.flatMap(f=>f.grids).find(g=>g.id==="fus-mineur-tiroirs-la"); let fo4=0, fot=0, nIn=0, nTot=0;
  enterApp(); _loadGridOntoBoard(gr); _rgcCartesAccords(gr); _activeGrid=gr; _npsVue=true; _npsForme=null; _gridPlayOn=true; _gridPhraseOn=true; _gridSoloOn=true; _gridNtOn=true;
  if(SAB) window._npsCibles=()=>null;
  const starts=[0,8,12,16], bc=[0,0,1,2,3,3];
  for(const cordes of ["aigu","milieu"]){ window._nt.etat.cordes=cordes; for(let bi=0;bi<12;bi++){ const i=bc[bi%6], ch=gr.chords[i], tour=Math.floor(bi/6), sc=ch.scale;
    appState.source={family:sc.family, idx:sc.idx, root:sc.root}; appState.target={...appState.source}; appState.root=sc.root; _gridAudibleIdx=i; _gridTourAudible=tour;
    const fo=window._nt.formeAccord(ch,gr,bi); window._nt.montrer(ch,fo);
    const g=_npsVueCases(modeOf(appState.source), INSTRUMENTS[appState.instrument], modeOf(appState.target), 0);
    fot++; if(fo.voicing.filter((v,s)=>v.fret!==null && g.has((5-s)+":"+v.fret)).length===4) fo4++;
    const notes=tour===0 ? gr.phrase.filter(x=>x[1]>=starts[i]&&x[1]<starts[i]+ch.beats).map(x=>x[0]) : (ch.soloEcrit2||[]).map(x=>x[1]);
    notes.forEach(n=>{ nTot++; const sp=_soloPosAffichee(_phraseMidi(n),null); if(sp && g.has(sp.string+":"+sp.fret)) nIn++; }); } }
  _gridPlayOn=false; window._nt.effacer(); return {fo4, fot, nIn, nTot}; }, SAB);
 ok(r.fo4===r.fot,'la position affichée contient les 4 cases de la forme jouée ('+r.fo4+'/'+r.fot+' mesures)');
 ok(r.nIn===r.nTot,'chaque pastille du sax et du Solo se pose dans la position ('+r.nIn+'/'+r.nTot+')');
 const badge=await p.evaluate(()=>+(document.getElementById('versionBadge').textContent.match(/v(\d+)/)||[])[1]); ok(badge>=1685,'badge ≥ v1685');
 ok(!errs.length,'pas d\'erreur JS '+errs.slice(0,1));
 }catch(e){ ok(false,'exception '+e.message); }
 console.log(fail?'ROUGE ('+fail+')':'VERT'); await b.close(); process.exit(fail?1:0); })();
