// v1733 — fiche « accord · arpège · gamme » côte à côte sur So What en quartes (bouton 📋 Fiche, écran + PDF).
// node outils/fiche1733-test.js essai/complet.html [sabotage1|sabotage2|sabotage3]   (racine servie sur http://127.0.0.1:8766/)
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs'); const SAB=process.argv[3]||''; let F=process.argv[2];
const SABS={ sabotage1:['10:"b7",11:"7"}[((semi','10:"7",11:"7"}[((semi'],          // la b7 lue comme une 7 sur l'accord
             sabotage2:['return {f0, n:Math.max(5, f1-f0+1)};','return {f0:1, n:5};'],     // le cadre ne suit plus l'accord
             sabotage3:['if(!g || g.cle!==cle){','if(true){'] };                          // plus de regroupement
if(SAB){ const [a,b]=SABS[SAB]; fs.writeFileSync('essai/_sab1733.html', fs.readFileSync(F,'utf8').split(a).join(b)); F='essai/_sab1733.html'; }
(async()=>{ const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'}); let fail=0; const ok=(c,m)=>{console.log((c?'OK  ':'FAIL')+' '+m); if(!c) fail++;}; const errs=[];
 try{
  for(const [w,h,vue] of [[393,850,'portrait'],[850,393,'paysage']]){
   const p=await b.newPage({viewport:{width:w,height:h}}); p.on('pageerror',e=>errs.push(e.message));
   await p.goto('http://127.0.0.1:8766/'+F,{waitUntil:'load',timeout:120000}); await p.waitForTimeout(2500);
   const r=await p.evaluate(async()=>{ enterApp(); const G=STYLE_FAMILIES.flatMap(f=>f.grids||[]);
    const ouvre=id=>{ const gr=G.find(g=>g.id===id); _loadGridOntoBoard(gr); renderGridChords(gr); _activeGrid=gr; return gr; };
    ouvre("fus-quartes-glissent"); const autre=!!document.getElementById("gridFicheArpBtn");
    const gr=ouvre("fus-quartes-sowhat"), btn=document.getElementById("gridFicheArpBtn"); if(!btn) return {absent:true, autre};
    btn.click(); await new Promise(r=>setTimeout(r,300));
    const ov=document.getElementById("grilleFiche"), tun=[...INSTRUMENTS[appState.instrument].tunings].reverse();
    const blocs=[...ov.querySelectorAll(".sf-bloc")].map(bl=>{
     const lire=sel=>[...bl.querySelectorAll(sel+" .sf-note")].map(c=>({s:+c.dataset.s, f:+c.dataset.f, pc:+c.dataset.pc, lab:c.dataset.lab, fill:c.getAttribute("fill")}));
     const cases=[...bl.querySelectorAll(".sf-arp .sf-case")].map(t=>+t.textContent);
     const tops=[...bl.querySelectorAll(".sf-cel")].map(c=>Math.round(c.getBoundingClientRect().top));
     const lefts=[...bl.querySelectorAll(".sf-cel")].map(c=>Math.round(c.getBoundingClientRect().left));
     return {titre:bl.querySelector(".sf-titre-bloc").textContent, arp:lire(".sf-arp"), gam:lire(".sf-gamme"), cases,
       lignes:[...bl.querySelectorAll(".sf-ligne")].map(t=>t.textContent), accords:[...bl.querySelectorAll(".sf-accord")].map(a=>a.dataset.voicing), tops, lefts}; });
    // le PDF : une page, deux rangées, et la page se dessine en image
    const pages=_sfPages(gr); let png=0; try{ const im=await _ficheVersPng(pages[0], 2); png=im.png.length; }catch(e){ png=-1; }
    return {autre, blocs, nPages:pages.length, nRangees:pages.reduce((n,pg)=>n+pg.querySelectorAll(".sf-bloc-pdf").length,0), nCelsPdf:pages.reduce((n,pg)=>n+pg.querySelectorAll(".sf-bloc-pdf > svg").length,0), png, tun};
   });
   if(r.absent){ ok(false,vue+' : pas de bouton 📋 Fiche sur So What'); continue; }
   ok(r.autre, vue+' : v1738, bouton aussi sur Le Mi ne bouge pas (sans arpège fixé)');
   ok(r.blocs.length===4, vue+' : quatre rangées, un accord chacune (v1742) : '+r.blocs.map(x=>x.titre).join(' | '));
   const att=[{arp:[0,4,7,11], ton:2, f0:5, t:/^Ré m11  →  Do maj7.*Ré dorien/, l:['bâti sur la b7 → b7 · 9 · 11 · 13'], car:11},   // v1742 : un accord par rangée
              {arp:[0,4,7,11], ton:2, f0:7, t:/^Mi m11  →  Do maj7.*Ré dorien/, l:['bâti sur la b6 (b13) → b13 · R · b3 · 5'], car:11},
              {arp:[5,9,0,4], ton:7, f0:10, t:/^Sol m11  →  Fa maj7.*Sol dorien/, l:['bâti sur la b7 → b7 · 9 · 11 · 13'], car:4},
              {arp:[5,9,0,4], ton:7, f0:12, t:/^La m11  →  Fa maj7.*Sol dorien/, l:['bâti sur la b6 (b13) → b13 · R · b3 · 5'], car:4}];
   att.forEach((a,i)=>{ const bl=r.blocs[i]; if(!bl) return;
    ok(a.t.test(bl.titre), vue+' rangée '+(i+1)+' : titre « '+bl.titre+' »');
    const fr=bl.accords.flatMap(v=>v.split('-').filter(x=>x!=='x').map(Number));
    ok(bl.cases.join(',')===[0,1,2,3,4].map(k=>a.f0+k).join(',') && Math.min(...fr)>=a.f0 && Math.max(...fr)<=a.f0+4, vue+' rangée '+(i+1)+' : le cadre (cases '+bl.cases.join(' ')+') contient les doigtés '+bl.accords.join(' / '));
    // toutes les notes de l'arpège dans le cadre, et seulement elles
    const attA=[], attG=[]; const DOR=[0,2,3,5,7,9,10];
    for(let s=0;s<6;s++) for(let f=a.f0;f<a.f0+5;f++){ const pc=(r.tun[s]+f)%12; if(a.arp.includes(pc)) attA.push(r.tun[s]+f); if(DOR.includes((pc-a.ton+12)%12)) attG.push(r.tun[s]+f); }   // v1743 : chaque hauteur une seule fois
    const k=L=>L.map(n=>r.tun[n.s]+n.f).sort((x,y)=>x-y).join(','), u=A=>[...new Set(A)].sort((x,y)=>x-y).join(',');
    ok(k(bl.arp)===u(attA), vue+' rangée '+(i+1)+' : l\'arpège montre chacune de ses notes du cadre, une fois ('+bl.arp.length+')');
    ok(k(bl.gam)===u(attG), vue+' rangée '+(i+1)+' : la gamme montre chacune de ses notes du cadre, une fois ('+bl.gam.length+')');
    ok(bl.gam.filter(n=>n.fill==='#7a3fd9').every(n=>n.pc===a.car) && bl.gam.some(n=>n.fill==='#7a3fd9'), vue+' rangée '+(i+1)+' : la note du mode (la 6) en violet');
    ok(bl.arp.every(n=>a.l[0].split('→ ')[1].split(' · ').includes(n.lab)), vue+' rangée '+(i+1)+' : pastilles de l\'arpège en degrés sur l\'accord (v1745 : '+[...new Set(bl.arp.map(n=>n.lab))].join(' ')+')');
    ok(a.l.every(x=>bl.lignes.includes(x)), vue+' rangée '+(i+1)+' : degrés lus sur chaque accord : '+bl.lignes.slice(1).join(' / '));
    if(vue==='paysage') ok(new Set(bl.tops).size===1 && bl.lefts[0]<bl.lefts[1] && bl.lefts[1]<bl.lefts[2], 'paysage rangée '+(i+1)+' : accord, arpège, gamme côte à côte');
    else ok(new Set(bl.tops).size===1 && bl.lefts[0]<bl.lefts[1] && bl.lefts[1]<bl.lefts[2], 'portrait rangée '+(i+1)+' : la page du PDF, les trois côte à côte (v1737)');
   });
   if(vue==='portrait') ok(r.nPages===2 && r.nRangees===4 && r.nCelsPdf===12 && r.png>10000, 'PDF : 2 pages, 4 rangées de 3, la page se dessine ('+r.png+' octets)');
   await p.close();
  }
  ok(errs.length===0,'aucune erreur JS '+errs.join('|'));
 }catch(e){ console.log('FAIL exception',e.message); fail++; }
 if(SAB) try{ fs.unlinkSync('essai/_sab1733.html'); }catch(e){}
 await b.close(); console.log(fail?'ROUGE':'VERT'); process.exit(fail?1:0); })();
