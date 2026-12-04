# v1594 — « Étude modale beaucoup plus claire » (Jérémy, 04/12) : un parcours en 4 étapes à la place des 5 onglets.
# 1 Choisis la tonique et deux modes (une seule chaîne, ✨ Voisin) · 2 Écoute-les sur le drone · 3 Vois la note qui change
# (curseur du passage, ‹ › entre les passages quand la chaîne a 3 modes ou plus) · 4 Improvise dessus (Accompagnement).
# Le reste (accords, arpèges, 3nps…, études, quiz, son, chercher) passe dans « Pour aller plus loin », une section à la fois.
# Méthode : les cartes ne refont rien, elles pilotent les commandes existantes (sélecteurs, curseurs, boutons) ; le manche
# reste le même, seule la couleur des notes « seulement dans le 1er mode » passe en gris plein dans le parcours.
# Usage : python3 patch1594.py entree.html sortie.html "v1594 · 04/12"
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n,cnt=1,edit_old=None):
    global t
    assert t.count(o)==cnt,(o[:90],t.count(o)); E.append({'old_text':edit_old or o,'new_text':n if not edit_old else n}); t=t.replace(o,n)
VERSION=sys.argv[3]

# 1) Manche : dans le parcours, la note qui n'existe que dans le 1er mode est grise et pleine (légende : « … seulement »)
rep('fill="#4d82e8"; stroke="#8a8f9c"; strokeW=2.5; dash="4,3";',
    'fill=(window._epGris&&window._epGris())?"#7a7f90":"#4d82e8"; stroke="#8a8f9c"; strokeW=2.5; dash=(window._epGris&&window._epGris())?"":"4,3";')

