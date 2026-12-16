#!/usr/bin/env python3
"""v1679 — nouvelle carte « Chaque note en tête » (principe d'Hristo Vitchev, « Turn every scale note into harmony »).
Un accord immobile ; chaque note de son mode devient la note du haut d'un voicing de cet accord.
Choix de Jérémy (16/12) : une carte d'abord (le toggle sur les grilles modales viendra après) ; m7 dorien, maj7 ionien
et lydien, 7 mixolydien (sus4 sur la 4), m7♭5 locrien ♮2 (9 naturelle) ; une table fixe, transposée.
Table : 5 qualités × 2 jeux de cordes (Ré-Sol-Si-Mi, La-Ré-Sol-Si) × 7 degrés, calculée en Do puis figée
(outils/vitchev-table1679.py) : 4 cordes voisines, écart ≤ 3 cases, pas de corde à vide, notes du mode seulement,
3 et 7 gardées (la 6 remplace la 7 sous une 1 en tête en majeur ; la 4 du ionien se pose sur l'accord du II ;
la 4 du mixolydien donne un sus4 ; la 13 du dorien donne m6 ou m13), ni demi-ton ni ♭9 entre deux voix,
chemin qui bouge le moins d'un degré au suivant. Transposition : un seul décalage pour les 7 accords,
replié d'une octave seulement si un accord sortirait des cases 1 à 17."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
TABLE = open(__file__.replace('patch1679.py','vitchev-table1679.json'), encoding='utf-8').read() if len(sys.argv) < 3 else open(sys.argv[2], encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1678 · 14/12</div>', '>v1679 · 16/12</div>')
rep('''        <button class="home-card" id="homeVoiceLeading">''', '''        <button class="home-card" id="homeTete" type="button">
            <span class="hc-emoji">🪜</span>
            <span class="hc-title">Chaque note en tête</span>
            <span class="hc-desc">Un accord immobile, la gamme passe au-dessus : chaque note du mode devient la note du haut d'un accord. Le principe d'Hristo Vitchev.</span>
        </button>
        <button class="home-card" id="homeVoiceLeading">''')
rep('''["S'entraîner",["homePaires","homeSolfege"]]''', '''["S'entraîner",["homePaires","homeTete","homeSolfege"]]''')
MOD = r'''<style>/* v1679 — Chaque note en tête */
#ntPanel{width:100%;max-width:460px;box-sizing:border-box;padding:4px 0 96px;display:flex;flex-direction:column;gap:12px;text-align:left;}
#ntPanel.hidden{display:none;}
#ntPanel h1{margin:0;font-size:1.3rem;color:#fff;text-align:center;}
#ntPanel .nt-p{margin:0;font-size:.88rem;line-height:1.45;color:#c9cdd6;}
#ntPanel .nt-dim{color:#9aa0ab;font-size:.8rem;}
#ntPanel .nt-ligne{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center;}
#ntPanel select{min-height:44px;background:var(--ctrl-bg);color:var(--text);border:1px solid #3a4052;border-radius:10px;padding:0 8px;font-size:.95rem;}
#ntPanel .nt-choix{min-height:40px;background:#151826;color:#c9cdd6;border:1px solid #2c3247;border-radius:10px;padding:6px 10px;font-size:.82rem;}
#ntPanel .nt-choix.on{background:#2a3350;color:#fff;border-color:#6b7cff;}
#ntSeq{display:grid;grid-template-columns:repeat(auto-fill,minmax(132px,1fr));gap:10px;}
#ntSeq .nt-carte{background:var(--ctrl-bg);border:1px solid var(--panel-line);border-radius:12px;padding:8px 6px;display:flex;flex-direction:column;align-items:center;gap:3px;position:relative;}
#ntSeq .nt-carte.nt-joue{border-color:#ff6fae;box-shadow:0 0 0 2px #ff6fae55;}
#ntSeq .nt-deg{font-size:1.25rem;font-weight:800;color:#ff6fae;line-height:1;}
#ntSeq .nt-deg small{font-size:.7rem;color:#9aa0ab;font-weight:600;}
#ntSeq .nt-nom{font-size:.92rem;font-weight:700;color:#e0b0ff;}
#ntSeq .nt-grille{font-size:.72rem;color:#9aa0ab;font-family:monospace;}
#ntSeq .nt-mot{font-size:.72rem;color:#f5c518;text-align:center;line-height:1.3;}
#ntSeq .nt-couloir{font-size:.68rem;color:#7fd1a8;text-align:center;}
#ntSeq svg{max-width:124px;cursor:pointer;}
</style>
<script>/* v1679 — « Chaque note en tête » : un accord immobile, chaque note du mode devient la note du haut (Hristo Vitchev). */
(function(){
const $=id=>document.getElementById(id);
const OUV=[40,45,50,55,59,64];                       // Mi grave → Mi aigu (guitare, accordage standard)
const NOMS=["Do","Do#","Ré","Mi♭","Mi","Fa","Fa#","Sol","La♭","La","Si♭","Si"];
const T=__TABLE__;                                     // en Do : [cases des 4 cordes, degré en tête (demi-tons), nom]
const CORDES={aigu:[2,3,4,5], milieu:[1,2,3,4]};
const QUAL=[
 {k:"m7",  nom:"m7 · dorien",       base:"m7",  app:"Cm7",  mode:[0,2,3,5,7,9,10], deg:{0:"1",2:"9",3:"b3",5:"11",7:"5",9:"13",10:"b7"}},
 {k:"maj7",nom:"maj7 · ionien",     base:"maj7",app:"Cmaj7",mode:[0,2,4,5,7,9,11], deg:{0:"1",2:"9",4:"3",5:"4",7:"5",9:"6",11:"7"}},
 {k:"lyd", nom:"maj7 · lydien",     base:"maj7",app:"Cmaj7",mode:[0,2,4,6,7,9,11], deg:{0:"1",2:"9",4:"3",6:"#11",7:"5",9:"6",11:"7"}},
 {k:"7",   nom:"7 · mixolydien",    base:"7",   app:"C7",   mode:[0,2,4,5,7,9,10], deg:{0:"1",2:"9",4:"3",5:"4",7:"5",9:"13",10:"b7"}},
 {k:"m7b5",nom:"m7♭5 · locrien ♮2", base:"m7♭5",app:"Cm7b5",mode:[0,2,3,5,6,8,10],deg:{0:"1",2:"9",3:"b3",5:"11",6:"b5",8:"b13",10:"b7"}}];
const MOTS={   // les notes « à manier avec soin », et ce qu'on en fait
 "m7:2":"La 9 remplace la 1.",
 "m7:5":"Sans la 1 : la b3 et la b7 restent sous la 11.",
 "m7:9":"La couleur du dorien. Avec la b3, elle fait le triton de {IV7} : devant {IV7}, elle l'annonce déjà.",
 "maj7:0":"La 7 sous la 1 ferait une ♭9 : on prend la 6.",
 "maj7:5":"La 4 frotte contre la 3 : on la pose sur l'accord du II, sans la 3.",
 "lyd:0":"La 7 sous la 1 ferait une ♭9 : on prend la 6.",
 "lyd:6":"La ♯11 : la couleur du lydien, rien à éviter.",
 "7:5":"La 4 frotte contre la 3 : accord sus4, sans la 3.",
 "m7b5:2":"La 9 naturelle (locrien ♮2), pas la ♭9 qui frotte contre la 1."};
const NT={ton:"C", q:"m7", cordes:"milieu", basse:true, vit:1};
try{ Object.assign(NT, JSON.parse(localStorage.getItem("gmmNT")||"{}")); }catch(e){}
const sauver=()=>{ try{ localStorage.setItem("gmmNT", JSON.stringify(NT)); }catch(e){} };
const qual=()=>QUAL.find(x=>x.k===NT.q)||QUAL[0];
/* un seul décalage pour les 7 accords ; un accord qui sortirait des cases 1-17 est replié d'une octave */
function placer(q, cordes, tonPc){
 const L=T[q+"/"+cordes]; let best=null;
 [tonPc-24,tonPc-12,tonPc,tonPc+12].forEach(s=>{
   let plis=0, tot=0, ok=true; const res=[];
   for(const v of L){ let t0=null; for(const t of [s,s-12,s+12]){ const f=v[0].map(x=>x+t); if(Math.min(...f)>=1 && Math.max(...f)<=17){ t0=t; break; } }
     if(t0===null){ ok=false; break; } if(t0!==s) plis++; const f=v[0].map(x=>x+t0); tot+=f.reduce((a,b)=>a+b,0); res.push(f); }
   if(ok){ const sc=plis*1000+tot; if(!best || sc<best.sc) best={sc,res}; } });
 return L.map((v,i)=>{ const fr=best.res[i], c=CORDES[cordes];
   const voicing=[0,1,2,3,4,5].map(x=>({fret: c.includes(x) ? fr[c.indexOf(x)] : null}));
   const midis=c.map((x,j)=>OUV[x]+fr[j]);
   return {frets:fr, top:v[1], nom:v[2], voicing, midis, haut:midis[3]}; });
}
function nomAccord(q, a, tonPc){
 if(a.nom==="SUS") return NOMS[(tonPc+2)%12]+" m7 / "+NOMS[tonPc];
 const suf=a.nom.replace(/^m7b5/,"m7♭5");
 return NOMS[tonPc]+" "+suf;
}
function grille(a, cordes){ const c=CORDES[cordes]; return [0,1,2,3,4,5].map(x=>c.includes(x)?a.frets[c.indexOf(x)]:"x").join("-"); }
let jeu=null;
function arreter(){ if(jeu){ jeu.to.forEach(clearTimeout); if(jeu.b) jeu.b.innerHTML=jeu.txt; } jeu=null; document.querySelectorAll("#ntSeq .nt-joue").forEach(e=>e.classList.remove("nt-joue")); }
function jouerAccord(a, tonPc){
 const m=[...a.midis]; if(NT.basse){ let b=36+tonPc; m.unshift(b); }
 try{ playMidiNotes(m, "block", "guitar"); }catch(e){}
}
function lancer(bouton, sens){
 if(jeu && jeu.b===bouton){ arreter(); return; }
 arreter(); const tonPc=NOTES.indexOf(NT.ton), A=placer(NT.q, NT.cordes, tonPc).sort((x,y)=>x.haut-y.haut);
 const ordre=A.map((a,i)=>i).sort((i,j)=>A[i].haut-A[j].haut); if(sens<0) ordre.reverse();
 const pas=[2000,1400,900][NT.vit]||1400; const txt=bouton.innerHTML;
 jeu={to:[], b:bouton, txt}; bouton.innerHTML="&#9632; Stop";
 const cartes=[...document.querySelectorAll("#ntSeq .nt-carte")];
 ordre.forEach((i,k)=>{ jeu.to.push(setTimeout(()=>{ cartes.forEach(c=>c.classList.remove("nt-joue")); if(cartes[i]) cartes[i].classList.add("nt-joue"); jouerAccord(A[i], tonPc); }, k*pas)); });
 jeu.to.push(setTimeout(arreter, ordre.length*pas+300));
}
function rendre(){
 const tonPc=NOTES.indexOf(NT.ton), Q=qual(), A=placer(NT.q, NT.cordes, tonPc).sort((x,y)=>x.haut-y.haut);   // dans l'ordre où la note du haut monte
 document.querySelectorAll("#ntQual .nt-choix").forEach(b=>b.classList.toggle("on", b.dataset.q===NT.q));
 document.querySelectorAll("#ntCordes .nt-choix").forEach(b=>b.classList.toggle("on", b.dataset.c===NT.cordes));
 $("ntBasse").textContent="Basse : "+(NT.basse?"oui":"non");
 $("ntVit").textContent="Vitesse : "+["lent","moyen","rapide"][NT.vit];
 $("ntMode").innerHTML=`<b>${NOMS[tonPc]} ${Q.base}</b> reste en place ; au-dessus passe ${NOMS[tonPc]} ${Q.nom.split(" · ")[1]} : `+Q.mode.map(d=>NOMS[(tonPc+d)%12]+" ("+Q.deg[d]+")").join(" · ");
 const seq=$("ntSeq"); seq.innerHTML="";
 A.forEach((a,i)=>{
   const c=document.createElement("div"); c.className="nt-carte"; c.dataset.i=i;
   const d=document.createElement("div"); d.className="nt-deg"; d.innerHTML=Q.deg[a.top]+" <small>en tête</small>"; c.appendChild(d);
   const n=document.createElement("div"); n.className="nt-nom"; n.textContent=nomAccord(NT.q,a,tonPc); c.appendChild(n);
   let svg=null; try{ svg=buildChordDiagramSVG(a.voicing,{highlightPc:(tonPc+a.top)%12, highlightTuning:OUV, melodyOnTop:true, rolesRootPc:tonPc, nomAccord:NOTES[tonPc]+Q.app.slice(1)}); }catch(e){}
   if(svg){ svg.addEventListener("click",()=>jouerAccord(a,tonPc)); c.appendChild(svg); }
   const g=document.createElement("div"); g.className="nt-grille"; g.textContent=grille(a,NT.cordes); c.appendChild(g);
   const mot=MOTS[NT.q+":"+a.top]; if(mot){ const m=document.createElement("div"); m.className="nt-mot"; m.textContent=mot.replace(/\{IV7\}/g, NOMS[(tonPc+5)%12]+" 7"); c.appendChild(m); }
   if(i>0){ const p=A[i-1]; if(p.frets.slice(0,3).join()===a.frets.slice(0,3).join()){ const k=document.createElement("div"); k.className="nt-couloir"; k.textContent="↑ seule la note du dessus bouge"; c.appendChild(k); } }
   seq.appendChild(c);
 });
}
function construire(){
 if($("ntPanel")) return;
 const p=document.createElement("div"); p.id="ntPanel"; p.className="hidden";
 p.innerHTML=`<h1>🪜 Chaque note en tête</h1>
 <p class="nt-p">Au lieu de jouer la gamme note par note, on la joue <b>en accords</b> : l'accord ne change pas de nom, mais chaque note du mode passe à son tour en haut. Les 7 accords se suivent comme une mélodie. C'est le principe d'Hristo Vitchev (« Voicing Corridors »).</p>
 <div class="nt-ligne"><label class="nt-dim">Tonique <select id="ntTon"></select></label></div>
 <div class="nt-ligne" id="ntQual"></div>
 <div class="nt-ligne" id="ntCordes"><button class="nt-choix" data-c="aigu">Cordes aiguës · Ré Sol Si Mi</button><button class="nt-choix" data-c="milieu">Cordes du milieu · La Ré Sol Si</button></div>
 <p class="nt-p nt-dim" id="ntMode"></p>
 <div class="nt-ligne"><button class="mc-transport" id="ntMonte">&#9654; La gamme monte</button><button class="mc-transport" id="ntDescend">&#9654; Elle descend</button><button class="mc-transport" id="ntBasse"></button><button class="mc-transport" id="ntVit"></button></div>
 <div id="ntSeq"></div>
 <p class="nt-p nt-dim">Touche un accord pour l'entendre. En rose, la note du haut. « ↑ seule la note du dessus bouge » : les trois doigts du bas restent posés, un seul doigt chante. Pour travailler : monte et descends la gamme en accords à 60, puis joue une mélodie sur un accord tenu en n'utilisant que ces formes.</p>
 <button class="back-fab" id="ntBackBtn" aria-label="Retour">&#8592;</button>`;
 const ref=$("emotionsPanel");
 (ref && ref.parentNode ? ref.parentNode : document.body).insertBefore(p, ref ? ref.nextSibling : null);
 const st=$("ntTon"); NOTES.forEach((n,i)=>st.appendChild(new Option(NOMS[i], n))); st.value=NT.ton;
 st.addEventListener("change",()=>{ arreter(); NT.ton=st.value; sauver(); rendre(); });
 QUAL.forEach(q=>{ const b=document.createElement("button"); b.className="nt-choix"; b.dataset.q=q.k; b.textContent=q.nom; b.addEventListener("click",()=>{ arreter(); NT.q=q.k; sauver(); rendre(); }); $("ntQual").appendChild(b); });
 document.querySelectorAll("#ntCordes .nt-choix").forEach(b=>b.addEventListener("click",()=>{ arreter(); NT.cordes=b.dataset.c; sauver(); rendre(); }));
 $("ntMonte").addEventListener("click",e=>lancer(e.currentTarget, 1));
 $("ntDescend").addEventListener("click",e=>lancer(e.currentTarget, -1));
 $("ntBasse").addEventListener("click",()=>{ NT.basse=!NT.basse; sauver(); rendre(); });
 $("ntVit").addEventListener("click",()=>{ NT.vit=(NT.vit+1)%3; sauver(); rendre(); });
 $("ntBackBtn").addEventListener("click", fermer);
}
function ouvrir(){
 construire();
 ["pentaMapPanel","modalColorPanel","chordMelodyPanel","voiceLeadingPanel","emotionsPanel","playPanel","tqPanel"].forEach(id=>{ const e=$(id); if(e) e.classList.add("hidden"); });
 $("homeCards").classList.add("hidden"); $("ntPanel").classList.remove("hidden");
 rendre(); scrollTo(0,0); const hs=$("homeScreen"); if(hs) hs.scrollTop=0;
}
function fermer(){ arreter(); $("ntPanel").classList.add("hidden"); $("homeCards").classList.remove("hidden"); }
window._nt={ouvrir, fermer, rendre, placer, etat:NT, T, QUAL, nomAccord};
const brancher=()=>{ const c=$("homeTete"); if(c && !c.dataset.nt){ c.dataset.nt="1"; c.addEventListener("click", ouvrir); } };
if(document.readyState==="loading") document.addEventListener("DOMContentLoaded", brancher); else brancher();
})();
</script>
'''.replace('__TABLE__', TABLE)
rep('<script>/* v1649 — défilement', MOD + '<script>/* v1649 — défilement')
open(F, 'w', encoding='utf-8').write(s); print('OK v1679')
