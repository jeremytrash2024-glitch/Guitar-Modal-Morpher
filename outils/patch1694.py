#!/usr/bin/env python3
"""v1694 — carte « Rafales » (S'entraîner), d'après Chris Brooks (choix de Jérémy : carte d'abord, puis l'interrupteur sur les grilles ;
la rafale s'allonge à vitesse fixe, 3 → 5 → 7 notes + une note d'arrivée, une mesure de silence ; 3 notes par corde)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1693 · 16/12</div>', '>v1694 · 16/12</div>')
rep('''        <button class="home-card" id="homeVoiceLeading">''', '''        <button class="home-card" id="homeRafales" type="button">
            <span class="hc-emoji">⚡</span>
            <span class="hc-title">Rafales</span>
            <span class="hc-desc">La vitesse à la Chris Brooks : un petit morceau du mode à pleine vitesse, une note longue, un silence. La rafale s'allonge, la vitesse reste.</span>
        </button>
        <button class="home-card" id="homeVoiceLeading">''')
rep('["S\'entraîner",["homePaires","homeTete","homeSolfege"]]', '["S\'entraîner",["homePaires","homeTete","homeRafales","homeSolfege"]]')
CSS = r'''<style>/* v1694 — Rafales (Chris Brooks) */
#rfPanel{width:100%;max-width:460px;box-sizing:border-box;padding:4px 0 96px;display:flex;flex-direction:column;gap:12px;text-align:left;}
#rfPanel.hidden{display:none;}
#rfPanel h1{margin:0;font-size:1.3rem;color:#fff;text-align:center;}
#rfPanel .rf-p{margin:0;font-size:.88rem;line-height:1.45;color:#c9cdd6;}
#rfPanel .rf-dim{color:#9aa0ab;font-size:.8rem;}
#rfPanel .rf-ligne{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center;}
#rfPanel select{min-height:44px;background:var(--ctrl-bg);color:var(--text);border:1px solid #3a4052;border-radius:10px;padding:0 8px;font-size:.95rem;}
#rfPanel .rf-choix{min-height:40px;background:#151826;color:#c9cdd6;border:1px solid #2c3247;border-radius:10px;padding:6px 10px;font-size:.82rem;}
#rfPanel .rf-choix.on{background:#2a3350;color:#fff;border-color:#6b7cff;}
#rfPanel .rf-fl{min-width:44px;min-height:44px;font-size:1.3rem;background:#151826;color:#f5c518;border:1px solid #3a4052;border-radius:10px;}
#rfManche{background:#000;border-radius:12px;padding:6px 2px;overflow-x:auto;}
#rfManche svg{display:block;margin:0 auto;}
#rfManche .rf-pt{transition:stroke .05s;}
#rfManche .rf-pt.rf-joue{stroke:#fff;stroke-width:3.5;}
#rfRafale{font-size:.95rem;color:#e8eef8;text-align:center;line-height:1.5;}
#rfRafale b{color:#6fb3ff;}
#rfRafale .rf-arr{color:#f5c518;font-weight:800;}
#rfGo.on{background:#2f7df6;color:#fff;}
</style>
'''
JS = r'''<script>/* v1694 — « Rafales » : la vitesse à la Chris Brooks. Un morceau court du mode (3 notes par corde) à pleine vitesse, une note d'arrivée tenue, une mesure de silence.
   Paliers : 3, 5, 7 notes + l'arrivée ; la vitesse ne change pas d'un palier à l'autre. */
(function(){
const $=id=>document.getElementById(id);
const OUV=[40,45,50,55,59,64];
const NOMS=["Do","Do#","Ré","Mi♭","Mi","Fa","Fa#","Sol","La♭","La","Si♭","Si"];
const CORDE=["Mi grave","La","Ré","Sol","Si","Mi aigu"];
const MAJ=[0,2,4,5,7,9,11];
const MODES=["ionien","dorien","phrygien","lydien","mixolydien","éolien","locrien"];
const PALIERS=[3,5,7];
const RF={ton:"A", mode:1, corde:1, pos:0, palier:1, tempo:80, sens:1, clic:true};
try{ Object.assign(RF, JSON.parse(localStorage.getItem("gmmRF")||"{}")); }catch(e){}
const sauver=()=>{ try{ localStorage.setItem("gmmRF", JSON.stringify(RF)); }catch(e){} };
function modeIv(m){ return MAJ.map((x,k)=>((MAJ[(m+k)%7]-MAJ[m])%12+12)%12); }
function degNom(iv, m){ return {0:"1",1:"b2",2:"2",3:"b3",4:"3",5:"4",6:(m===3?"#4":"b5"),7:"5",8:"b6",9:"6",10:"b7",11:"7"}[iv]; }
/* 9 notes du mode, 3 par corde, sur 3 cordes voisines ; départ sur le degré « pos », case 1 à 12 de la corde du bas (jamais à vide) */
function bloc(o){
 o=Object.assign({}, RF, o||{});
 const tonPc=NOTES.indexOf(o.ton), iv=modeIv(o.mode), s=Math.max(0,Math.min(3,o.corde));
 const pc0=(tonPc+iv[o.pos])%12; let f=((pc0-OUV[s])%12+12)%12; if(f===0) f=12;
 const out=[]; let midi=OUV[s]+f, k=o.pos;
 for(let i=0;i<9;i++){
   const c=s+Math.floor(i/3);
   out.push({midi, corde:c, fret:midi-OUV[c], deg:k, iv:iv[k], nom:NOMS[midi%12], lab:degNom(iv[k], o.mode)});
   const nk=(k+1)%7; midi+=((iv[nk]-iv[k])%12+12)%12 || 12; k=nk;
 }
 return out;
}
/* la rafale du palier : n notes rapides + l'arrivée */
function rafale(o){
 o=Object.assign({}, RF, o||{});
 const B=bloc(o), n=PALIERS[o.palier-1]||3;
 return o.sens>0 ? B.slice(0,n+1) : B.slice(9-(n+1)).reverse();
}
/* le calendrier d'un cycle : mesure 1 = rafale (double-croches) + arrivée tenue jusqu'à la barre, mesure 2 = silence */
function calendrier(o){
 o=Object.assign({}, RF, o||{});
 const R=rafale(o), b=60/o.tempo, dx=b/4, n=R.length-1;
 const notes=R.map((x,i)=>i<n ? {midi:x.midi, t:i*dx, d:dx*1.05, i} : {midi:x.midi, t:n*dx, d:Math.max(dx, 4*b-n*dx)*0.92, i, arrivee:true});
 const clics=[]; if(o.clic) for(let k=0;k<8;k++) clics.push({t:k*b, accent:k===0});
 return {notes, clics, cycle:8*b};
}
function clic(t, accent){
 try{ const ctx=audioCtx, o=ctx.createOscillator(), g=ctx.createGain(); o.type="square"; o.frequency.value=accent?1700:1150;
   g.gain.setValueAtTime(0.0001,t); g.gain.exponentialRampToValueAtTime(accent?0.10:0.05,t+0.002); g.gain.exponentialRampToValueAtTime(0.0001,t+0.04);
   o.connect(g); g.connect(ctx.destination); o.start(t); o.stop(t+0.06); }catch(e){}
}
let jeu=null;
function arreter(){ if(jeu){ jeu.to.forEach(clearTimeout); } jeu=null; const b=$("rfGo"); if(b){ b.classList.remove("on"); b.innerHTML="&#9654; Rafales"; } document.querySelectorAll("#rfManche .rf-joue").forEach(e=>e.classList.remove("rf-joue")); }
function cycle(){
 if(!jeu) return; initAudio();
 const C=calendrier(), t0=audioCtx.currentTime+0.08;
 C.notes.forEach(x=>{ try{ playSoloTouche(x.midi, t0+x.t, x.d, x.arrivee?1:0.9); }catch(e){}
   jeu.to.push(setTimeout(()=>{ document.querySelectorAll("#rfManche .rf-joue").forEach(e=>e.classList.remove("rf-joue")); const p=document.querySelector('#rfManche .rf-pt[data-i="'+x.i+'"]'); if(p) p.classList.add("rf-joue"); }, (0.08+x.t)*1000));
 });
 C.clics.forEach(c=>clic(t0+c.t, c.accent));
 jeu.to.push(setTimeout(()=>document.querySelectorAll("#rfManche .rf-joue").forEach(e=>e.classList.remove("rf-joue")), (0.08+4*60/RF.tempo)*1000));
 jeu.to.push(setTimeout(cycle, C.cycle*1000));
}
function lancer(){ if(jeu){ arreter(); return; } jeu={to:[]}; const b=$("rfGo"); b.classList.add("on"); b.innerHTML="&#9632; Stop"; cycle(); }
function manche(){
 const B=bloc(), R=rafale(), dans=new Set(R.map(x=>x.midi)), ordre=new Map(R.map((x,i)=>[x.midi,i]));
 const fMin=Math.max(1,Math.min(...B.map(x=>x.fret))-1), fMax=Math.max(...B.map(x=>x.fret))+1;
 const W=40, H=24, X0=26, Y0=14, larg=X0+(fMax-fMin+1)*W+10, haut=Y0+5*H+30;
 let g=`<svg xmlns="http://www.w3.org/2000/svg" width="${larg}" height="${haut}" viewBox="0 0 ${larg} ${haut}">`;
 for(let f=fMin; f<=fMax+1; f++){ const x=X0+(f-fMin)*W; g+=`<line x1="${x}" y1="${Y0}" x2="${x}" y2="${Y0+5*H}" stroke="#3a4152" stroke-width="1.5"/>`; }
 for(let f=fMin; f<=fMax; f++){ const x=X0+(f-fMin+0.5)*W; g+=`<text x="${x}" y="${Y0+5*H+20}" fill="#7d8597" font-size="11" text-anchor="middle">${f}</text>`;
   if([3,5,7,9,15,17].includes(f)) g+=`<circle cx="${x}" cy="${Y0+2.5*H}" r="3" fill="#2a2f3d"/>`; if(f===12){ g+=`<circle cx="${x}" cy="${Y0+1.5*H}" r="3" fill="#2a2f3d"/><circle cx="${x}" cy="${Y0+3.5*H}" r="3" fill="#2a2f3d"/>`; } }
 for(let c=0;c<6;c++){ const y=Y0+(5-c)*H; g+=`<line x1="${X0}" y1="${y}" x2="${X0+(fMax-fMin+1)*W}" y2="${y}" stroke="#8a93a6" stroke-width="${1+(5-c)*0.0+(c<3?0.6:0)}"/><text x="${X0-8}" y="${y+4}" fill="#7d8597" font-size="10" text-anchor="end">${CORDE[c].split(" ")[0]}</text>`; }
 B.forEach(x=>{ const cx=X0+(x.fret-fMin+0.5)*W, cy=Y0+(5-x.corde)*H, on=dans.has(x.midi);
   const tonique=x.iv===0, i=on?ordre.get(x.midi):-1;
   g+=`<circle class="rf-pt" data-i="${i}" cx="${cx}" cy="${cy}" r="10.5" fill="${on?"#2f7df6":"#2f7df633"}" stroke="${tonique?"#f5c518":(on?"#2f7df6":"#2f7df655")}" stroke-width="${tonique?3:1.5}"/>`;
   g+=`<text x="${cx}" y="${cy+4}" fill="${on?"#fff":"#9fc3ff88"}" font-size="10.5" font-weight="700" text-anchor="middle" pointer-events="none">${x.lab}</text>`; });
 return g+"</svg>";
}
function rendre(){
 const tonPc=NOTES.indexOf(RF.ton), B=bloc(), R=rafale(), n=R.length-1;
 document.querySelectorAll("#rfModes .rf-choix").forEach(b=>b.classList.toggle("on", +b.dataset.m===RF.mode));
 document.querySelectorAll("#rfCordes .rf-choix").forEach(b=>b.classList.toggle("on", +b.dataset.c===RF.corde));
 document.querySelectorAll("#rfPaliers .rf-choix").forEach(b=>b.classList.toggle("on", +b.dataset.p===RF.palier));
 $("rfPos").textContent="Départ sur le "+degNom(modeIv(RF.mode)[RF.pos], RF.mode)+" · "+NOMS[(tonPc+modeIv(RF.mode)[RF.pos])%12];
 $("rfSens").textContent=RF.sens>0?"↗ Elle monte":"↘ Elle descend";
 $("rfTempo").textContent="♩ "+RF.tempo; $("rfClic").textContent="Clic : "+(RF.clic?"oui":"non");
 $("rfManche").innerHTML=manche();
 const parC=[RF.corde,RF.corde+1,RF.corde+2].map(c=>CORDE[c]+" : "+B.filter(x=>x.corde===c).map(x=>x.fret).join("-")).join(" · ");
 $("rfRafale").innerHTML=`${NOMS[tonPc]} ${MODES[RF.mode]} · <b>${R.slice(0,n).map(x=>x.nom).join(" ")}</b> → <span class="rf-arr">${R[n].nom}</span><br><span class="rf-dim">${parC}</span>`;
}
function construire(){
 if($("rfPanel")) return;
 const p=document.createElement("div"); p.id="rfPanel"; p.className="hidden";
 p.innerHTML=`<h1>⚡ Rafales</h1>
 <p class="rf-p">La méthode de Chris Brooks : on ne monte pas le métronome. On joue un petit morceau du mode <b>à pleine vitesse</b>, on s'arrête sur une note longue, on se tait une mesure. Quand c'est propre, palier suivant : la rafale s'allonge, la vitesse reste.</p>
 <div class="rf-ligne"><label class="rf-dim">Tonique <select id="rfTon"></select></label></div>
 <div class="rf-ligne" id="rfModes"></div>
 <div class="rf-ligne" id="rfCordes"></div>
 <div class="rf-ligne"><button class="rf-fl" id="rfPosM" aria-label="Position précédente">‹</button><span class="rf-dim" id="rfPos"></span><button class="rf-fl" id="rfPosP" aria-label="Position suivante">›</button></div>
 <div id="rfManche"></div>
 <div id="rfRafale"></div>
 <div class="rf-ligne" id="rfPaliers"></div>
 <div class="rf-ligne"><button class="mc-transport" id="rfGo">&#9654; Rafales</button><button class="mc-transport" id="rfSens"></button></div>
 <div class="rf-ligne"><button class="rf-fl" id="rfTm" aria-label="Moins vite">−</button><span class="rf-dim" id="rfTempo"></span><button class="rf-fl" id="rfTp" aria-label="Plus vite">+</button><button class="mc-transport" id="rfClic"></button></div>
 <p class="rf-p rf-dim">Les notes rapides sont des double-croches ; la note d'arrivée (en jaune, sous le manche) tient jusqu'à la barre, puis une mesure de silence. Choisis le tempo où le palier 3 serait juste un peu trop rapide, et ne le change plus : c'est la rafale qui grandit. Pastilles pleines : la rafale ; pâles : le reste des 3 notes par corde ; cerclée d'or : la tonique.</p>
 <button class="back-fab" id="rfBackBtn" aria-label="Retour">&#8592;</button>`;
 const ref=$("emotionsPanel");
 (ref && ref.parentNode ? ref.parentNode : document.body).insertBefore(p, ref ? ref.nextSibling : null);
 const st=$("rfTon"); NOTES.forEach((n,i)=>st.appendChild(new Option(NOMS[i], n))); st.value=RF.ton;
 st.addEventListener("change",()=>{ RF.ton=st.value; sauver(); rendre(); });
 MODES.forEach((m,i)=>{ const b=document.createElement("button"); b.className="rf-choix"; b.dataset.m=i; b.textContent=m; b.addEventListener("click",()=>{ RF.mode=i; sauver(); rendre(); }); $("rfModes").appendChild(b); });
 [0,1,2,3].forEach(c=>{ const b=document.createElement("button"); b.className="rf-choix"; b.dataset.c=c; b.textContent=[CORDE[c],CORDE[c+1],CORDE[c+2]].map(x=>x.split(" ")[0]).join(" · "); b.addEventListener("click",()=>{ RF.corde=c; sauver(); rendre(); }); $("rfCordes").appendChild(b); });
 PALIERS.forEach((n,i)=>{ const b=document.createElement("button"); b.className="rf-choix"; b.dataset.p=i+1; b.textContent="Palier "+(i+1)+" · "+n+" notes"; b.addEventListener("click",()=>{ RF.palier=i+1; sauver(); rendre(); }); $("rfPaliers").appendChild(b); });
 $("rfPosM").addEventListener("click",()=>{ RF.pos=(RF.pos+6)%7; sauver(); rendre(); });
 $("rfPosP").addEventListener("click",()=>{ RF.pos=(RF.pos+1)%7; sauver(); rendre(); });
 $("rfSens").addEventListener("click",()=>{ RF.sens=-RF.sens; sauver(); rendre(); });
 $("rfTm").addEventListener("click",()=>{ RF.tempo=Math.max(40,RF.tempo-4); sauver(); rendre(); });
 $("rfTp").addEventListener("click",()=>{ RF.tempo=Math.min(200,RF.tempo+4); sauver(); rendre(); });
 $("rfClic").addEventListener("click",()=>{ RF.clic=!RF.clic; sauver(); rendre(); });
 $("rfGo").addEventListener("click", lancer);
 $("rfBackBtn").addEventListener("click", fermer);
}
function ouvrir(){
 construire();
 ["pentaMapPanel","modalColorPanel","chordMelodyPanel","voiceLeadingPanel","emotionsPanel","playPanel","tqPanel","ntPanel"].forEach(id=>{ const e=$(id); if(e) e.classList.add("hidden"); });
 $("homeCards").classList.add("hidden"); $("rfPanel").classList.remove("hidden");
 rendre(); scrollTo(0,0); const hs=$("homeScreen"); if(hs) hs.scrollTop=0;
}
function fermer(){ arreter(); $("rfPanel").classList.add("hidden"); $("homeCards").classList.remove("hidden"); }
window._raf={ouvrir, fermer, rendre, etat:RF, bloc, rafale, calendrier, modeIv, PALIERS, arreter};
const brancher=()=>{ const c=$("homeRafales"); if(c && !c.dataset.rf){ c.dataset.rf="1"; c.addEventListener("click", ouvrir); } };
if(document.readyState==="loading") document.addEventListener("DOMContentLoaded", brancher); else brancher();
})();
</script>
'''
rep('<script>/* v1649 — défilement : 0 à chaque écran de l\'accueil', CSS + JS + '<script>/* v1649 — défilement : 0 à chaque écran de l\'accueil')
open(F, 'w', encoding='utf-8').write(s); print('OK v1694')