CSS=r'''<style>/* v1594 — parcours de l'Étude modale */
#etudeParcours{display:none;}
body.etude-parcours #etudeParcours{display:block;}
body.etude-parcours .acc[data-tab]{display:none !important;}
body.etude-parcours #tabBar, body.etude-sousvue #tabBar{display:none !important;}
body.etude-parcours #boardScaleNow, body.etude-parcours #boardMorphProg, body.etude-parcours .legend,
body.etude-parcours #playScaleBtn, body.etude-parcours #chainScaleBtn, body.etude-parcours #morphIsolateBtn,
body.etude-parcours #boardArpBtn, body.etude-parcours #aideBoutons .aide-etude{display:none !important;}
body.etude-parcours, body.etude-sousvue{padding-bottom:90px;}
#epLegende{display:none;gap:12px;font-size:.72rem;color:var(--text-dim,#9aa);padding:6px 6px 2px;flex-wrap:wrap;}
body.etude-parcours #epLegende{display:flex;}
#epLegende i{display:inline-block;width:11px;height:11px;border-radius:50%;vertical-align:-1px;margin-right:4px;}
.ep-intro{font-size:.9rem;color:var(--text-dim,#aab);margin:10px 4px 8px;}
.ep-rail{display:flex;gap:6px;margin:0 0 4px;}
.ep-rail button{flex:1;background:#151826;color:#aab;border:1px solid #262b40;border-radius:10px;padding:6px 2px;font-size:.7rem;line-height:1.2;}
.ep-rail button b{display:block;font-size:.95rem;color:#e8eef8;}
.ep-carte{margin:12px 0;background:#1a1d29;border:1px solid #2a2f45;border-radius:16px;padding:14px;scroll-margin-top:12px;}
.ep-titre{font-size:1rem;font-weight:700;display:flex;align-items:center;color:#e8eef8;}
.ep-num{display:inline-flex;flex:0 0 auto;width:24px;height:24px;border-radius:50%;background:#1e3a8a;color:#fff;align-items:center;justify-content:center;font-weight:700;font-size:.8rem;margin-right:8px;}
.ep-sous{font-size:.8rem;color:#9aa3b5;margin:6px 0 10px;line-height:1.4;}
.ep-ligne{display:flex;gap:8px;align-items:center;flex-wrap:wrap;}
.ep-ligne .pill-btn{margin:0;white-space:nowrap;}
.ep-tonique{font-size:1.4rem;font-weight:800;min-width:64px;}
.ep-notes{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;margin-top:10px;}
.ep-notes[hidden]{display:none;}
.ep-notes button{padding:9px 0;border-radius:10px;background:#11131c;border:1px solid #333a55;color:#e8eef8;font-size:.9rem;}
.ep-notes button.sel{border-color:#f5c518;color:#f5c518;}
.ep-chaine{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-top:12px;}
.ep-mode{position:relative;display:inline-flex;align-items:center;border-radius:20px;padding:0 4px 0 0;border:1px solid #333a55;background:#11131c;}
.ep-mode.a{background:#1e3a8a;border-color:#3d63d4;}
.ep-mode.b{background:#6b3a12;border-color:#c2681e;}
.ep-mode .ep-nom{color:#fff;font-size:.9rem;padding:8px 6px 8px 14px;pointer-events:none;}
.ep-mode select{position:absolute;left:0;top:0;bottom:0;right:28px;width:calc(100% - 28px);opacity:0;font-size:16px;}
.ep-mode:not(:has(.ep-x)) select{right:0;width:100%;}
.ep-mode .ep-x{color:#cfd6e6;padding:4px 8px;font-size:.95rem;cursor:pointer;}
.ep-fleche{color:#667;}
.ep-plus{border:1px dashed #556;border-radius:20px;padding:7px 12px;color:#aab;background:none;font-size:.85rem;}
.ep-msg{font-size:.78rem;color:#f5c518;margin-top:8px;min-height:1em;}
.ep-curseur{display:flex;align-items:center;gap:8px;font-size:.75rem;color:#aab;margin-top:12px;}
.ep-curseur input{flex:1;}
.ep-curseur span{max-width:30%;}
.ep-change{background:#2a2410;border:1px solid #6b5a1a;border-radius:12px;padding:10px;font-size:.9rem;margin-bottom:6px;line-height:1.45;color:#eee;}
.ep-change .o{color:#ff9a3c;font-weight:700;}
.ep-change .g{color:#9a9fb0;text-decoration:line-through;}
.ep-change .ep-oreille{display:block;font-size:.78rem;color:#cbbf95;margin-top:3px;}
.ep-passage{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:10px;font-size:.82rem;color:#cfd6e6;}
.ep-passage button{min-width:44px;}
.ep-loin h4{margin:18px 4px 8px;font-size:.82rem;color:#99a;font-weight:600;}
.ep-loin button{display:flex;justify-content:space-between;width:100%;background:#12141d;border:1px solid #1f2333;border-radius:12px;padding:12px 14px;margin-bottom:6px;font-size:.92rem;color:#e8eef8;text-align:left;}
.ep-loin button span{color:#667;}
#etudeRetour{display:none;position:fixed;left:max(10px,env(safe-area-inset-left,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:960;
 background:#2847b8;color:#fff;border:none;border-radius:22px;padding:11px 16px;font-size:.9rem;font-weight:600;box-shadow:0 3px 14px rgba(0,0,0,.6);}
body.etude-sousvue #etudeRetour{display:block;}
</style>
'''

