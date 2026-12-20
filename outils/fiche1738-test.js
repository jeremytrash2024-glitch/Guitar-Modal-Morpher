// v1738 — fiche 📋 sur toutes les grilles : sans arpège fixé, l'arpège suit « Arpège depuis » (R/3/5/6/7) — 4 notes en tierces dans la
// gamme de l'accord depuis ce degré (gamme de 5, 6 ou 8 notes : l'arpège de l'accord) ; un accord déjà montré n'a qu'une rangée.
// node outils/fiche1738-test.js essai/complet.html [sabotage1|sabotage2]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['const d0=[0,2,4,5,6].includes(typeof _fbArpDepuis==="number"?_fbArpDepuis:0) ? _fbArpDepuis : 0;\nconst Q=','const d0=0;\nconst Q='],   // le réglage n'est plus suivi
             sabotage2:['if(deja.has(kd)) return; deja.add(kd);',''] };                                                                               // les accords repassés reviennent
if(SAB){ const [a,b]=SABS[SAB]; const src=fs.readFileSync(F,'utf8'); if(!src.includes(a)){ console.log('FAIL sabotage introuvable'); process.exit(1); } fs.writeFileSync('essai/_sab1738.html', src.split(a).join(b)); F='essai/_sab1738.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]), out={n:G.length, propose:G.filter(_sfPropose).length, parD:{}, plantes:[]};
   for(const d of [0,2,4,5,6]){ _fbArpDepuis=d; let ok7=0, hors=0, faux=[], doublons=0, penta=0, faux5=[];
    for(const gr of G){ if(_sfArpFixe(gr)) continue; let GG; try{ GG=_sfGroupes(gr); if(d===0||d===2) _sfPages(gr); }catch(e){ out.plantes.push(gr.id+' '+e.message); continue; }
     const vus=new Set(); GG.forEach(g=>g.accords.forEach(a=>{ const k=a.name+'|'+a.voicing+'|'+g.arp; if(vus.has(k)) doublons++; vus.add(k); }));
     GG.forEach(g=>g.accords.forEach(a=>{ const q=_sfAcc(a); if(!q) return; const rc=q.root, L=[...new Set(_soloScalePcs(a, gr))].map(x=>((x-rc)%12+12)%12).sort((x,y)=>x-y);
      const P=kvParseChord(g.arp)||_sfAcc({name:g.arp, voicing:a.voicing}), pcs=new Set(P.iv.map(x=>(P.root+x)%12));
      if(L.length===7 && L[0]===0){ const att=new Set([0,1,2,3].map(j=>(rc+L[(d+2*j)%7])%12));
        const own=new Set(q.iv.map(x=>(rc+x)%12));
        if(att.size===pcs.size && [...att].every(x=>pcs.has(x))) ok7++;
        else if([...pcs].every(x=>own.has(x))) hors++;   // empilement hors des qualités connues (gamme exotique) : l'arpège de l'accord
        else if(faux.length<5) faux.push(gr.id+' '+a.name+' → '+g.arp); }
      else { penta++; const own=new Set(q.iv.map(x=>(rc+x)%12)); if(![...pcs].every(x=>own.has(x)) && faux5.length<5) faux5.push(gr.id+' '+a.name+' → '+g.arp); } })); }
    out.parD[d]={ok7, hors, faux, doublons, penta, faux5}; }
   // l'en-tête dit le réglage, et la fiche suit le réglage du moment
   const gr=G.find(g=>g.id==="bossa-domineur"); _loadGridOntoBoard(gr); renderGridChords(gr);
   const lire=async d=>{ _fbArpDepuis=d; document.getElementById("gridFicheArpBtn").click(); await new Promise(r=>setTimeout(r,120));
     return {dep:[...document.querySelectorAll("#grilleFiche .sf-depuis")].map(t=>t.textContent).join(" "), arp:[...document.querySelectorAll("#grilleFiche .sf-arp .sf-titre-cel")].map(t=>t.textContent)[0]}; };
   out.ecranR=await lire(0); out.ecran3=await lire(2); _fbArpDepuis=0;
   return out; });
  ok(R.propose===R.n, 'bouton 📋 Fiche sur toutes les grilles ('+R.propose+'/'+R.n+')');
  ok(R.plantes.length===0, 'aucune fiche ne plante '+R.plantes.slice(0,3).join(' | '));
  for(const d of [0,2,4,5,6]){ const x=R.parD[d], nom={0:'R',2:'3',4:'5',5:'6',6:'7'}[d];
   ok(x.ok7>1500 && x.hors<x.ok7*0.03 && x.faux.length===0, 'depuis la '+nom+' : '+x.ok7+' arpèges de 4 notes en tierces depuis ce degré de la gamme ('+x.hors+' empilements inconnus → l\'arpège de l\'accord) '+x.faux.join(' | '));
   ok(x.faux5.length===0, 'depuis la '+nom+' : gamme de 5, 6 ou 8 notes ('+x.penta+' accords) → l\'arpège de l\'accord '+x.faux5.join(' | '));
   ok(x.doublons===0, 'depuis la '+nom+' : un accord déjà montré n\'a qu\'une rangée ('+x.doublons+' doublons)'); }
  ok(/fondamentale/.test(R.ecranR.dep) && /depuis la 3 /.test(R.ecran3.dep) && R.ecranR.arp!==R.ecran3.arp, 'la fiche suit le réglage du moment et le dit : « '+R.ecranR.arp+' » puis « '+R.ecran3.arp+' »');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1738.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
