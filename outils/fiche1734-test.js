// v1734 — fiche « accord · arpège · gamme » sur toutes les grilles dont chaque accord fixe son arpège (14 grilles) ;
// cordes à vide à gauche du sillet en bas du manche ; gamme et arpège épelés par degré (Si♭ lydien, pas La# lydien).
// node outils/fiche1734-test.js essai/complet.html [sabotage1|sabotage2|sabotage3]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['(Array.isArray(gr.chords) && gr.chords.length && gr.chords.every(c=>c.arpJoue))','false'],   // bouton sur So What seulement
             sabotage2:['if(vide && f1<=5) return {f0:1, n:5, vide:true};',''],                                                      // plus de cordes à vide
             sabotage3:['return {m, noms:best.L, ton:best.L[0]','return {m, noms:m.formula.map(x=>_paireFr(NOTES[(pc+x)%12])), ton:best.L[0]'] };   // gamme épelée en dièses
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1734.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1734.html'; }
const ATT=["jz-arpege-tierce","jz-tierce-trois-positions","jz-saut-quarte","jz-couleur-mineure","jz-arpege-immobile","jz-sol-change-de-role","jz-mineur-devient-dominante",
 "jz-majeur-devient-mineur","jz-dominante-trompeuse","jz-trois-paliers-role","jz-triton-change-de-nom","jz-tierce-dessous","fus-quartes-sowhat","fus-sixte-doigt"];
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{ const p=await b.newPage({viewport:{width:393,height:850}}); p.on('pageerror',e=>errs.push(e.message));
  await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
  const R=await p.evaluate(async(ATT)=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]), tun=[...INSTRUMENTS[appState.instrument].tunings].reverse(), out={};
   const sans=G.find(g=>!g.chords.every(c=>c.arpJoue)); _loadGridOntoBoard(sans); renderGridChords(sans); out.sans=!!document.getElementById("gridFicheArpBtn");
   out.avec=G.filter(g=>{ _loadGridOntoBoard(g); renderGridChords(g); return !!document.getElementById("gridFicheArpBtn"); }).map(g=>g.id);
   out.grilles={};
   for(const id of ATT){ const gr=G.find(g=>g.id===id); _loadGridOntoBoard(gr); renderGridChords(gr); const btn=document.getElementById("gridFicheArpBtn"); if(!btn){ out.grilles[id]=null; continue; }
    btn.click(); await new Promise(r=>setTimeout(r,80));
    const ov=document.getElementById("grilleFiche"), G2=_sfGroupes(gr);
    const rg=[...ov.querySelectorAll(".sf-bloc")].map((bl,i)=>{ const g=G2[i], ar=kvParseChord(g.arp), m=SCALES[g.sc.family].modes[g.sc.idx], ton=NOTES.indexOf(g.sc.root);
     const lire=sel=>[...bl.querySelectorAll(sel+" .sf-note")].map(c=>tun[+c.dataset.s]+(+c.dataset.f)).sort((x,y)=>x-y).join(','), u=A=>[...new Set(A)].sort((x,y)=>x-y).join(',');   // v1743 : chaque hauteur une fois
     const cases=[...bl.querySelectorAll(".sf-arp .sf-case")].map(t=>+t.textContent), f0=cases[0], f1=cases[cases.length-1];
     const fr=g.accords.flatMap(a=>a.voicing.split('-').filter(x=>x!=='x').map(Number)), vide=fr.includes(0) && Math.max(...fr)<=5;
     const attA=[], attG=[]; for(let s=0;s<6;s++) for(let f=(vide?0:f0); f<=f1; f++){ const pc=(tun[s]+f)%12;
      if(ar.iv.map(x=>((x%12)+12)%12).includes((pc-ar.root+12)%12)) attA.push(tun[s]+f); if(m.formula.includes((pc-ton+12)%12)) attG.push(tun[s]+f); }
     return {titre:bl.querySelector(".sf-titre-bloc").textContent, lignes:[...bl.querySelectorAll(".sf-ligne")].map(t=>t.textContent), vide,
       dedans:fr.filter(f=>f>0).every(f=>f>=f0&&f<=f1), arpOk:lire(".sf-arp")===u(attA), gamOk:lire(".sf-gamme")===u(attG), nA:attA.length};
    });
    out.grilles[id]={rg, pdf:_sfPages(gr).length}; }
   return out; }, ATT);
  ok(R.sans, 'v1738 : bouton aussi sur une grille sans arpège fixé');
  ok(ATT.every(id=>R.avec.includes(id)), 'bouton 📋 Fiche sur les 14 grilles à arpège fixé (et sur toutes : '+R.avec.length+')');
  for(const id of ATT){ const L0=R.grilles[id]; if(!L0){ ok(false, id+' : pas de fiche'); continue; } const L=L0.rg;
   ok(L.length>0 && L.every(x=>x.dedans), id+' : '+L.length+' rangée(s), chaque cadre contient ses doigtés');
   ok(L.every(x=>x.arpOk && x.gamOk), id+' : arpège et gamme montrent toutes leurs cases du cadre'+(L.some(x=>x.vide)?' (cordes à vide comprises)':''));
   ok(L0.pdf>=1 && L0.pdf<=Math.ceil(L.length/3)+1, id+' : PDF de '+L0.pdf+' page(s)'); }
  const T=(R.grilles["jz-tierce-trois-positions"]||{rg:[]}).rg; ok(T[0] && T[0].vide && T[0].arpOk && T[0].gamOk, 'La m7 x-0-2-2-1-3 : cordes à vide montrées à gauche du sillet');
  const MM=(R.grilles["jz-majeur-devient-mineur"]||{rg:[]}).rg, bb=MM.find(x=>/^Si♭ maj7  →/.test(x.titre));
  ok(bb && /Si♭ lydien/.test(bb.titre) && bb.lignes.includes('Si♭ · Do · Ré · Mi · Fa · Sol · La') && bb.lignes.includes('La · Do · Mi · Sol'), 'Si♭ maj7 : « Si♭ lydien », Si♭ · Do · Ré · Mi · Fa · Sol · La ('+(bb?bb.titre+' / '+bb.lignes.join(' / '):'absent')+')');
  const TR=(R.grilles["jz-triton-change-de-nom"]||{rg:[]}).rg.find(x=>/Sol♭ maj7/.test(x.titre));
  ok(TR && /Sol♭ lydien/.test(TR.titre) && TR.lignes.includes('Sol♭ · La♭ · Si♭ · Do · Ré♭ · Mi♭ · Fa'), 'Sol♭ maj7 : Sol♭ lydien en bémols');
  const DT=(R.grilles["jz-dominante-trompeuse"]||{rg:[]}).rg[0];
  ok(DT && DT.lignes.includes('bâti sur la b7 → b7 · b9 · 11 · b13'), 'La m7 sur Si m7♭5 : b7 · b9 · 11 · b13 ('+(DT?DT.lignes[1]:'')+')');
  const AL=(R.grilles["jz-sol-change-de-role"]||{rg:[]}).rg.find(x=>/7alt/.test(x.titre));
  ok(AL && AL.lignes.includes('Fa · La♭ · Do♭ · Mi♭') && AL.lignes.includes('bâti sur la b7 → b7 · b9 · 3 · b13'), 'Fa m7♭5 sur Sol 7alt : Fa · La♭ · Do♭ · Mi♭ = b7 · b9 · 3 · b13');
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1734.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
