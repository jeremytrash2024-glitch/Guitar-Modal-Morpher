// v1876 — CHROMATISMES (vidéo YouTube résumée par Jérémy, « je ne sais pas faire les chromatismes ») : descendre un mode en glissant une chromatique entre deux notes. Trois étapes, son choix ; v1879 : une quatrième, viser une note, seul ou avec l'exemple (🎤 À toi).
// Un ton d'écart : la case du milieu. Un demi-ton : une case sous la cible, puis on remonte. La gamme reste sur les temps, les chromatiques tombent entre.
window._crSon=_sonFab("gmmCrSon2",[["nylon","Nylon"],["claire","Électrique"],["acier","Folk"],["piano","Piano"]],"nylon");
window._chroma=(function(){
  const $=id=>document.getElementById(id), S=$("accChroma"), corps=$("crCorps"); if(!S||!corps) return {};
  const MODES=[["ionien",[0,2,4,5,7,9,11],"R 2 3 4 5 6 7"],["dorien",[0,2,3,5,7,9,10],"R 2 b3 4 5 6 b7"],["phrygien",[0,1,3,5,7,8,10],"R b2 b3 4 5 b6 b7"],["lydien",[0,2,4,6,7,9,11],"R 2 3 #4 5 6 7"],["mixolydien",[0,2,4,5,7,9,10],"R 2 3 4 5 6 b7"],["éolien",[0,2,3,5,7,8,10],"R 2 b3 4 5 b6 b7"],["locrien",[0,1,3,5,6,8,10],"R b2 b3 4 b5 b6 b7"]];
  const OUV=[64,59,55,50,45,40], mod=n=>((n%12)+12)%12, PC=["Do","Do#","Ré","Ré#","Mi","Fa","Fa#","Sol","Sol#","La","La#","Si"];
  const M=Object.assign({mode:1,ton:9,bpm:60,accord:true,etape:1,geste:1,moi:false},(()=>{ try{ return JSON.parse(localStorage.getItem("gmmChroma")||"{}")||{}; }catch(e){ return {}; } })()), garder=()=>{ try{ localStorage.setItem("gmmChroma",JSON.stringify(M)); }catch(e){} };
  if(!MODES[M.mode]) M.mode=1; M.ton=mod(+M.ton||0); M.bpm=Math.min(160,Math.max(40,+M.bpm||60)); if(![1,2,3,4].includes(M.etape)) M.etape=1; M.geste=Math.min(6,Math.max(0,M.geste|0));
  // une lettre par degré ; entre Do# et Ré♭, l'écriture qui a le moins d'altérations
  function noms(){ const L=["Do","Ré","Mi","Fa","Sol","La","Si"], P=[0,2,4,5,7,9,11]; let best=null; for(let l=0;l<7;l++){ const N=MODES[M.mode][1].map((v,k)=>{ const i=(l+k)%7; let a=mod(M.ton+v-P[i]); if(a>6) a-=12; return {a,n:L[i]+(a>0?"#".repeat(a):"♭".repeat(-a))}; }), c=N.reduce((t,x)=>t+Math.abs(x.a)*(Math.abs(x.a)>1?9:1),0); if(Math.abs(N[0].a)<2&&(!best||c<best.c)) best={c,N}; } return best.N.map(x=>x.n); }
  // la ligne : 15 notes, la gamme aux rangs pairs, la chromatique entre. Une seule position, la même forme pour les 12 toniques (La : cases 6 à 11 ; Mi : 1 à 6 ; Mi♭ : 12 à 17).
  const dec=()=>{ const d=mod(M.ton-9); return d>6?d-12:d; };
  function ligne(){ const d=dec(), F=MODES[M.mode][1], N=noms(), D=MODES[M.mode][2].split(" "), G=[{b:69,nom:N[0],deg:"R"}]; for(let i=6;i>=0;i--) G.push({b:57+F[i],nom:N[i],deg:D[i]}); const L=[];
    G.forEach((x,i)=>{ x.s=x.b>=67?1:x.b>=62?2:3; if(i){ const p=G[i-1], ton=p.b-x.b===2, c={chroma:true,ton,b:x.b+(ton?1:-1),s:x.s}; const f=c.b-OUV[c.s]; if(f>11||f<6) c.s=p.s; c.nom=PC[mod(c.b+d)]; L.push(c); } L.push(x); });
    L.forEach(n=>{ n.midi=n.b+d; n.f=n.midi-OUV[n.s]; }); return L; }
  let L=ligne(), joue=false, boucle=0, minut=[], file=[], suite=0, vise=null, apres=null, sac=[], cote4=0, plan=null, nappe=null, essaiNo=0;
  const vue=i=>M.etape===3||(M.etape===1||M.etape===4?i%2===0:i>=M.geste*2&&i<=M.geste*2+2);
  corps.innerHTML='<div id="crPanel" data-nofr=""><div id="crTete"><select id="crTon" aria-label="Tonique"></select><select id="crMode" aria-label="Mode"></select><button type="button" id="crAccord">Accord</button></div><div id="crOng" role="group" aria-label="Étapes"></div><div id="crDit"><b></b><p></p></div><div id="crManche"></div><div id="crLigne"><div id="crRuban"></div><p id="crAide">Touche la note que tu veux viser.</p><div id="crViser" hidden><button type="button" id="crMoi">🎤 À toi</button><div id="crTemps"></div></div></div><div id="crBas"><button type="button" id="crJouer"></button><select id="crSon" aria-label="Son"></select><button type="button" id="crMoins" aria-label="Plus lent">−</button><span id="crBpm"></span><button type="button" id="crPlus" aria-label="Plus vite">+</button></div></div>';
  const P=$("crPanel"), pays=()=>matchMedia("(orientation:landscape) and (max-height:600px)").matches;
  [["1 · Gamme",1],["2 · Une",2],["3 · Tout",3],["4 · Viser",4]].forEach(([t,k])=>{ const b=document.createElement("button"); b.type="button"; b.textContent=t; b.dataset.e=k; b.addEventListener("click",()=>{ M.etape=k; change(); }); $("crOng").append(b); });
  MODES.forEach((m,k)=>$("crMode").append(new Option(m[0],k))); ["Do","Do# / Ré♭","Ré","Ré# / Mi♭","Mi","Fa","Fa# / Sol♭","Sol","Sol# / La♭","La","La# / Si♭","Si"].forEach((n,k)=>$("crTon").append(new Option(n,k)));

  // ———— l'écran
  function manche(){ const z=$("crManche"), r=z.getBoundingClientRect(); if(r.width<60) return; const a=Math.max(1,5+dec()), b=a+7, W=r.width, x0=6, fw=(W-x0*2)/(b-a+1); let dy=Math.min(44,fw*.8);
    if(pays()) dy=Math.min(dy,(r.height-27)/6.12); else{ const t=$("tabBar").getBoundingClientRect(), bas=(t.height&&t.top>innerHeight/2?t.top:innerHeight)-$("crLigne").offsetHeight-18; dy=Math.min(dy,(bas-r.top-scrollY-27)/6.12); }   // debout : le manche prend ce qui reste, la ligne de notes doit se voir sans défiler
    dy=Math.max(pays()?15:24,dy);
    const R=Math.min(18,fw*.4,dy*.56), y0=R+3, H=y0+5*dy+R+22, X=f=>x0+(f-a+.5)*fw, Y=s=>y0+s*dy, rep=[3,5,7,9,12,15,17,19]; let o=`<svg viewBox="0 0 ${W} ${H}" height="${H}" role="img" aria-label="Manche, cases ${a} à ${b}">`;
    for(let f=a;f<=b+1;f++) o+=`<line x1="${x0+(f-a)*fw}" x2="${x0+(f-a)*fw}" y1="${y0}" y2="${Y(5)}" stroke="${f===1?"#8a93a6":"#2e3442"}" stroke-width="${f===1?4:1.5}"/>`;
    for(let s=0;s<6;s++) o+=`<line x1="${x0}" x2="${W-x0}" y1="${Y(s)}" y2="${Y(s)}" stroke="#b9c0d0" stroke-width="${(1+s*.45).toFixed(2)}"/>`;
    for(let f=a;f<=b;f++){ const k=rep.includes(f); if(k) (f===12?[1.5,3.5]:[2.5]).forEach(s=>{ o+=`<circle cx="${X(f)}" cy="${Y(s)}" r="4" fill="#262c3a"/>`; }); o+=`<text x="${X(f)}" y="${H-5}" text-anchor="middle" font-size="${k?15:12}" font-weight="700" fill="${k?"#fff":"#7d859a"}">${f}</text>`; }
    const C=new Map(); L.forEach((n,i)=>{ const v=vue(i); if(n.chroma&&!v) return; const c=n.s+":"+n.f, p=C.get(c)||{n,ids:[],v:false,fl:new Set()}; p.ids.push(i); p.v=p.v||v; if(n.chroma) p.fl.add(n.ton?"↘":"↗"); C.set(c,p); });
    const W4=M.etape===4&&vise!==null?voisines():null; if(W4){ [W4.haut,W4.bas].forEach(n=>C.set(n.s+":"+n.f,{n,ids:[],v:true,fl:new Set([n.sens])})); }
    C.forEach(({n,ids,v,fl})=>{ if(M.etape===4){ const but=ids.includes(vise), x=X(n.f), y=Y(n.s), q=n.sens?R*.84:but?R*1.12:R*.8, t=n.sens||n.deg; o+=`<g class="cr-n${but?" cr-but":""}" data-i=" ${ids.join(" ")} " data-m="${n.midi}" data-s="${n.s}" data-f="${n.f}" opacity="${but||n.sens?1:.8}"><circle class="cr-h" cx="${x}" cy="${y}" r="${q+3.5}" fill="none"/><circle cx="${x}" cy="${y}" r="${q}" fill="${n.sens&&n.hors?"#ff9f43":"#2f6fed"}" ${n.sens&&!n.hors?'stroke="#ff9f43" stroke-width="3"':n.deg==="R"?'stroke="#ffd24a" stroke-width="3"':""}/><text x="${x}" y="${y+q*.34}" text-anchor="middle" font-size="${q*(t.length>1?.9:1)}" font-weight="700" fill="${n.sens&&n.hors?"#1c0f00":"#fff"}">${t}</text></g>`; return; }
      const q=n.chroma?R*.84:R, t=n.chroma?(fl.size>1?"↕":[...fl][0]):n.deg; o+=`<g class="cr-n" data-i=" ${ids.join(" ")} " data-s="${n.s}" data-f="${n.f}" opacity="${v?1:.25}"><circle class="cr-h" cx="${X(n.f)}" cy="${Y(n.s)}" r="${q+3.5}" fill="none"/><circle cx="${X(n.f)}" cy="${Y(n.s)}" r="${q}" fill="${n.chroma?"#ff9f43":"#2f6fed"}" ${n.deg==="R"?'stroke="#ffd24a" stroke-width="3"':""}/><text x="${X(n.f)}" y="${Y(n.s)+q*.34}" text-anchor="middle" font-size="${q*(t.length>1?.9:1)}" font-weight="700" fill="${n.chroma?"#1c0f00":"#fff"}">${t}</text></g>`; });
    z.innerHTML=o+"</svg>"; }
  function fleche(){ const h=$("homeBtn"), f=$("appBackBtn"), op=f&&(f.offsetParent||document.body); if(h&&f&&h.offsetParent){ const r=h.getBoundingClientRect(); document.body.style.setProperty("--ry-haut",Math.round(r.top+(r.height-44)/2-(op===document.body?-scrollY:op.getBoundingClientRect().top))+"px"); } }   // ← à la hauteur de 🏠, comme dans Rythme
  // ———— étape 4 : une note de l'accord à viser (R, 3, 5, 7) ; ses voisines, la case du dessus ↘ et celle du dessous ↗ (orange si elle est hors du mode)
  const BUTS=()=>[0,2,6,10,14];   // rangs dans la ligne : R, 7, 5, 3, R grave
  function voisines(){ const b=L[vise], F=MODES[M.mode][1], v=(k,sens)=>({midi:b.midi+k,s:b.s,f:b.f+k,sens,hors:!F.includes(mod(b.midi+k-M.ton))}); return {haut:v(1,"↘"),bas:v(-1,"↗")}; }
  function piocher(sauf){ if(!sac.length) sac=BUTS().sort(()=>Math.random()-.5); let k=sac.findIndex(x=>x!==sauf); if(k<0){ sac=BUTS().filter(x=>x!==sauf).sort(()=>Math.random()-.5); k=0; } return sac.splice(k,1)[0]; }
  function viser(){ if(vise===null) vise=piocher(null); if(apres===null) apres=piocher(vise); }
  const nom4=i=>L[i].nom+(i===0?" aigu":i===14?" grave":"");   // les deux toniques de la position
  const COTES=[["par en haut","↘"],["par en bas","↗"],["par les deux côtés","↘↗"]];
  function texte4(){ const t=$("crDit").firstChild, p=$("crDit").lastChild, b=document.createElement("span"), T=$("crTemps"); b.className="cr-but-n"; b.textContent=nom4(vise); t.textContent="Vise "; t.append(b," sur le temps 1"); p.textContent=(M.moi?"Par ↘ ou par ↗, à toi.":"La guitare arrive "+COTES[cote4%3][0]+".")+" Ensuite : "+nom4(apres); T.lastChild.firstChild.textContent=L[vise].nom; $("crMoi").setAttribute("aria-pressed",String(!!M.moi)); }
  // la phrase de l'exemple, trois notes : une bleue du même côté, la voisine juste avant le temps, la note visée ; ou les deux voisines
  function exemple(i,c){ const b=L[i].midi, F=MODES[M.mode][1], s=c===0?1:-1; let m=b+2*s; while(!F.includes(mod(m-M.ton))) m+=s; return c===2?[[7,b+1],[7.5,b-1],[8,b]]:[[7,m],[7.5,b+s],[8,b]]; }
  function clic(t,fort){ const o=audioCtx.createOscillator(), g=audioCtx.createGain(); o.type="triangle"; o.frequency.value=fort?1320:880; g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(fort?.36:.2,t+.002); g.gain.exponentialRampToValueAtTime(.0005,t+.07); o.connect(g); g.connect(_amBus().master); o.start(t); o.stop(t+.09); }
  const allume4=(sel,m)=>{ P.querySelectorAll("#crTemps .cr-on,#crManche .cr-on").forEach(e=>e.classList.remove("cr-on")); const e=sel&&P.querySelector(sel); if(e) e.classList.add("cr-on"); const g=m&&P.querySelector('#crManche g[data-m="'+m+'"]'); if(g) g.classList.add("cr-on"); };
  // un tour = 8 temps, la note visée tombe sur le 1 d'après (8). de = le temps où l'on entre : 4 au départ, une mesure pour se préparer
  function tour4(t0,T,de){ const {c,n,k}=plan; for(let b=de;b<8;b++) file.push([t0+b*T,rel=>clic(audioCtx.currentTime+Math.max(0,rel),b%4===0),b?()=>allume4('#crTemps [data-t="'+b+'"]'):null]);
    if(!de) file.push([t0+1.5*T,null,()=>{ vise=c; apres=n; cote4=k; texte4(); manche(); }]);
    exemple(c,k%3).forEach(([b,m],q)=>file.push([t0+b*T,rel=>{ if(!M.moi) _crSon.note(m,rel,(q===2?2.1:.58)*T,q===2?-30:-31); },()=>{ if(q===2) allume4('#crTemps [data-t="8"]',m); else if(!M.moi||q) allume4('#crTemps [data-t="'+(q?"e":7)+'"]',M.moi?0:m); }]));
    plan={c:n,n:piocher(n),k:k+1}; file.sort((x,y)=>x[0]-y[0]); }
  function rendre(){ L=ligne(); $("crMode").value=M.mode; $("crTon").value=M.ton; [...$("crOng").children].forEach(b=>b.setAttribute("aria-pressed",String(+b.dataset.e===M.etape)));
    const g=M.geste*2, [a,c,b]=[L[g],L[g+1],L[g+2]], t=$("crDit").firstChild, p=$("crDit").lastChild, m=(x,k)=>{ const e=document.createElement("span"); e.textContent=x; if(k) e.className=k; return e; }; t.innerHTML="";
    if(M.etape===1){ t.append(m(L[0].nom,"cr-ton")," "+MODES[M.mode][0]+", vers le grave"); p.textContent="Une note par temps. Tape du pied dessus."; }
    else if(M.etape===2){ t.append(a.nom+" → ",m(c.nom,"cr-chr")," → "+b.nom); p.textContent=(c.ton?"Un ton : passe par la case du milieu.":"Un demi-ton : la case d'en dessous, puis remonte."); }
    else if(M.etape===4){ viser(); texte4(); }
    else{ t.append("La gamme ",m("+ les chromatiques","cr-chr")); p.textContent="Le bleu reste sous le pied, l'orange passe entre."; }
    $("crAide").hidden=M.etape!==2; $("crViser").hidden=M.etape!==4; $("crRuban").classList.toggle("cr-cache",M.etape===4); const z=$("crRuban"); z.classList.toggle("cr-sans",M.etape===2); z.innerHTML=""; L.forEach((n,i)=>{ const e=document.createElement("button"), v=vue(i), k=document.createElement("i"), s=document.createElement("small"); e.type="button"; e.dataset.i=i; e.className=(n.chroma?"cr-c":"cr-g")+(v?"":" cr-off")+(n.deg==="R"?" cr-r":""); e.setAttribute("aria-label",n.nom+(n.chroma?", chromatique":"")); if(n.chroma&&!v) e.tabIndex=-1; k.textContent=n.nom; s.textContent=n.chroma||M.etape===2?"":i/2%4+1; e.append(k,s); e.addEventListener("click",()=>touche(i)); z.append(e); });
    boutons(); manche(); }
  function boutons(){ const j=$("crJouer"); j.textContent=joue?"■ Stop":"▶ Jouer"; j.classList.toggle("cr-stop",joue); $("crBpm").textContent="♩ "+M.bpm; $("crAccord").setAttribute("aria-pressed",String(!!M.accord)); }
  function allume(i){ P.querySelectorAll(".cr-on").forEach(e=>e.classList.remove("cr-on")); if(i===undefined) return; const r=P.querySelector('#crRuban [data-i="'+i+'"]'), g=P.querySelector('#crManche g[data-i*=" '+i+' "]'); if(r) r.classList.add("cr-on"); if(g) g.classList.add("cr-on"); }

  // ———— le son : l'électrique claire, l'accord du mode en nappe dessous
  const note=(i,rel,d)=>_crSon.note(L[i].midi,rel,d,L[i].chroma?-32:-30);
  function lache(){ if(!nappe) return; const p=nappe, t=audioCtx.currentTime; nappe=null; p.gain.cancelScheduledValues(t); p.gain.setValueAtTime(p.gain.value,t); p.gain.linearRampToValueAtTime(0,t+.4); setTimeout(()=>{ try{ p.disconnect(); }catch(e){} },600); }
  function tient(){ lache(); if(!M.accord||!joue) return; const F=MODES[M.mode][1], r=45+dec(), A=_amBus(), g=A.guitar, p=audioCtx.createGain(); p.connect(g); nappe=p; A.guitar=p; try{ [r,r+F[4],r+12+F[2],r+F[6]].forEach(m=>playChordKitNote(m,3600,.02,.41,"warm_pad")); }finally{ A.guitar=g; } }
  function motif(){ const g=M.geste*2; return M.etape===1?{long:12,ev:[0,2,4,6,8,10,12,14].map(i=>[i,i/2,i===14?2.4:1.1])}:M.etape===2?{long:4,ev:[[g,0,.58],[g+1,.5,.58],[g+2,1,2.2]]}:{long:12,ev:L.map((n,i)=>[i,i/2,i===14?2.4:.58])}; }
  const montre=()=>document.body.classList.contains("in-app")&&P.getClientRects().length>0;
  function prevoir(){ if(!montre()){ arreter(); return; } const T=60/M.bpm, now=audioCtx.currentTime; if(suite<now-.3){ file=[]; suite=now+.05; }
    while(suite<now+.16){ if(M.etape===4){ tour4(suite,T,0); suite+=8*T; continue; } const m=motif(); m.ev.forEach(([i,b,d])=>file.push([suite+b*T,rel=>note(i,rel,d*T),()=>allume(i)])); suite+=m.long*T; }
    while(file.length&&file[0][0]<now+.16){ const [t,son,montrer]=file.shift(); if(son) son(t-now); if(montrer) minut.push(setTimeout(montrer,Math.max(0,(t-now)*1000))); } if(minut.length>60) minut.splice(0,30); }
  function coupe(){ clearInterval(boucle); minut.forEach(clearTimeout); minut=[]; file=[]; _crSon.taire(); allume(); }
  function relance(){ if(!joue) return; coupe(); suite=audioCtx.currentTime+.12; if(M.etape===4){ const T=60/M.bpm; plan={c:vise,n:apres,k:cote4}; tour4(suite-4*T,T,4); suite+=4*T; } prevoir(); boucle=setInterval(prevoir,40); }
  function arreter(){ essaiNo++; if(!joue) return; joue=false; coupe(); lache(); boutons(); }
  async function jouer(){ if(joue){ arreter(); return; } initAudio(); if(typeof _gridPlayOn!=="undefined"&&_gridPlayOn) stopGridPlay(); if(audioCtx.state!=="running") audioCtx.resume(); const k=++essaiNo; coupe(); $("crJouer").textContent="⏳"; await _crSon.prete(); if(k!==essaiNo||!montre()){ if(k===essaiNo) boutons(); return; } joue=true; boutons(); tient(); relance(); }
  function change(){ garder(); minut.forEach(clearTimeout); rendre(); if(joue) relance(); else{ essaiNo++; coupe(); boutons(); } }
  function geste(){ if(M.etape===4){ if(!L[vise]) return; coupe(); const T=60/M.bpm; exemple(vise,cote4%3).forEach(([b,m],q)=>{ _crSon.note(m,.04+(b-7)*T,(q===2?1.4:.58)*T,q===2?-30:-31); minut.push(setTimeout(()=>allume4("",m),40+(b-7)*T*1000)); }); return; } _crSon.taire(); minut.forEach(clearTimeout); const T=60/M.bpm, g=M.geste*2; [0,1,2].forEach(k=>{ note(g+k,.04+k*T/2,k===2?1.3:T*.58); minut.push(setTimeout(()=>allume(g+k),40+k*T*500)); }); }
  function touche(i){ if(M.etape===2){ M.geste=Math.max(0,Math.min(6,Math.ceil(i/2)-1)); change(); if(!joue) geste(); } else if(!joue&&vue(i)){ coupe(); allume(i); note(i,.02,1.1); } }
  function basculer(){ M.moi=!M.moi; garder(); texte4(); if(joue&&M.moi) _crSon.taire(); }   // tout de suite, même au milieu de la phrase
  function tempo(d){ M.bpm=Math.min(160,Math.max(40,M.bpm+d)); garder(); boutons(); relance(); }
  $("crJouer").addEventListener("click",jouer); $("crMoins").addEventListener("click",()=>tempo(-5)); $("crPlus").addEventListener("click",()=>tempo(5)); $("crAccord").addEventListener("click",()=>{ M.accord=!M.accord; garder(); boutons(); if(joue) tient(); });
  $("crMoi").addEventListener("click",basculer); [["1",0],["2",1],["3",2],["4",3],["1",4],["2",5],["3",6],["4",7],["","e"],["1",8]].forEach(([n,t])=>{ if(t===0) return; const e=document.createElement("span"), i=document.createElement("i"), x=document.createElement("small"); e.dataset.t=t; if(t===8) x.textContent="1"; else i.textContent=n; e.append(i,x); $("crTemps").append(e); });
  $("crMode").addEventListener("change",e=>{ M.mode=+e.target.value; change(); if(joue) tient(); }); $("crTon").addEventListener("change",e=>{ M.ton=+e.target.value; change(); if(joue) tient(); });
  _crSon.sons.forEach(x=>$("crSon").append(new Option(x[1],x[0]))); $("crSon").value=_crSon.son(); $("crSon").addEventListener("change",e=>{ _crSon.regler(e.target.value).then(ok=>{ if(ok&&!joue&&vu) geste(); }); });   // un son choisi s'entend tout de suite
  $("crManche").addEventListener("click",e=>{ const g=e.target.closest("g[data-i]"); if(!g||joue||M.etape===2) return; if(M.etape===4){ coupe(); _crSon.note(+g.dataset.m,.02,1.1,-30); allume4("",g.dataset.m); return; } touche(+g.dataset.i.trim().split(" ")[0]); });
  document.addEventListener("visibilitychange",()=>{ if(document.hidden) arreter(); });
  // on ouvre : dessiner à la bonne taille ; on quitte : silence
  let vu=false; const sync=()=>{ const v=montre(); if(v===vu) return; vu=v; document.body.classList.toggle("chroma",v); if(v){ fleche(); rendre(); _crSon.prete(); } else arreter(); }, mo=new MutationObserver(()=>requestAnimationFrame(sync)); [S,document.body].forEach(e=>mo.observe(e,{attributes:true,attributeFilter:["class","open"]}));
  if(window.ResizeObserver){ let l=0,h=0; new ResizeObserver(()=>requestAnimationFrame(()=>{ const r=$("crManche").getBoundingClientRect(); if(Math.abs(r.width-l)>2||(pays()&&Math.abs(r.height-h)>2)){ l=r.width; h=r.height; if(vu) manche(); } })).observe($("crManche")); }
  { let t=0; addEventListener("resize",()=>{ clearTimeout(t); t=setTimeout(()=>{ if(vu){ fleche(); manche(); } },90); }); }
  // ← → du clavier : à l'étape 2, le passage d'à côté
  function cote(d){ if(!vu) return false; if(M.etape===2){ M.geste=(M.geste+d+7)%7; change(); if(!joue) geste(); } return true; }
  rendre(); sync();
  return {etat:()=>({...M,joue,nappe:!!nappe,vise,apres,cote4}), exemple:(i,c)=>exemple(i,c), viserNote:i=>{ vise=i; apres=piocher(i); rendre(); }, ligne:()=>L, arreter, cote, poser:(ton,mode)=>{ M.ton=ton; M.mode=mode; change(); }};
})();
