import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# menu Motif au-dessus de ▶ Jouer
rep('''            <div class="ctrl-row" style="margin-top:8px;">
                <button class="pill-btn primary" id="arpJouer"''','''            <div class="ctrl-row" style="margin-top:8px;">   <!-- v1723 : générateur de séquences -->
                <select id="arpMotif" class="cp-voix" aria-label="Motif" style="flex:1 1 auto;"><option value="simple">Motif : l'arpège tel quel</option><option value="g3">Motif : groupes de 3</option><option value="g4">Motif : groupes de 4</option><option value="g5">Motif : groupes de 5</option><option value="g7">Motif : groupes de 7</option><option value="1324">Motif : 1·3·2·4</option><option value="t13">Motif : sauts 1·3, 2·4…</option></select>
            </div>
            <div class="ctrl-row" style="margin-top:8px;">
                <button class="pill-btn primary" id="arpJouer"''')
rep('''let sens="ar";   /* v1722 : sens de ▶ Jouer — m (monte), d (descend), ar (monte puis redescend), s1324 (1·3·2·4 qui monte) */
const SENS=["ar","m","d","s1324"], SENS_TXT={m:"↗",d:"↘",ar:"↗↘",s1324:"1·3·2·4"};''','''let sens="ar";   /* v1722 : sens de ▶ Jouer — m (monte), d (descend), ar (monte puis redescend) */
const SENS=["ar","m","d"], SENS_TXT={m:"↗",d:"↘",ar:"↗↘"};
let motif="simple";   /* v1723 : motif joué sur les notes de l'arpège (groupes de 3/4/5/7, 1·3·2·4, sauts 1·3) */
const MOTIFS=["simple","g3","g4","g5","g7","1324","t13"];''')
rep('''if(SENS.includes(s.sens)) sens=s.sens; }catch(e){}''','''if(SENS.includes(s.sens)) sens=s.sens; if(s.sens==="s1324"){ sens="m"; motif="1324"; } if(MOTIFS.includes(s.motif)) motif=s.motif; }catch(e){}''')
rep('''JSON.stringify({note,type,vue,pos,dep,depMode,sens})''','''JSON.stringify({note,type,vue,pos,dep,depMode,sens,motif})''')
rep('''  let seq;   // v1722 : sens de lecture
  if(sens==="m") seq=monte;
  else if(sens==="d"){ let j=tous.length-1; if(depOn()){ const d0=depart(); for(let k=tous.length-1;k>=0;k--) if(tous[k].s===d0){ j=k; break; } } seq=tous.slice(0,j+1).reverse(); }   // du plus haut dans la position
  else if(sens==="s1324"){ seq=[]; for(let i=0;i+3<monte.length;i++) seq.push(monte[i],monte[i+2],monte[i+1],monte[i+3]); if(!seq.length) seq=monte; }
  else seq=monte.concat(monte.slice(0,-1).reverse());''','''  // v1722 : sens de lecture ; v1723 : motif posé sur la ligne (groupes, 1·3·2·4, sauts 1·3), 1re note de chaque groupe accentuée
  let j=tous.length-1; if(depOn()){ const d0=depart(); for(let k=tous.length-1;k>=0;k--) if(tous[k].s===d0){ j=k; break; } }
  const desc=tous.slice(0,j+1).reverse();   // ↘ : du plus haut dans la position
  const grp=L=>{ const G=[], k={g3:3,g4:4,g5:5,g7:7}[motif];
    if(k){ for(let i=0;i+k<=L.length;i++) G.push(L.slice(i,i+k)); }
    else if(motif==="1324"){ for(let i=0;i+3<L.length;i++) G.push([L[i],L[i+2],L[i+1],L[i+3]]); }
    else if(motif==="t13"){ for(let i=0;i+2<L.length;i++) G.push([L[i],L[i+2]]); }
    if(!G.length) G.push(L); return G; };
  const ligne = motif==="simple" ? (sens==="m" ? [monte] : sens==="d" ? [desc] : [monte.concat(monte.slice(0,-1).reverse())])
              : (sens==="m" ? grp(monte) : sens==="d" ? grp(desc) : grp(monte).concat(grp(monte.slice().reverse())));
  const seq=[], acc=[]; ligne.forEach(G=>G.forEach((n,i)=>{ seq.push(n); acc.push(motif!=="simple" && i===0); }));''')
rep('''pas=30/Math.max(40,bpm);   // croches''','''pas=(motif==="simple"?30:15)/Math.max(40,bpm);   // croches ; double-croches avec un motif (v1723)''')
rep('''playGuitarMidi(n.midi, pas*0.95, 0.1+i*pas, 0.55);''','''playGuitarMidi(n.midi, pas*0.95, 0.1+i*pas, motif==="simple" ? 0.55 : acc[i] ? 0.8 : 0.42);''')
rep('''  sensB.addEventListener("click",()=>{''','''  const motB=document.getElementById("arpMotif"); motB.value=motif;   // v1723
  motB.addEventListener("change",e=>{ arreter(); motif=e.target.value; garder(); });
  sensB.addEventListener("click",()=>{''')
rep('>v1722 · 18/12</div>','>v1723 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
