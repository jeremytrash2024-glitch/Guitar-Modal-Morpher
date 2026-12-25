// v1876 — CHROMATISMES (vidéo YouTube résumée par Jérémy, « je ne sais pas faire les chromatismes ») : descendre un mode en glissant une chromatique entre deux notes. Trois étapes, son choix.
// Un ton d'écart : la case du milieu. Un demi-ton : une case sous la cible, puis on remonte. La gamme reste sur les temps, les chromatiques tombent entre.
window._crSon=_sonFab("gmmCrSon2",[["nylon","Nylon"],["claire","Électrique"],["acier","Folk"],["piano","Piano"]],"nylon");
window._chroma=(function(){
  const $=id=>document.getElementById(id), S=$("accChroma"), corps=$("crCorps"); if(!S||!corps) return {};
  const MODES=[["ionien",[0,2,4,5,7,9,11],"R 2 3 4 5 6 7"],["dorien",[0,2,3,5,7,9,10],"R 2 b3 4 5 6 b7"],["phrygien",[0,1,3,5,7,8,10],"R b2 b3 4 5 b6 b7"],["lydien",[0,2,4,6,7,9,11],"R 2 3 #4 5 6 7"],["mixolydien",[0,2,4,5,7,9,10],"R 2 3 4 5 6 b7"],["éolien",[0,2,3,5,7,8,10],"R 2 b3 4 5 b6 b7"],["locrien",[0,1,3,5,6,8,10],"R b2 b3 4 b5 b6 b7"]];
  const OUV=[64,59,55,50,45,40], mod=n=>((n%12)+12)%12, PC=["Do","Do#","Ré","Ré#","Mi","Fa","Fa#","Sol","Sol#","La","La#","Si"];
  const M=Object.assign({mode:1,ton:9,bpm:60,accord:true,etape:1,geste:1},(()=>{ try{ return JSON.parse(localStorage.getItem("gmmChroma")||"{}")||{}; }catch(e){ return {}; } })()), garder=()=>{ try{ localStorage.setItem("gmmChroma",JSON.stringify(M)); }catch(e){} };
  if(!MODES[M.mode]) M.mode=1; M.ton=mod(+M.ton||0); M.bpm=Math.min(160,Math.max(40,+M.bpm||60)); if(![1,2,3].includes(M.etape)) M.etape=1; M.geste=Math.min(6,Math.max(0,M.geste|0));
  // une lettre par degré ; entre Do# et Ré♭, l'écriture qui a le moins d'altérations
  function noms(){ const L=["Do","Ré","Mi","Fa","Sol","La","Si"], P=[0,2,4,5,7,9,11]; let best=null; for(let l=0;l<7;l++){ const N=MODES[M.mode][1].map((v,k)=>{ const i=(l+k)%7; let a=mod(M.ton+v-P[i]); if(a>6) a-=12; return {a,n:L[i]+(a>0?"#".repeat(a):"♭".repeat(-a))}; }), c=N.reduce((t,x)=>t+Math.abs(x.a)*(Math.abs(x.a)>1?9:1),0); if(Math.abs(N[0].a)<2&&(!best||c<best.c)) best={c,N}; } return best.N.map(x=>x.n); }
  // la ligne : 15 notes, la gamme aux rangs pairs, la chromatique entre. Une seule position, la même forme pour les 12 toniques (La : cases 6 à 11 ; Mi : 1 à 6 ; Mi♭ : 12 à 17).
  const dec=()=>{ const d=mod(M.ton-9); return d>6?d-12:d; };
  function ligne(){ const d=dec(), F=MODES[M.mode][1], N=noms(), D=MODES[M.mode][2].split(" "), G=[{b:69,nom:N[0],deg:"R"}]; for(let i=6;i>=0;i--) G.push({b:57+F[i],nom:N[i],deg:D[i]}); const L=[];
    G.forEach((x,i)=>{ x.s=x.b>=67?1:x.b>=62?2:3; if(i){ const p=G[i-1], ton=p.b-x.b===2, c={chroma:true,ton,b:x.b+(ton?1:-1),s:x.s}; const f=c.b-OUV[c.s]; if(f>11||f<6) c.s=p.s; c.nom=PC[mod(c.b+d)]; L.push(c); } L.push(x); });
    L.forEach(n=>{ n.midi=n.b+d; n.f=n.midi-OUV[n.s]; }); return L; }
  let L=ligne(), joue=false, boucle=0, minut=[], file=[], suite=0, nappe=null, essaiNo=0;
  const vue=i=>M.etape===3||(M.etape===1?i%2===0:i>=M.geste*2&&i<=M.geste*2+2);
  corps.innerHTML='<div id="crPanel" data-nofr=""><div id="crTete"><select id="crTon" aria-label="Tonique"></select><select id="crMode" aria-label="Mode"></select><button type="button" id="crAccord">Accord</button></div><div id="crOng" role="group" aria-label="Étapes"></div><div id="crDit"><b></b><p></p></div><div id="crManche"></div><div id="crLigne"><div id="crRuban"></div><p id="crAide">Touche la note que tu veux viser.</p></div><div id="crBas"><button type="button" id="crJouer"></button><select id="crSon" aria-label="Son"></select><button type="button" id="crMoins" aria-label="Plus lent">−</button><span id="crBpm"></span><button type="button" id="crPlus" aria-label="Plus vite">+</button></div></div>';
  const P=$("crPanel"), pays=()=>matchMedia("(orientation:landscape) and (max-height:600px)").matches;
  [["1 · Gamme",1],["2 · Une seule",2],["3 · Tout",3]].forEach(([t,k])=>{ const b=document.createElement("button"); b.type="button"; b.textContent=t; b.dataset.e=k; b.addEventListener("click",()=>{ M.etape=k; change(); }); $("crOng").append(b); });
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
    C.forEach(({n,ids,v,fl})=>{ const q=n.chroma?R*.84:R, t=n.chroma?(fl.size>1?"↕":[...fl][0]):n.deg; o+=`<g class="cr-n" data-i=" ${ids.join(" ")} " data-s="${n.s}" data-f="${n.f}" opacity="${v?1:.25}"><circle class="cr-h" cx="${X(n.f)}" cy="${Y(n.s)}" r="${q+3.5}" fill="none"/><circle cx="${X(n.f)}" cy="${Y(n.s)}" r="${q}" fill="${n.chroma?"#ff9f43":"#2f6fed"}" ${n.deg==="R"?'stroke="#ffd24a" stroke-width="3"':""}/><text x="${X(n.f)}" y="${Y(n.s)+q*.34}" text-anchor="middle" font-size="${q*(t.length>1?.9:1)}" font-weight="700" fill="${n.chroma?"#1c0f00":"#fff"}">${t}</text></g>`; });
    z.innerHTML=o+"</svg>"; }
  function fleche(){ const h=$("homeBtn"), f=$("appBackBtn"), op=f&&(f.offsetParent||document.body); if(h&&f&&h.offsetParent){ const r=h.getBoundingClientRect(); document.body.style.setProperty("--ry-haut",Math.round(r.top+(r.height-44)/2-(op===document.body?-scrollY:op.getBoundingClientRect().top))+"px"); } }   // ← à la hauteur de 🏠, comme dans Rythme
  function rendre(){ L=ligne(); $("crMode").value=M.mode; $("crTon").value=M.ton; [...$("crOng").children].forEach(b=>b.setAttribute("aria-pressed",String(+b.dataset.e===M.etape)));
    const g=M.geste*2, [a,c,b]=[L[g],L[g+1],L[g+2]], t=$("crDit").firstChild, p=$("crDit").lastChild, m=(x,k)=>{ const e=document.createElement("span"); e.textContent=x; if(k) e.className=k; return e; }; t.innerHTML="";
    if(M.etape===1){ t.append(m(L[0].nom,"cr-ton")," "+MODES[M.mode][0]+", vers le grave"); p.textContent="Une note par temps. Tape du pied dessus."; }
    else if(M.etape===2){ t.append(a.nom+" → ",m(c.nom,"cr-chr")," → "+b.nom); p.textContent=(c.ton?"Un ton : passe par la case du milieu.":"Un demi-ton : la case d'en dessous, puis remonte."); }
    else{ t.append("La gamme ",m("+ les chromatiques","cr-chr")); p.textContent="Le bleu reste sous le pied, l'orange passe entre."; }
    $("crAide").hidden=M.etape!==2; const z=$("crRuban"); z.classList.toggle("cr-sans",M.etape===2); z.innerHTML=""; L.forEach((n,i)=>{ const e=document.createElement("button"), v=vue(i), k=document.createElement("i"), s=document.createElement("small"); e.type="button"; e.dataset.i=i; e.className=(n.chroma?"cr-c":"cr-g")+(v?"":" cr-off")+(n.deg==="R"?" cr-r":""); e.setAttribute("aria-label",n.nom+(n.chroma?", chromatique":"")); if(n.chroma&&!v) e.tabIndex=-1; k.textContent=n.nom; s.textContent=n.chroma||M.etape===2?"":i/2%4+1; e.append(k,s); e.addEventListener("click",()=>touche(i)); z.append(e); });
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
    while(suite<now+.16){ const m=motif(); m.ev.forEach(([i,b,d])=>file.push([i,suite+b*T,d*T])); suite+=m.long*T; }
    while(file.length&&file[0][1]<now+.16){ const [i,t,d]=file.shift(); note(i,t-now,d); minut.push(setTimeout(()=>allume(i),Math.max(0,(t-now)*1000))); } if(minut.length>60) minut.splice(0,30); }
  function coupe(){ clearInterval(boucle); minut.forEach(clearTimeout); minut=[]; file=[]; _crSon.taire(); allume(); }
  function relance(){ if(!joue) return; coupe(); suite=audioCtx.currentTime+.12; prevoir(); boucle=setInterval(prevoir,40); }
  function arreter(){ essaiNo++; if(!joue) return; joue=false; coupe(); lache(); boutons(); }
  async function jouer(){ if(joue){ arreter(); return; } initAudio(); if(typeof _gridPlayOn!=="undefined"&&_gridPlayOn) stopGridPlay(); if(audioCtx.state!=="running") audioCtx.resume(); const k=++essaiNo; coupe(); $("crJouer").textContent="⏳"; await _crSon.prete(); if(k!==essaiNo||!montre()){ if(k===essaiNo) boutons(); return; } joue=true; boutons(); tient(); relance(); }
  function change(){ garder(); minut.forEach(clearTimeout); rendre(); if(joue) relance(); else{ essaiNo++; coupe(); boutons(); } }
  function geste(){ _crSon.taire(); minut.forEach(clearTimeout); const T=60/M.bpm, g=M.geste*2; [0,1,2].forEach(k=>{ note(g+k,.04+k*T/2,k===2?1.3:T*.58); minut.push(setTimeout(()=>allume(g+k),40+k*T*500)); }); }
  function touche(i){ if(M.etape===2){ M.geste=Math.max(0,Math.min(6,Math.ceil(i/2)-1)); change(); if(!joue) geste(); } else if(!joue&&vue(i)){ coupe(); allume(i); note(i,.02,1.1); } }
  function tempo(d){ M.bpm=Math.min(160,Math.max(40,M.bpm+d)); garder(); boutons(); relance(); }
  $("crJouer").addEventListener("click",jouer); $("crMoins").addEventListener("click",()=>tempo(-5)); $("crPlus").addEventListener("click",()=>tempo(5)); $("crAccord").addEventListener("click",()=>{ M.accord=!M.accord; garder(); boutons(); if(joue) tient(); });
  $("crMode").addEventListener("change",e=>{ M.mode=+e.target.value; change(); if(joue) tient(); }); $("crTon").addEventListener("change",e=>{ M.ton=+e.target.value; change(); if(joue) tient(); });
  _crSon.sons.forEach(x=>$("crSon").append(new Option(x[1],x[0]))); $("crSon").value=_crSon.son(); $("crSon").addEventListener("change",e=>{ _crSon.regler(e.target.value).then(ok=>{ if(ok&&!joue&&vu) geste(); }); });   // un son choisi s'entend tout de suite
  $("crManche").addEventListener("click",e=>{ const g=e.target.closest("g[data-i]"); if(!g||joue||M.etape===2) return; touche(+g.dataset.i.trim().split(" ")[0]); });
  document.addEventListener("visibilitychange",()=>{ if(document.hidden) arreter(); });
  // on ouvre : dessiner à la bonne taille ; on quitte : silence
  let vu=false; const sync=()=>{ const v=montre(); if(v===vu) return; vu=v; document.body.classList.toggle("chroma",v); if(v){ fleche(); rendre(); _crSon.prete(); } else arreter(); }, mo=new MutationObserver(()=>requestAnimationFrame(sync)); [S,document.body].forEach(e=>mo.observe(e,{attributes:true,attributeFilter:["class","open"]}));
  if(window.ResizeObserver){ let l=0,h=0; new ResizeObserver(()=>requestAnimationFrame(()=>{ const r=$("crManche").getBoundingClientRect(); if(Math.abs(r.width-l)>2||(pays()&&Math.abs(r.height-h)>2)){ l=r.width; h=r.height; if(vu) manche(); } })).observe($("crManche")); }
  { let t=0; addEventListener("resize",()=>{ clearTimeout(t); t=setTimeout(()=>{ if(vu){ fleche(); manche(); } },90); }); }
  // ← → du clavier : à l'étape 2, le passage d'à côté
  function cote(d){ if(!vu) return false; if(M.etape===2){ M.geste=(M.geste+d+7)%7; change(); if(!joue) geste(); } return true; }
  rendre(); sync();
  return {etat:()=>({...M,joue,nappe:!!nappe}), ligne:()=>L, arreter, cote, poser:(ton,mode)=>{ M.ton=ton; M.mode=mode; change(); }};
})();
