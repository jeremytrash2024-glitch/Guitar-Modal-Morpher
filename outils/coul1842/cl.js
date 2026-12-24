// v1842 — Couleurs modales, couché : le manche dessiné à la taille de la place, Gamme / Doigté, et ⚙ (les réglages y sont déplacés, puis rendus debout)
window._coul=(function(){
  const $=id=>document.getElementById(id), P=$("modalColorPanel"), pays=()=>matchMedia("(orientation:landscape) and (max-height:600px)").matches, E=(t,h)=>{ const e=document.createElement(t); if(h) e.innerHTML=h; return e; };
  $("modalColorProg").parentElement.id="clTete";
  const gear=E("button","⚙"); gear.type="button"; gear.id="clGear"; gear.setAttribute("aria-label","Réglages"); P.append(gear);
  const regl=E("div"); regl.id="clRegl"; P.append(regl);
  const bas=E("div",'<button type="button" data-v="gamme" aria-pressed="true">Gamme</button><button type="button" data-v="doigte" aria-pressed="false">Doigté</button>'); bas.id="clBas"; P.append(bas);
  let vue="gamme", place=null;
  function peindre(){ P.classList.toggle("doigte",vue==="doigte"); bas.querySelectorAll("button").forEach(b=>b.setAttribute("aria-pressed",String(!P.classList.contains("regl") && b.dataset.v===vue))); }
  function reglages(v){ P.classList.toggle("regl",v); gear.textContent=v?"✕":"⚙"; gear.setAttribute("aria-label",v?"Fermer les réglages":"Réglages"); peindre(); if(!v) redessiner(); }
  gear.addEventListener("click",()=>reglages(!P.classList.contains("regl")));
  bas.addEventListener("click",e=>{ const b=e.target.closest("button"); if(!b) return; vue=b.dataset.v; reglages(false); });
  // les réglages : les vrais boutons, déplacés tant que l'écran est couché
  function ranger(){ const oui=pays() && !P.classList.contains("hidden"); if(oui===!!place) return;
    if(oui){ place=[]; const det=$("modalColorReglages"); det._cl=det.open; det.open=true; const lig=E("div"); lig.className="cl-lig";
      const va=(e,ou)=>{ if(!e) return; const m=document.createComment("cl"); e.before(m); place.push([e,m]); ou.append(e); };
      va($("nappeRacCouleurs"),regl); regl.append(lig); va($("modalColorCoul"),lig); va($("modalColorPedal"),lig); va($("modalColorDegToggle"),lig); va(det,regl); }
    else { place.forEach(([e,m])=>m.replaceWith(e)); place=null; regl.innerHTML=""; $("modalColorReglages").open=!!$("modalColorReglages")._cl; reglages(false); }
    if(typeof _mcRelabel==="function") _mcRelabel(); }
  function redessiner(){ if(!P.classList.contains("hidden") && typeof _modalRedrawBoard==="function" && _modalRedrawBoard) _modalRedrawBoard(); }
  function cartes(){ const box=$("modalColorChords"), C=[...box.children], n=C.length; box.style.setProperty("--cl-col",n<=3?1:2); box.classList.toggle("cl-serre",n>4); C.forEach(c=>{ const s=c.querySelector(".mc-sym"); if(s) c.style.setProperty("--n",Math.max(7,s.textContent.length*(n<=3?.5:1)*.95)); const m=c.querySelector(".mc-mode"), q=c.querySelector(".mc-pill"); c.style.setProperty("--m",Math.max(8,(m?m.textContent.length:0)+(q?q.textContent.length:0)+1)); }); }
  // le manche de la maquette ; mêmes notes, mêmes chiffres, toucher une note la joue toujours
  function manche(pos,tun,rootPc,charPc,degRoot,force){ const z=$("modalColorBoard").getBoundingClientRect(); if(!pays() || z.width<50 || z.height<50) return null;
    const L=pos.filter(Array.isArray).flat(), vide=L.includes(0), fr=L.filter(f=>f>0); if(!fr.length) return null;
    const a=vide?1:Math.min(...fr), b=Math.max(a+4,Math.max(...fr)), W=z.width, H=z.height, nS=pos.length, r=Math.min(16,(H-24)/((nS-1)*2.3+2)-.8), y0=r+3, pas=(H-y0-r-21)/(nS-1), y=i=>y0+i*pas, x0=30+(vide?2*r+4:0), fw=(W-x0-4)/(b-a+1), X=f=>f===0?30+r:x0+(f-a+.5)*fw, S=(t,o,c)=>{ const e=document.createElementNS(SVGNS,t); for(const k in o) e.setAttribute(k,o[k]); if(c!==undefined) e.textContent=c; return e; };
    const s=S("svg",{viewBox:`0 0 ${W} ${H}`,class:"cl-manche"});
    for(let f=a;f<=b+1;f++) s.append(S("line",{x1:x0+(f-a)*fw,x2:x0+(f-a)*fw,y1:y(0),y2:y(nS-1),stroke:f===1?"#8a93a6":"#3a4152","stroke-width":f===1?3:1.5}));
    for(let i=0;i<nS;i++){ s.append(S("line",{x1:x0,x2:W-4,y1:y(i),y2:y(i),stroke:"#aab2c5","stroke-width":1+i*.3}),S("text",{x:24,y:y(i)+4,"text-anchor":"end",fill:"#7d859a","font-size":12},_noteFr(NOTES[((tun[nS-1-i])%12+12)%12]))); }
    for(let f=a;f<=b;f++){ const k=[3,5,7,9,12,15,17,19].includes(f); s.append(S("text",{class:"cl-case",x:X(f),y:H-3,"text-anchor":"middle",fill:k?"#fff":"#7d859a","font-size":k?15:12.5,"font-weight":700},String(f))); }
    pos.forEach((F,c)=>{ if(!Array.isArray(F)) return; F.forEach(f=>{ const midi=tun[c]+f, pc=(midi%12+12)%12, R=pc===rootPc, C=!R && charPc!==null && charPc!==undefined && pc===charPc, lab=_npsDotLabel(f,pc,rootPc,degRoot,force), cy=y(nS-1-c);
      const o=S("circle",{class:"cl-pt"+(C?" cl-coul":"")+(R?" cl-ton":""),"data-m":midi,cx:X(f),cy,r:C?r+1:r,fill:C?"#8b3ff0":"#2f7df6",stroke:R?"#f5c518":C?"#d9b8ff":"#2f7df6","stroke-width":R?3.5:C?2:1}); o.style.cursor="pointer"; o.addEventListener("click",()=>voiceFn(fretboardVoice)(midi));
      s.append(o,S("text",{x:X(f),y:cy+Math.min(13,r*1.05)*.36,"text-anchor":"middle",fill:"#fff","font-size":Math.min(13,r*1.05),"font-weight":700,"pointer-events":"none"},lab)); }); });
    return s; }
  { const a=renderModalColor; renderModalColor=function(){ const r=a.apply(this,arguments); cartes(); return r; }; }
  { const a=_mcJoueRender; _mcJoueRender=function(){ const r=a.apply(this,arguments), s=document.querySelector("#modalColorJoue .mc-forme svg"), t=s && s.querySelector("text[text-anchor=end]"); if(t){ t.setAttribute("x",14); t.setAttribute("font-size",17); const v=s.getAttribute("viewBox").split(" "); s.setAttribute("viewBox",`-10 ${v[1]} 130 ${v[3]}`); } return r; }; }   // le numéro de case était mordu par la pastille
  // la carte dit #4, le manche écrivait b5 : quand la gamme a la quinte juste, la note à 6 demi-tons est la #4 (debout aussi)
  { const a=_npsDotLabel; let quinte=false; window._clQuinte=v=>{ quinte=v; }; _npsDotLabel=function(){ const l=a.apply(this,arguments); return quinte && l==="b5" ? "#4" : l; }; }
  function sync(){ const o=!P.classList.contains("hidden"); if(document.body.classList.contains("couleurs")!==o) document.body.classList.toggle("couleurs",o); if(!o && P.classList.contains("regl")) reglages(false); ranger(); if(o && pays()) redessiner(); }
  new MutationObserver(()=>{ const o=!P.classList.contains("hidden"); if(o!==document.body.classList.contains("couleurs")) sync(); }).observe(P,{attributes:true,attributeFilter:["class"]});
  let t=0; addEventListener("resize",()=>{ clearTimeout(t); t=setTimeout(()=>{ if(!P.classList.contains("hidden")){ ranger(); redessiner(); } },90); }); sync();
  return {manche, vue:()=>vue, reglages};
})();