JS=r'''<script>/* v1594 — ÉTUDE MODALE EN PARCOURS (Jérémy, 04/12).
   Les cartes pilotent les commandes existantes : chaîne de modes (appState.chain), curseur de morphing (#morphSlider),
   drone, ▶ des deux modes, arpège morphé, accompagnement, tempo. Rien n'est recalculé à part le texte « ce qui change ». */
(function(){
const $=id=>document.getElementById(id);
const FR=n=>(typeof _noteFr==="function")?_noteFr(n):n;
function enParcours(){ return document.body.classList.contains("etude-parcours"); }
window._epGris=enParcours;
function declenche(id,ev){ const e=$(id); if(e) e.dispatchEvent(new Event(ev||"input",{bubbles:true})); }
function clic(id){ const e=$(id); if(e) e.click(); }
const rootOf=ref=>(ref && ref.root) ? ref.root : appState.root;
const nomMode=ref=>modeOf(ref).name;

/* ── ce qui change entre deux modes : notes, degrés, et ce que l'oreille entend ── */
const OREILLE={
 "5>6":"Le 4 se lève : la note qui pesait s'ouvre, ça flotte (couleur lydienne).",
 "6>5":"Le #4 redescend sur le 4 : ça se pose, plus terrien.",
 "10>11":"La septième monte : elle tire vers la tonique, plus lumineux et plus tendu.",
 "11>10":"La septième descend : l'attirance vers la tonique disparaît, plus ouvert, plus rock.",
 "4>3":"La tierce descend : l'accord de base devient mineur, tout s'assombrit.",
 "3>4":"La tierce monte : l'accord de base devient majeur, la lumière revient.",
 "9>8":"La sixte descend : une ombre plus lourde, plus dramatique.",
 "8>9":"La sixte monte : plus clair, plus doux (couleur dorienne).",
 "2>1":"La seconde se colle à la tonique : sombre, presque espagnol (couleur phrygienne).",
 "1>2":"La b2 remonte : la tension collée à la tonique se relâche.",
 "7>6":"La quinte descend : l'assise se dérobe, tout devient instable.",
 "6>7":"La quinte redevient juste : le sol est de nouveau stable.",
 "7>8":"La quinte monte : couleur augmentée, suspendue, un peu irréelle.",
 "8>7":"La #5 redescend : la quinte juste stabilise tout."
};
function ceQuiChange(a,b){
 const ma=modeOf(a), mb=modeOf(b), ra=NOTES.indexOf(rootOf(a)), rb=NOTES.indexOf(rootOf(b));
 const pa=new Map(ma.formula.map((s,i)=>[(ra+s)%12,i])), pb=new Map(mb.formula.map((s,i)=>[(rb+s)%12,i]));
 const part=[...pa.keys()].filter(x=>!pb.has(x)), arrive=[...pb.keys()].filter(x=>!pa.has(x));
 const nomA=pc=>FR(_spellPc(pc,rootOf(a),ma.formula)), nomB=pc=>FR(_spellPc(pc,rootOf(b),mb.formula));
 const degA=pc=>ma.intervals[pa.get(pc)], degB=pc=>mb.intervals[pb.get(pc)];
 const paires=[], restA=part.slice(), restB=arrive.slice();
 restA.slice().forEach(x=>{ const j=restB.findIndex(y=>Math.min((x-y+12)%12,(y-x+12)%12)===1); if(j>=0){ paires.push([x,restB[j]]); restB.splice(j,1); restA.splice(restA.indexOf(x),1); } });
 let h="";
 const n=Math.max(part.length,arrive.length);
 if(ra!==rb) h+=`La tonique passe de <b>${FR(rootOf(a))}</b> à <b>${FR(rootOf(b))}</b>.<br>`;
 if(!n){ h+= ra!==rb ? "Les notes sont exactement les mêmes : seul le centre change, c'est ton oreille qui se déplace."
                     : "Les deux modes ont exactement les mêmes notes. Change le 2e mode, ou touche ✨ Voisin."; return h; }
 h+= n===1 ? "Une seule note bouge : " : `${n} notes bougent :<br>`;
 const lignes=paires.map(([x,y])=>{
   const sa=(x-ra+12)%12, sb=(y-ra+12)%12, cle=sa+">"+sb;
   const sens=((y-x+12)%12)===1?"monte":"descend";
   const or=(ra===rb && OREILLE[cle]) ? OREILLE[cle] : `Le ${degA(x)} ${sens} d'un demi-ton et devient ${degB(y)}.`;
   return `<span class="g">${nomA(x)} (${degA(x)})</span> → <span class="o">${nomB(y)} (${degB(y)})</span><span class="ep-oreille">${or}</span>`;
 });
 restA.forEach(x=>lignes.push(`<span class="g">${nomA(x)} (${degA(x)})</span> disparaît`));
 restB.forEach(y=>lignes.push(`<span class="o">${nomB(y)} (${degB(y)})</span> apparaît`));
 return h+lignes.join("<br>");
}

/* ── ✨ Voisin : un mode de même tonique qui ne change qu'une note par rapport au 1er mode du passage ── */
let _voisinTour=0;
function voisins(ref){
 const f=new Set(modeOf(ref).formula), out=[];
 for(const k in SCALES) SCALES[k].modes.forEach((m,i)=>{
   if(m.formula.length!==f.size) return;
   const g=new Set(m.formula); let diff=0; g.forEach(x=>{ if(!f.has(x)) diff++; });
   if(diff===1) out.push({family:k, idx:i});
 });
 return out;
}
function proposerVoisin(){
 const st=appState.chainStep, a=appState.chain[st], b=appState.chain[st+1];
 const v=voisins(a).filter(r=>!(r.family===b.family && r.idx===b.idx));
 if(!v.length){ msg("Pas de voisin à une note pour "+nomMode(a)+"."); return; }
 const r=v[_voisinTour++ % v.length];
 appState.chain[st+1]={family:r.family, idx:r.idx, ...(a.root?{root:a.root}:{})};
 onChainChanged({resetMorph:false});
 versPassage(st,0);
 rendre();
 msg("✨ "+nomMode(appState.chain[st+1])+" : une seule note change. Touche encore pour un autre voisin.");
}
function msg(s){ const m=$("epMsg"); if(m) m.textContent=s||""; }

/* ── le curseur et les passages (chaîne de 3 modes ou plus) ── */
function segs(){ return Math.max(1, appState.chain.length-1); }
function versPassage(step, local){
 const s=segs(); step=Math.max(0,Math.min(s-1,step));
 local=Math.max(0,Math.min(step<s-1?99:100,local));
 const g=(step+local/100)/s*100;
 const ms=$("morphSlider"); if(!ms) return;
 if(step!==appState.chainStep){ appState.chainStep=step; syncSegmentFromChain(); }
 ms.value=g; declenche("morphSlider");
}
let _anim=null;
function animerPassage(){
 if(_anim){ cancelAnimationFrame(_anim); _anim=null; }
 const st=appState.chainStep, depart=appState.morphProgress, but=depart>=50?0:100;
 const t0=performance.now(), duree=1600;
 const pas=now=>{ const k=Math.min(1,(now-t0)/duree), v=depart+(but-depart)*k; versPassage(st,v); _anim = k<1 ? requestAnimationFrame(pas) : null; };
 _anim=requestAnimationFrame(pas);
}

/* ── construction ── */
function bouton(txt,cls,fn,id){ const b=document.createElement("button"); b.type="button"; b.className="pill-btn"+(cls?" "+cls:""); b.innerHTML=txt; if(id) b.id=id; b.addEventListener("click",fn); return b; }
let _notesOuvertes=false;
function construire(){
 if($("etudeParcours")) return;
 const leg=document.createElement("div"); leg.id="epLegende"; leg.setAttribute("data-nofr","");
 const lb=document.querySelector("#neckHead .legend"); if(lb && lb.parentNode) lb.parentNode.insertBefore(leg, lb);
 const box=document.createElement("div"); box.id="etudeParcours"; box.setAttribute("data-nofr","");
 box.innerHTML=`
 <div class="ep-intro">Entends et vois ce qui change d'un mode à l'autre, en 4 étapes.</div>
 <div class="ep-rail" id="epRail"></div>
 <section class="ep-carte" id="epC1"><div class="ep-titre"><span class="ep-num">1</span>Choisis la tonique et deux modes</div>
  <div class="ep-sous">Commence par deux modes voisins : une seule note change, c'est là qu'on l'entend le mieux.</div>
  <div class="ep-ligne" id="epTon"></div><div class="ep-notes" id="epNotes" hidden></div>
  <div class="ep-chaine" id="epChaine"></div>
  <div class="ep-ligne" style="margin-top:10px" id="epVoisinL"></div>
  <div class="ep-msg" id="epMsg"></div>
  <div class="ep-sous" style="margin:6px 0 0">Touche un mode pour le changer. Tu peux en enchaîner plus de deux avec « + mode ».</div></section>
 <section class="ep-carte" id="epC2"><div class="ep-titre"><span class="ep-num">2</span>Écoute-les sur le drone</div>
  <div class="ep-sous" id="epS2"></div>
  <div class="ep-ligne" id="epEcoute"></div>
  <div class="ep-curseur">Volume du drone<input type="range" id="epDroneVol" min="0" max="0.3" step="0.01"></div></section>
 <section class="ep-carte" id="epC3"><div class="ep-titre"><span class="ep-num">3</span>Vois la note qui change</div>
  <div class="ep-passage" id="epPassage"></div>
  <div class="ep-change" id="epChange"></div>
  <div class="ep-sous" style="margin:4px 0 0">Bouge le curseur : le manche passe d'un mode à l'autre.</div>
  <div class="ep-curseur" style="margin-top:6px"><span id="epCurA"></span><input type="range" id="epCurseur" min="0" max="100" step="1"><span id="epCurB"></span></div>
  <div class="ep-ligne" style="margin-top:12px" id="epVoir"></div></section>
 <section class="ep-carte" id="epC4"><div class="ep-titre"><span class="ep-num">4</span>Improvise dessus</div>
  <div class="ep-sous">L'accompagnement joue tes modes l'un après l'autre. Vise la note orange quand le mode change.</div>
  <div class="ep-ligne" id="epJouer"></div>
  <div class="ep-curseur">Tempo<input type="range" id="epTempo" min="50" max="200"><span id="epTempoVal"></span></div></section>
 <div class="ep-loin"><h4>Pour aller plus loin</h4><div id="epLoin"></div></div>`;
 const ancre=$("accBoard"); ancre.parentNode.insertBefore(box, ancre);

 [["1","Modes","epC1"],["2","Écouter","epC2"],["3","Ce qui change","epC3"],["4","Jouer","epC4"]].forEach(([n,l,c])=>{
   const b=document.createElement("button"); b.type="button"; b.innerHTML=`<b>${n}</b>${l}`;
   b.addEventListener("click",()=>$(c).scrollIntoView({behavior:"smooth",block:"start"})); $("epRail").appendChild(b); });

 const ton=$("epTon");
 ton.appendChild(bouton("","ep-tonique",()=>{ _notesOuvertes=!_notesOuvertes; rendre(); },"epTonique"));
 ton.appendChild(bouton("♭","",()=>clic("transDownBtn")));
 ton.appendChild(bouton("♯","",()=>clic("transUpBtn")));
 const ins=document.createElement("select"); ins.id="epInstru"; ins.style.marginLeft="auto";
 [["guitar6","Guitare 6"],["guitar7","Guitare 7"],["bass4","Basse 4"]].forEach(([v,l])=>ins.appendChild(new Option(l,v)));
 ins.addEventListener("change",()=>{ const s=$("instrumentSelect"); s.value=ins.value; declenche("instrumentSelect","change"); });
 ton.appendChild(ins);
 NOTES.forEach(n=>{ const b=document.createElement("button"); b.type="button"; b.textContent=FR(n); b.dataset.n=n;
   b.addEventListener("click",()=>{ const d=NOTES.indexOf(n)-NOTES.indexOf(appState.root); if(d) transposeAll(d); _notesOuvertes=false; rendre(); });
   $("epNotes").appendChild(b); });
 $("epVoisinL").appendChild(bouton("✨ Voisin","",proposerVoisin,"epVoisin"));

 const ec=$("epEcoute");
 ec.appendChild(bouton("","primary",()=>{ toggleDrone(); rendreEtat(); },"epDrone"));
 ec.appendChild(bouton("","",()=>clic("playSourceBtn"),"epJoueA"));
 ec.appendChild(bouton("","",()=>clic("playTargetBtn"),"epJoueB"));
 ec.appendChild(bouton("⏯ L'un puis l'autre","",()=>clic("chainScaleBtn")));
 const dv=$("epDroneVol"); dv.addEventListener("input",()=>{ $("droneVol").value=dv.value; declenche("droneVol"); });

 $("epCurseur").addEventListener("input",e=>{ if(_anim){ cancelAnimationFrame(_anim); _anim=null; } versPassage(appState.chainStep, parseInt(e.target.value)); });
 const vo=$("epVoir");
 vo.appendChild(bouton("","primary",animerPassage,"epAnimer"));
 vo.appendChild(bouton("🔍 Seulement ce qui change","",()=>{ clic("morphIsolateBtn"); rendreEtat(); },"epIsoler"));
 vo.appendChild(bouton("","",()=>{ clic("arpMorphBtn"); setTimeout(rendreEtat,50); },"epArp"));

 const jo=$("epJouer");
 const acc=bouton("","primary",()=>{ clic("backingBtn"); setTimeout(rendreEtat,50); },"epBacking"); acc.style.flex="1"; jo.appendChild(acc);
 jo.appendChild(bouton("⛶ Plein écran","",()=>clic("perfBtn")));
 const tp=$("epTempo"); tp.addEventListener("input",()=>{ $("tempoSlider").value=tp.value; declenche("tempoSlider"); rendreEtat(); });

 const LOIN=[["🎹 Accords du mode","manche",["accChords"]],["🎯 Arpèges","manche",["accArpeges"]],
   ["🏃 3nps, sweep, skip, penta…","entrainement",["accNps"]],["🎓 Études de guitaristes","entrainement",["accStudies"]],
   ["❓ Quiz et 🧠 mémoire d'oreille","entrainement",["accQuiz","accMemOreille"]],
   ["🥁 Son de l'accompagnement (batterie, guitare)","rythme",["accDrums","accGuitar"]],["🔍 Chercher une gamme ou un accord","finders",["accFinders"]]];
 LOIN.forEach(([l,tab,ids])=>{ const b=document.createElement("button"); b.type="button"; b.innerHTML=`${l}<span>›</span>`;
   b.addEventListener("click",()=>sousVue(tab,ids)); $("epLoin").appendChild(b); });

 const r=document.createElement("button"); r.id="etudeRetour"; r.type="button"; r.textContent="← Parcours";
 r.addEventListener("click",entrer); document.body.appendChild(r);
}

/* ── rendu ── */
let _sig="";
function rendre(){
 if(!$("etudeParcours")) return;
 const c=appState.chain, st=appState.chainStep, a=c[st], b=c[st+1];
 $("epTonique").textContent=FR(_effRootName());
 const pn=$("epNotes"); pn.hidden=!_notesOuvertes;
 pn.querySelectorAll("button").forEach(x=>x.classList.toggle("sel",x.dataset.n===appState.root));
 $("epInstru").value=appState.instrument;
 const ch=$("epChaine"); ch.innerHTML="";
 c.forEach((ref,i)=>{
   if(i>0){ const f=document.createElement("span"); f.className="ep-fleche"; f.textContent="→"; ch.appendChild(f); }
   const w=document.createElement("span"); w.className="ep-mode"+(i===st?" a":i===st+1?" b":"");
   const s=document.createElement("select"); s.setAttribute("aria-label","Mode "+(i+1));
   for(const k in SCALES){ const og=document.createElement("optgroup"); og.label=SCALES[k].name;
     SCALES[k].modes.forEach((m,j)=>og.appendChild(new Option(m.name,k+":"+j))); s.appendChild(og); }
   s.value=refVal(ref);
   s.addEventListener("change",()=>{ const old=appState.chain[i]; appState.chain[i]={...parseRef(s.value),...(old.root?{root:old.root}:{})}; msg(""); onChainChanged(); rendre(); });
   const nm=document.createElement("span"); nm.className="ep-nom"; nm.textContent=nomMode(ref)+" ▾"; w.append(nm,s);
   if(ref.root && ref.root!==appState.root){ const t=document.createElement("span"); t.style.cssText="font-size:.75rem;color:#cfd6e6;margin-right:4px"; t.textContent="("+FR(ref.root)+")"; w.appendChild(t); }
   if(c.length>2){ const x=document.createElement("span"); x.className="ep-x"; x.textContent="×"; x.setAttribute("role","button"); x.setAttribute("aria-label","Retirer ce mode");
     x.addEventListener("click",()=>{ removeChainMode(i); rendre(); }); w.appendChild(x); }
   ch.appendChild(w);
 });
 const plus=document.createElement("button"); plus.type="button"; plus.className="ep-plus"; plus.textContent="+ mode";
 plus.addEventListener("click",()=>{ addChainMode(); rendre(); }); ch.appendChild(plus);

 $("epS2").textContent=`Le drone tient ${FR(rootOf(a))} en dessous : chaque mode prend sa couleur par rapport à lui.`;
 $("epJoueA").textContent="▶ "+nomMode(a); $("epJoueB").textContent="▶ "+nomMode(b);

 const s=segs(), pas=$("epPassage");
 if(s>1){
   pas.innerHTML=""; pas.style.display="";
   const g=bouton("‹","",()=>{ versPassage(appState.chainStep-1,0); rendre(); }); g.disabled=st===0;
   const d=bouton("›","",()=>{ versPassage(appState.chainStep+1,0); rendre(); }); d.disabled=st>=s-1;
   const t=document.createElement("span"); t.style.textAlign="center"; t.innerHTML=`Passage ${st+1}/${s}<br><b>${nomMode(a)} → ${nomMode(b)}</b>`;
   pas.append(g,t,d);
 } else pas.style.display="none";
 $("epChange").innerHTML=ceQuiChange(a,b);
 $("epCurA").textContent=nomMode(a); $("epCurB").textContent=nomMode(b);
 $("epLegende").innerHTML=`<span><i style="background:#4d82e8"></i>Dans les deux modes</span><span><i style="background:#7a7f90"></i>${nomMode(a)} seulement</span><span><i style="background:#f0851f"></i>${nomMode(b)} seulement</span>`;
 rendreEtat();
}
function rendreEtat(){
 if(!$("etudeParcours")) return;
 const d=$("epDrone"); d.innerHTML=isDronePlaying?"❚❚ Drone : oui":"▶ Drone : non"; d.classList.toggle("primary",!isDronePlaying);
 $("epDroneVol").value=$("droneVol").value;
 $("epCurseur").value=Math.round(appState.morphProgress);
 $("epAnimer").textContent = appState.morphProgress>=50 ? "◀ Revenir au 1er mode" : "▶ Animer le passage";
 const iso=$("morphIsolateBtn"); $("epIsoler").classList.toggle("primary", !!iso && iso.getAttribute("aria-pressed")==="true");
 $("epArp").textContent = (typeof arpMorphOn!=="undefined" && arpMorphOn) ? "■ Arrêter l'arpège" : "▶ Arpège qui glisse";
 $("epBacking").textContent = backingOn ? "■ Arrêter l'accompagnement" : "▶ Accompagnement";
 $("epTempo").value=$("tempoSlider").value; $("epTempoVal").textContent=$("tempoSlider").value+" bpm";
}
/* la chaîne peut changer ailleurs (accompagnement, études, transposition) : on suit */
setInterval(()=>{
 if(!enParcours()) return;
 const sig=JSON.stringify([appState.chain,appState.chainStep,appState.root,appState.instrument]);
 if(sig!==_sig){ _sig=sig; if(!document.activeElement || document.activeElement.tagName!=="SELECT") rendre(); }
 else rendreEtat();
},300);

/* ── entrer, sous-vues, sortir ── */
function entrer(){
 construire();
 document.body.classList.remove("etude-sousvue");
 document.body.classList.add("etude-parcours");
 if(window._showTab) window._showTab("manche");
 document.querySelectorAll(".acc[data-tab]").forEach(a=>a.classList.remove("tab-hidden","tab-active"));
 _sig=""; rendre(); renderFretboard(); window.scrollTo(0,0);
}
function sousVue(tab,ids){
 document.body.classList.remove("etude-parcours");
 document.body.classList.add("etude-sousvue");
 if(window._showTab) window._showTab(tab);
 if(ids) document.querySelectorAll('.acc[data-tab="'+tab+'"]').forEach(a=>{
   const garde=ids.includes(a.id); a.classList.toggle("tab-hidden",!garde); a.classList.toggle("tab-active",garde); if(garde && a.id!=="accBoard") a.open=true; });
 renderFretboard();
}
function sortir(){
 document.body.classList.remove("etude-parcours","etude-sousvue");
 if(_anim){ cancelAnimationFrame(_anim); _anim=null; }
}
window._etudeParcours={entrer,sortir,ceQuiChange,voisins,versPassage};
const _orig=window.applyHomeChoice;
window.applyHomeChoice=function(mode){
 sortir();
 const r=_orig.apply(this,arguments);
 if(mode==="study") entrer();
 return r;
};
/* raccourcis de l'accueil (Paires, Finders…) et onglets : ils ouvrent un onglet entier, en sous-vue */
document.addEventListener("click",e=>{
 const t=e.target && e.target.closest ? e.target.closest("#tabBar .tab-btn") : null;
 if(t && enParcours()){ document.body.classList.remove("etude-parcours"); document.body.classList.add("etude-sousvue"); }
},true);
document.addEventListener("click",e=>{
 if(e.target && e.target.closest && (e.target.closest("#homeBtn") || e.target.closest("#homeCards .home-card"))) sortir();
},true);
})();
</script>
'''
# 1b) correctif v1593 : une <option> sans attribut value prend son texte pour valeur ; traduit (« E » → « Mi »), elle
#     ne valait plus « E » et les listes de notes (tonique de l'entraînement 3nps, …) donnaient une mauvaise note.
rep('const f=traduire(v); if(f!==v) n.nodeValue=f;',
    'const f=traduire(v); if(f!==v){ if(el.tagName==="OPTION" && !el.hasAttribute("value")) el.setAttribute("value", el.textContent); n.nodeValue=f; }')
# 2) le parcours, juste avant la fin du document (ancre différente dans l'artefact : deux </body>)
i=t.rfind('</body>'); assert i>0
t=t[:i]+CSS+JS+t[i:]
E.append({'old_text':'</body>\n</html>\n\n</body></html>','new_text':CSS+JS+'</body>\n</html>\n\n</body></html>'})
# 3) badge
m=re.search(r'(id="versionBadge"[^>]*>)v\d+ · \d\d/\d\d<',t); assert m
rep(m.group(0), m.group(1)+VERSION+'<')
open(sys.argv[2],'w',encoding='utf-8').write(t)
json.dump(E,open('/home/claude/w/edits1594.json','w'),ensure_ascii=False); print("ok",len(E))
