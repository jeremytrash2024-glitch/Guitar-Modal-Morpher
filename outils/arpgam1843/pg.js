// v1843 — Arpège et gammes : l'accord d'où l'on vient, ses gammes, et Arpège / Penta / Gamme sur le même manche
window._pentagam=(function(){
  const $=id=>document.getElementById(id), P=$("pentaMapPanel"), pays=()=>matchMedia("(orientation:landscape) and (max-height:600px)").matches;
  const E=(t,id,c,h)=>{ const e=document.createElement(t); if(id) e.id=id; if(c) e.className=c; if(h) e.innerHTML=h; if(t==="button") e.type="button"; return e; };
  // la note (ou les deux) qui fait la gamme, comme dans Couleurs modales ; demi-tons depuis la fondamentale
  const COUL={"major:1":[9],"major:2":[1],"major:3":[6],"major:4":[10],"major:5":[8],"major:6":[1,6],"melodicMinor:0":[11],"melodicMinor:2":[6,8],"melodicMinor:3":[6],"melodicMinor:5":[2],"melodicMinor:6":[1],"harmonicMinor:4":[1,8]};
  const mot=s=>s.replace(" — "," : ").replace("#11 & #5","la #4 et la #5").replace("b9 & b13","la b2 et la b6").replace(/le #11/g,"la #4").replace("la b9","la b2").replace("la 9","la 2").replace("la 6M","la 6").replace("7M sur mineur","la 7 sur un mineur").replace("la 7M","la 7");
  let q="maj7", fam="major", idx=0, vue="arpege", pi=0, nomRac=null, venu=null, jeu=null;
  const entree=()=>PENTA_CHORD_MAP.find(e=>e.chord===q), rac=()=>NOTES.indexOf(_pentaMapRoot), M=()=>entree().modes.find(m=>m.family===fam&&m.idx===idx)||entree().modes[0], F=()=>SCALES[M().family].modes[M().idx].formula;
  // les noms qu'on lit d'habitude (La♭ maj7, Do# m7) ; venu de Couleurs modales, le nom de là-bas
  function nomDe(pc,k){ const min=/^m(?!aj)/.test(k||q); return ["Do",min?"Do#":"Réb","Ré","Mib","Mi","Fa","Fa#","Sol",min?"Sol#":"Lab","La","Sib","Si"][pc]; }
  const suffixe=k=>k==="mMaj7"?"m(maj7)":k;
  function chiffre(d){ const f=F(); if(M().family==="melodicMinor"&&M().idx===6) return {0:"R",1:"b9",3:"#9",4:"3",6:"#11",8:"b13",10:"b7"}[d]; if(d===0) return "R"; if(d===6) return f.includes(7)||entree().semis.includes(6)&&/#11/.test(q)?"#4":"b5"; if(d===8) return f.includes(7)?"b6":f.includes(8)&&f.includes(4)?"#5":/#5|alt/.test(q)?"#5":"b6"; return {1:"b2",2:"2",3:"b3",4:"3",5:"4",7:"5",9:"6",10:"b7",11:"7"}[d]; }
  const notes=()=>vue==="arpege" ? entree().semis.map(s=>s%12) : vue==="penta" ? (M().pentaOverride||PENTA_TABLE[F().join(",")]||_autoPenta(F())) : F();
  function positions(){ let f=F(); if(vue==="arpege"){ const man=notes().filter(s=>!f.includes(s)); man.forEach(s=>{ f=f.map(x=>x===s-1&&!notes().includes(x)?s:x); }); }   // 7alt sur le lydien dominant : la #5 de l'accord prend la place de la 5
    return all3npsPositions({formula:f}, _pentaMapRoot); }
  const bas=p=>Math.min(...p.frets.flat());
  function placer(cible){ const L=positions(); if(!L.length){ pi=0; return; } if(cible===null||cible===undefined){ pi=Math.max(0,L.findIndex(p=>p.frets[0]&&p.frets[0].length&&(tun()[0]+p.frets[0][0]-rac())%12===0)); return; } pi=L.reduce((m,p,i)=>Math.abs(bas(p)-cible)<Math.abs(bas(L[m])-cible)?i:m,0); }
  const tun=()=>[...INSTRUMENTS[appState.instrument].tunings].reverse();
  // l'écran
  const tete=E("div","pgTete"), acc=E("select","pgAccord"), gear=E("button","pgGear","pg-b","⚙"), modes=E("div","pgModes"), vues=E("div","pgVues",null,'<button type="button" class="pg-b" data-v="arpege">Arpège</button><button type="button" class="pg-b" data-v="penta">Penta</button><button type="button" class="pg-b" data-v="gamme">Gamme</button>'), zone=E("div","pgManche"), pos=E("div","pgPos",null,'<button type="button" class="pg-b" aria-label="Position précédente">‹</button><span></span><button type="button" class="pg-b" aria-label="Position suivante">›</button>'), eco=E("button","pgEcoute","pg-b","▶ Écouter"), etu=E("button","pgEtude","pg-b","Travailler dans l'Étude"), regl=E("div","pgRegl"), diag=E("div","pgDiag"), etu2=E("button",null,"pg-b pg-etude2","Travailler dans l'Étude");
  acc.setAttribute("aria-label","Accord"); acc.setAttribute("data-nofr",""); $("pentaMapRoot").setAttribute("data-nofr",""); $("pentaMapRoot").setAttribute("aria-label","Fondamentale"); gear.setAttribute("aria-label","Réglages");
  tete.append($("pentaMapBackBtn"),acc,$("pentaMapRoot"),gear); regl.append(diag,etu2,P.querySelector(".arp-voice-row"),E("p","pgMot",null,"★ : la gamme qu'on joue d'abord sur cet accord. Les autres vont aussi, chacune avec sa couleur, en violet sur le manche. Tu peux toucher les notes.")); P.append(tete,modes,vues,zone,pos,eco,etu,regl);
  function rendre(){ if(P.classList.contains("hidden")) return; const R=rac(), e=entree(), f0=nomRac||nomDe(R);
    acc.innerHTML=""; PENTA_CHORD_MAP.forEach(x=>acc.append(new Option((nomRac||nomDe(R,x.chord))+" "+suffixe(x.chord),x.chord))); acc.value=q; [...$("pentaMapRoot").options].forEach((o,i)=>{ o.textContent=i===R?f0:nomDe(i); });
    modes.innerHTML=""; e.modes.forEach(m=>{ const b=E("button",null,null,`<b>${m.def?"<i>★</i> ":""}${m.name}</b><small>${mot(m.color)}</small>`), on=m===M(); b.setAttribute("aria-pressed",String(on)); b.addEventListener("click",()=>{ stop(); const c=ici(); fam=m.family; idx=m.idx; placer(c); rendre(); }); modes.append(b); });
    vues.querySelectorAll("button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.v===vue)));
    const L=positions(); pi=Math.min(pi,L.length-1); const p=L[pi], N=new Set(notes().map(s=>(R+s)%12)), C=COUL[M().family+":"+M().idx]||[]; zone.innerHTML="";
    pos.children[1].textContent=L.length?"Position "+(pi+1)+" / "+L.length:""; pos.children[0].disabled=pi<=0; pos.children[2].disabled=pi>=L.length-1;
    if(p){ const r=zone.getBoundingClientRect(), s=r.width>50&&r.height>50&&_coul.dessin(r,p.frets.map((c,i)=>c.filter(x=>N.has((tun()[i]+x)%12))),tun(),R,pc=>C.includes((pc-R+12)%12),(x,pc)=>chiffre((pc-R+12)%12),p.frets.flat()); if(s) zone.append(s); }
    else zone.textContent="Pas de position pour cet instrument.";
    diag.innerHTML=""; const v=doigte(); if(v){ const b=E("button"); b.setAttribute("aria-label","Entendre l'accord"); const s=buildChordDiagramSVG(v,{rootString:v.findIndex(x=>x&&x.fret!==null&&!x.muted),tuningLowToHigh:tun(),highlightTuning:tun(),showRoles:true,rolesRootPc:R,cmLabelMode:1}), t=s.querySelector("text[text-anchor=end]"); if(t){ t.setAttribute("x",14); t.setAttribute("font-size",17); const w=s.getAttribute("viewBox").split(" "); s.setAttribute("viewBox",`-10 ${w[1]} 130 ${w[3]}`); } b.append(s); b.addEventListener("click",()=>accord(1.8,voicingToMidi(v,tun()))); const n=E("span"); n.setAttribute("data-nofr",""); n.textContent=f0+" "+suffixe(q)+" : touche le doigté pour l'entendre."; diag.append(b,n); } }
  const ici=()=>{ const L=positions(); return L[pi]?bas(L[pi]):null; };
  // ▶ : l'accord tient, les notes montent sur le manche
  let nappe=[];
  // chaque son à son niveau : l'accord dessous, les notes devant (mesuré 300-3000 Hz) ; la sortie est prêtée le temps de lancer la note
  const DB={pad:-12.5,guitarA:12,nylon:7,kit:-8,guitar:10,piano:1.5,rhodes:.5,wurli:-4.5,synthpad:1.5,poly:8}; let prete=0; const sorties=new WeakMap();
  const passe=d=>{ if(!prete) return d; let m=sorties.get(d); if(!m){ m={}; sorties.set(d,m); } if(!m[prete]){ const g=audioCtx.createGain(); g.gain.value=Math.pow(10,prete/20); g.connect(d); m[prete]=g; } return m[prete]; };
  { const a=_keysOut; _keysOut=function(){ return passe(a.apply(this,arguments)); }; const b=_outBus; _outBus=function(){ return passe(b.apply(this,arguments)); }; }
  const avec=(k,f)=>{ prete=DB[k]||0; try{ f(); } finally{ prete=0; } }, note=(m,d)=>avec(pentaMapScaleVoice,()=>voiceFn(pentaMapScaleVoice)(m,audioCtx.currentTime+.01,d));
  function doigte(){ if(venu && venu.q===q && venu.r===rac()) return venu.v; const F=_mcFormes(entree().semis,rac(),tun(),null).map(x=>x.voicing).filter(v=>v.every(x=>!x||x.muted||x.fret===null||x.fret>0)); return F[0]||_pentaMapChordVoicing(entree().semis,rac()); }   // le doigté d'où l'on vient, sinon une forme fermée connue
  function accord(d,forme){ initAudio(); const M0=entree().semis.map(s=>48+rac()+s), S=forme||spreadChordVoicing(M0), t=audioCtx.currentTime+.02;
    const v=pentaMapChordVoice, f=v==="guitar"?Math.pow(10,DB.guitarA/20):Math.pow(10,(DB[v]||0)/20);
    if(v==="guitar") S.forEach((m,i)=>playGuitarMidi(m,d,.02+i*.022,.6*f)); else if(v==="nylon") S.forEach((m,i)=>playNylonMidi(m,d,.02+i*.03,.6*f)); else if(v==="kit") S.forEach((m,i)=>playChordKitNote(m,d,.012*i,.9*f,pentaMapChordKit)); else avec("pad",()=>S.forEach(m=>playPadNote(m,t,d,nappe))); }
  function suite(){ const L=[...zone.querySelectorAll(".cl-pt")].map(e=>[+e.dataset.m,e]).sort((a,b)=>a[0]-b[0]), T=L.map((x,i)=>x[0]%12===rac()?i:-1).filter(i=>i>=0); if(!L.length) return []; const de=T.length?T[0]:0, a=T.length>1?T[T.length-1]:L.length-1, S=L.slice(de,a+1); return S.filter((x,i)=>!i||x[0]!==S[i-1][0]); }   // de la tonique grave à la plus aiguë de la position
  function stop(){ if(!jeu) return; jeu.forEach(clearTimeout); jeu=null; eco.textContent="▶ Écouter"; eco.classList.remove("joue"); zone.querySelectorAll(".joue").forEach(e=>e.classList.remove("joue")); const n=audioCtx?audioCtx.currentTime:0; nappe.forEach(v=>{ try{ v.g.gain.cancelScheduledValues(n); v.g.gain.setValueAtTime(v.g.gain.value,n); v.g.gain.linearRampToValueAtTime(.0001,n+.08); ["o1","o2","o3"].forEach(k=>v[k]&&v[k].stop(n+.1)); }catch(e){} }); nappe=[]; }
  function ecouter(){ if(jeu){ stop(); return; } if(P.classList.contains("regl")) reglages(false); const S=suite(); if(!S.length) return; initAudio(); const pas=vue==="arpege"?.34:vue==="penta"?.27:.23, d=.7+S.length*pas+1, oct=S[0][0]<50?12:0; jeu=[]; nappe=[]; accord(d); eco.textContent="■ Arrêter"; eco.classList.add("joue");
    S.forEach(([m,e],i)=>jeu.push(setTimeout(()=>{ note(m+oct,i===S.length-1?1.4:pas*1.8); zone.querySelectorAll(".joue").forEach(x=>x.classList.remove("joue")); e.classList.add("joue"); },700+i*pas*1000))); jeu.push(setTimeout(stop,d*1000)); }   // une position grave s'entend mal au téléphone : on la joue une octave plus haut
  function reglages(v){ P.classList.toggle("regl",v); gear.textContent=v?"✕":"⚙"; gear.setAttribute("aria-label",v?"Fermer les réglages":"Réglages"); if(!v) rendre(); }
  function ranger(){ if(pays()){ if(pos.parentNode!==tete) tete.append(pos,eco); } else if(pos.parentNode===tete) zone.after(pos,eco); }
  gear.addEventListener("click",()=>{ stop(); reglages(!P.classList.contains("regl")); });
  acc.addEventListener("change",()=>{ stop(); const c=ici(); q=acc.value; const m=entree().modes.find(m=>m.def)||entree().modes[0]; fam=m.family; idx=m.idx; placer(c); rendre(); });
  vues.addEventListener("click",e=>{ const b=e.target.closest("button"); if(!b) return; stop(); const c=ici(); vue=b.dataset.v; placer(c); if(P.classList.contains("regl")) reglages(false); else rendre(); });
  pos.addEventListener("click",e=>{ const b=e.target.closest("button"); if(!b) return; stop(); pi+=b===pos.children[0]?-1:1; if(P.classList.contains("regl")) reglages(false); else rendre(); });
  eco.addEventListener("click",ecouter); [etu,etu2].forEach(b=>b.addEventListener("click",()=>{ stop(); _pentaMapOpenTraining(M().family,M().idx); }));
  $("pentaMapRoot").addEventListener("change",()=>{ stop(); nomRac=null; placer(null); });   // avant l'écouteur d'origine, qui redessine
  // la liste des 11 accords n'est plus construite : la même matière, un accord à la fois
  const remplir=()=>{ const s=$("pentaMapRoot"); if(!s.childElementCount){ NOTES.forEach(n=>s.appendChild(new Option(n,n))); s.addEventListener("change",()=>{ _pentaMapRoot=s.value; placer(null); rendre(); }); } s.value=_pentaMapRoot; };
  renderPentaMap=function(){ remplir(); ranger(); rendre(); };
  openPentaMap=function(){ nomRac=null; venu=null; _pentaMapFrom="home"; $("homeCards").classList.add("hidden"); P.classList.remove("hidden"); remplir(); placer(null); renderPentaMap(); };
  openPentaMapAtChord=function(r,k){ venu=null; _pentaMapFrom="modalColor"; _pentaMapRoot=r; q=PENTA_CHORD_MAP.some(e=>e.chord===k)?k:"maj7"; nomRac=null; let cible=null; const e=entree(); let m=e.modes.find(x=>x.def)||e.modes[0];
    try{ const J=_mcJoueInfo(_mcJoueIdx); if(J && ((J.st.rootPc%12)+12)%12===NOTES.indexOf(r)){ nomRac=J.sym.split(" ")[0].replace(/(m|°|\+).*$/,"")||null; const fr=J.forme&&J.forme.voicing.filter(v=>v&&!v.muted&&v.fret!==null&&v.fret>0).map(v=>v.fret); if(fr&&fr.length){ cible=Math.min(...fr); venu={q,r:NOTES.indexOf(r),v:J.forme.voicing}; }
      const pr=MODAL_COLOR_PROGS[_modalColorProgIdx], G=SCALES[pr.parent.family].modes[pr.parent.idx].formula.map(s=>(NOTES.indexOf(_modalColorRoot)+s)%12), g=e.modes.find(x=>{ const f=SCALES[x.family].modes[x.idx].formula; return f.length===G.length && f.every(s=>G.includes((NOTES.indexOf(r)+s)%12)); }); if(g) m=g; } }catch(x){}   // le mode qu'on entendait : Fa maj7 en Do = lydien
    fam=m.family; idx=m.idx; $("homeCards").classList.add("hidden"); $("modalColorPanel").classList.add("hidden"); P.classList.remove("hidden"); remplir(); placer(cible); renderPentaMap(); };
  { const h=$("homePentaMap"), n=h.cloneNode(true); h.replaceWith(n); n.addEventListener("click",()=>openPentaMap()); }
  function sync(){ const o=!P.classList.contains("hidden"); if(document.body.classList.contains("pentagam")===o) return; document.body.classList.toggle("pentagam",o); if(!o){ stop(); if(P.classList.contains("regl")) reglages(false); } }
  new MutationObserver(sync).observe(P,{attributes:true,attributeFilter:["class"]}); sync();
  let t=0; addEventListener("resize",()=>{ clearTimeout(t); t=setTimeout(()=>{ if(!P.classList.contains("hidden")){ stop(); ranger(); rendre(); } },90); });
  return {etat:()=>({q,fam,idx,vue,pi,root:_pentaMapRoot,joue:!!jeu}), suite:()=>suite().map(x=>x[0]), accord, note, notes, stop};
})();
