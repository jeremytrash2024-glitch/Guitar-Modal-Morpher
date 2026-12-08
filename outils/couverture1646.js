// v1646 — quelles banques une grille JOUE sans les avoir demandées au lancement ? (elles sortiraient au synthé
// le temps d'arriver, dans la version GitHub). Sur complet.html : la logique de demande est la même.
// node outils/couverture1646.js complet.html [secondes] [pas] [paralleles]
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const [F,SEC='12',PAS='1',PAR='6']=process.argv.slice(2);
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
  const p0=await b.newPage(); await p0.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000});
  const ids=await p0.evaluate(()=>{ const v=new Set(), o=[]; STYLE_FAMILIES.forEach(f=>{ if(f.nouveautes) return; (f.grids||[]).forEach(g=>{ if(g.id && !v.has(g.id)){ v.add(g.id); o.push(f.id+'|'+g.id); } }); }); return o; });
  await p0.close();
  const liste=ids.filter((x,i)=>i%(+PAS)===0); console.log(liste.length,'grilles sur',ids.length);
  const manques={}; let n=0;
  async function ouvrier(){ const p=await b.newPage(); const err=[]; p.on('pageerror',e=>err.push(String(e)));
    await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(1500);
    await p.evaluate(()=>{ window.__dem=new Set(); window.__jou=new Set(); window.__phase='';
      const gP=_guitEchPrepare, bP=_bassEchPrepare, gJ=_guitEchJouer, bJ=_playBassEch;
      window._guitEchPrepare=function(id){ if(__phase==='lance') __dem.add('g:'+id); return gP.apply(this,arguments); };
      window._bassEchPrepare=function(id){ if(__phase==='lance') __dem.add('b:'+id); return bP.apply(this,arguments); };
      window._guitEchJouer=function(id){ if(__phase==='joue') __jou.add('g:'+id); return gJ.apply(this,arguments); };
      window._playBassEch=function(id){ if(__phase==='joue') __jou.add('b:'+id); return bJ.apply(this,arguments); };
      const tg=toggleGridPlay; window.toggleGridPlay=function(){ __phase='lance'; const r=tg.apply(this,arguments); return r; };
      const sch=_gridScheduler; window._gridScheduler=function(){ __phase='joue'; return sch.apply(this,arguments); }; });
    while(liste.length){ const [fam,id]=liste.shift().split('|');
      const r=await p.evaluate(async([id,sec])=>{ try{ stopGridPlay(); }catch(e){} await new Promise(r=>setTimeout(r,300));
        __dem=new Set(); __jou=new Set(); __phase='lance';
        // la basse demandée par la grille au chargement compte aussi comme « demandée » (elle est attendue au départ)
        try{ _emoJouerGrille(id); }catch(e){ return {err:String(e)}; }
        __dem.add('b:'+_bassTimbre);
        await new Promise(r=>setTimeout(r,sec*1000));
        const existe=x=>x[0]==='g' ? !!GUIT_ECH[x.slice(2)] : !!BASS_ECH[x.slice(2)];   // rhodes, slap, clavecin : plus de banque, le synthé joue toujours
        const m=[...__jou].filter(x=>!__dem.has(x) && existe(x)); return {m, jou:[...__jou]}; },[id,+SEC]);
      n++; if(r.m && r.m.length){ manques[fam+' / '+id]=r.m; console.log('MANQUE',fam,id,r.m.join(',')); }
      else if(r.err) console.log('ERREUR',id,r.err);
    }
    if(err.length) console.log('erreurs JS',err.slice(0,3)); await p.close(); }
  await Promise.all(Array.from({length:+PAR},ouvrier));
  console.log(n,'grilles écoutées ;',Object.keys(manques).length,'avec une banque non demandée au départ');
  await b.close();
})();
