// v1924 — 🩺 TESTER LE SON (Jérémy, tablette : « ça hache toujours », impossible à reproduire ici). Une minute : la puissance de l'appareil (sons de charge, muets), trois façons d'ouvrir le moteur de son,
// puis une vraie grille couche par couche. Le résultat se lit sur un seul écran, à photographier. Rien n'est envoyé ; l'app se relance à la fin.
window._testSon=(function(){
  const E=(t,c,x)=>{ const n=document.createElement(t); if(c) n.className=c; if(x!==undefined) n.textContent=x; return n; }, dors=ms=>new Promise(z=>setTimeout(z,ms));
  let V=null, dit=null, L=null, fini=false;
  const ligne=(a,b,mal)=>{ const l=E("div","ts-l"+(mal===true?" mal":mal===false?" bon":"")); l.append(E("span",null,a),E("b",null,b)); L.append(l); };
  const lire=c=>{ const s=c.playbackStats||c.playoutStats, j=s?(s.toJSON?s.toJSON():s):{}; return {w:performance.now(), t:c.currentTime, n:j.underrunEvents??j.fallbackFramesEvents, d:j.underrunDuration??j.fallbackFramesDuration}; };
  // son manquant pendant ms : compteur de Chrome s'il existe, sinon retard de l'horloge du son sur la vraie
  async function mesure(c,ms){ const a=lire(c); let der=performance.now(), pire=0; const k=setInterval(()=>{ const n=performance.now(); pire=Math.max(pire,n-der-25); der=n; },25); await dors(ms); clearInterval(k); const z=lire(c), duree=(z.w-a.w)/1000;
    const sur=z.d!==undefined&&a.d!==undefined, perdu=sur?z.d-a.d:Math.max(0,duree-(z.t-a.t)-0.25); return {trous:sur?z.n-a.n:null, pct:Math.round(100*perdu/duree), avance:z.t-a.t, pire:Math.round(pire)}; }
  const dire=m=>m.avance<0.2?"muet : l'horloge du son n'avance pas":m.pct+" % de son perdu"+(m.trous===null?"":", "+m.trous+" trous");
  // combien de voix de charge (oscillateur + filtre + volume) avant que le son se troue
  async function puissance(opt){ const A=window.AudioContext||window.webkitAudioContext; let c; try{ c=new A(opt); }catch(e){ return {ok:-1,sr:0}; } const g=c.createGain(); g.gain.value=0; g.connect(c.destination); await Promise.race([c.resume().catch(()=>{}),dors(1500)]);
    let n=0, ok=0, muet=false; for(const but of [25,50,100,200,400,800]){ for(;n<but;n++){ const o=c.createOscillator(), f=c.createBiquadFilter(), v=c.createGain(); o.type="sawtooth"; o.frequency.value=80+n*3; o.connect(f); f.connect(v); v.connect(g); o.start(); } await dors(700); const m=await mesure(c,1800); if(m.avance<0.2){ muet=true; break; } if(m.pct>2) break; ok=but; }
    const r={ok,muet,sr:c.sampleRate,base:c.baseLatency}; try{ await c.close(); }catch(e){} return r; }
  async function lancer(){ const N=navigator, ua=(N.userAgent.match(/Chrome\/(\d+)/)||[])[1]; L.textContent=""; L.hidden=false; V.classList.add("court");
    ligne("Appareil",(N.hardwareConcurrency||"?")+" cœurs · "+(N.deviceMemory||"?")+" Go · Chrome "+(ua||"?")); ligne("Écran, version",innerWidth+" × "+innerHeight+" · "+((document.getElementById("versionBadge")||{}).textContent||"").trim().split(" ")[0]+" · allégé "+(_sonLeger?"oui":"non"));
    let i=0; const pas=t=>{ i++; dit.textContent="Étape "+i+" sur 7 — "+t; };
    for(const [nom,opt] of [["comme maintenant",{latencyHint:0.15}],["grande réserve",{latencyHint:"playback"}],["calcul réduit",{latencyHint:0.15,sampleRate:24000}]]){ pas("puissance, "+nom+" (silence, c'est normal)"); const r=await puissance(opt); ligne("Puissance, "+nom,r.ok<0?"refusé":(r.muet?"muet après "+r.ok:r.ok+" voix")+" · "+Math.round(r.sr/1000)+" kHz · "+Math.round(1000*(r.base||0))+" ms"); }
    pas("je prépare la grille"); initAudio(); try{ await Promise.race([audioCtx.resume(),dors(1500)]); }catch(e){} applyHomeChoice("style"); const f=STYLE_FAMILIES.find(f=>!f.nouveautes&&f.grids.some(g=>g.id==="prog-echharm-locrien-6")); _currentFamily=f; _selectedGrid=f.grids.find(g=>g.id==="prog-echharm-locrien-6"); enterPlay(); await dors(6000); const g=_activeGrid; g.intro=0; g.batterieDes=0;
    const m0=await mesure(audioCtx,3000); ligne("App ouverte, rien ne joue",dire(m0),m0.pct>1);
    for(const [nom,o] of [["Tout le groupe",[1,1,1,1,1,1]],["Sans nappe ni chœurs",[1,1,1,1,0,0]],["Guitare seule",[0,0,0,0,0,0]]]){ pas("j'écoute : "+nom.toLowerCase()); [_gridBassOn,_gridDrumsOn,_gridSoloOn,_gridPhraseOn,_gridNappeOn,_gridChoeurOn]=o.map(Boolean);
      toggleGridPlay(g,document.getElementById("gridPlayBtn")||document.createElement("button")); for(let k=0;k<40&&!_gridPlayOn;k++) await dors(250); await dors(3500); const an=audioCtx.createAnalyser(), x=new Float32Array(an.fftSize=16384); _sortieFinale().connect(an); let fort=0; const e=setInterval(()=>{ an.getFloatTimeDomainData(x); for(const v of x) fort=Math.max(fort,Math.abs(v)); },300);
      const m=await mesure(audioCtx,8000); clearInterval(e); try{ _sortieFinale().disconnect(an); }catch(z){} ligne(nom,(!_gridPlayOn||fort<0.01?"la grille n'a pas joué · ":"")+dire(m)+" · écran en retard de "+m.pire+" ms",m.pct>1||!_gridPlayOn||fort<0.01); stopGridPlay(true); await dors(1200); }
    fini=true; dit.textContent="Terminé. Fais une capture de cet écran et envoie-la-moi."; const b=E("button","ts-b","Fermer (l'app se relance)"); b.type="button"; b.addEventListener("click",()=>location.replace(location.pathname)); V.append(b); }
  function ouvrir(){ if(V) return; V=E("div"); V.id="testSon"; V.setAttribute("data-nofr",""); dit=E("p","ts-dit","Dure une minute environ. Le son va s'arrêter et repartir. Garde l'écran allumé et ne touche à rien."); L=E("div","ts-liste"); L.hidden=true;
    const go=E("button","ts-b ts-go","▶ Commencer"), non=E("button","ts-b","Annuler"); go.type=non.type="button"; non.addEventListener("click",()=>{ V.remove(); V=null; }); go.addEventListener("click",()=>{ go.remove(); non.remove(); lancer().catch(e=>{ dit.textContent="Le test s'est arrêté : "+e.message+". Fais quand même une capture."; }); });
    V.append(E("h3",null,"🩺 Tester le son"),dit,go,non,L); document.body.append(V); }
  const R=document.querySelector("#homeSauve .sv-rang"); if(R){ const h=E("h4",null,"Le son hache ?"), r=E("div","sv-rang"), b=E("button",null,"🩺 Tester le son"); b.type="button"; b.id="tsOuvrir"; b.className=R.querySelector("button").className; b.addEventListener("click",ouvrir); r.append(b); const Z=document.getElementById("homeSauve"); Z.append(h,r); }
  if(/[?&]testson\b/.test(location.search)) setTimeout(ouvrir,600);
  return {ouvrir,mesure,puissance,fini:()=>fini};
})();
