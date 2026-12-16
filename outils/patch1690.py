#!/usr/bin/env python3
"""v1690 — Note en tête : guide « Les formes, une par une » (Jérémy : « un guide avec les accords qui remplacent pour les jouer un
par un » ; choix : dans l'app ET à imprimer, dans l'ordre joué, mesure par mesure). Un bouton « 📖 Formes » à côté de l'interrupteur
ouvre un panneau : la forme de la mesure en grand (‹ › pour avancer, toucher pour l'entendre), puis toutes les mesures du 1er tour en
petit (toucher pour y aller). Jeu de cordes au choix (le même que la carte). « 🖨️ Imprimer » imprime la liste seule.
Les accords que Note en tête ne change pas sont montrés avec leur forme de la grille, marqués « inchangé »."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1689 · 16/12</div>', '>v1690 · 16/12</div>')
rep('''if(window._nt && window._nt.grilleOk(gr)) toggles.appendChild(mk("Note en tête",()=>_gridNtOn,v=>{''',
    '''if(window._nt && window._nt.grilleOk(gr)){ const bg=document.createElement("button"); bg.type="button"; bg.className="grid-toggle"; bg.textContent="📖 Formes"; bg.addEventListener("click",()=>window._nt.guide(gr)); toggles.appendChild(bg); }   // v1690 : le guide des formes
if(window._nt && window._nt.grilleOk(gr)) toggles.appendChild(mk("Note en tête",()=>_gridNtOn,v=>{''')
rep('''.chord-diagram-wrap.nt-actif > svg{display:none !important;}''', '''#ntGuide{position:fixed;inset:0;z-index:2000;background:#0b0d14;overflow-y:auto;padding:12px 10px 90px;box-sizing:border-box;color:#e8eef8;}
#ntGuide.hidden{display:none;}
#ntGuide h2{margin:4px 0 2px;font-size:1.1rem;text-align:center;}
#ntGuide .ng-dim{color:#9aa0ab;font-size:.8rem;text-align:center;margin:0 0 8px;}
#ntGuide .ng-ligne{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px 0;}
#ntGuide .ng-b{min-height:40px;background:#151826;color:#c9cdd6;border:1px solid #2c3247;border-radius:10px;padding:6px 12px;font-size:.85rem;}
#ntGuide .ng-b.on{background:#2a3350;color:#fff;border-color:#6b7cff;}
#ntGuide .ng-grand{display:flex;align-items:center;justify-content:center;gap:10px;margin:8px 0 14px;}
#ntGuide .ng-grand .ng-carte{flex:0 1 230px;}
#ntGuide .ng-grand .ng-fl{font-size:1.6rem;min-width:48px;min-height:64px;background:#151826;color:#f5c518;border:1px solid #3a4052;border-radius:12px;}
#ntGuide .ng-liste{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:8px;}
#ntGuide .ng-carte{background:#151826;border:1px solid #2c3247;border-radius:12px;padding:6px 4px;display:flex;flex-direction:column;align-items:center;gap:2px;cursor:pointer;}
#ntGuide .ng-carte.on{border-color:#ff6fae;box-shadow:0 0 0 2px #ff6fae55;}
#ntGuide .ng-mes{font-size:.68rem;color:#9aa0ab;}
#ntGuide .ng-nom{font-size:.85rem;font-weight:700;color:#e0b0ff;}
#ntGuide .ng-tete{font-size:.78rem;font-weight:800;color:#ff6fae;}
#ntGuide .ng-tete.inch{color:#9aa0ab;font-weight:600;}
#ntGuide .ng-g{font-size:.68rem;color:#9aa0ab;font-family:monospace;}
#ntGuide svg{max-width:100%;}
#ntGuide .ng-grand svg{max-width:210px;}
@media print{ html:has(body.nt-imprime), body.nt-imprime{background:#fff !important;} body.nt-imprime > *:not(#ntGuide){display:none !important;} body.nt-imprime #ntGuide{position:static;background:#fff;color:#000;padding:0;overflow:visible;}
  body.nt-imprime #ntGuide .ng-ligne, body.nt-imprime #ntGuide .ng-grand, body.nt-imprime #ntGuide .back-fab{display:none !important;}
  body.nt-imprime #ntGuide .ng-liste{grid-template-columns:repeat(4,1fr);} body.nt-imprime #ntGuide .ng-carte{break-inside:avoid;background:#fff;border-color:#bbb;}
  body.nt-imprime #ntGuide .ng-dim, body.nt-imprime #ntGuide .ng-mes, body.nt-imprime #ntGuide .ng-g{color:#444;} body.nt-imprime #ntGuide .ng-nom{color:#4a2a8a;} body.nt-imprime #ntGuide h2{color:#000;} }
.chord-diagram-wrap.nt-actif > svg{display:none !important;}''')
rep('''function grilleOk(gr){''', r'''/* v1690 — le guide : les formes du 1er tour, mesure par mesure (sans toucher à la ligne en cours de lecture) */
function sequence(gr){
 const sauve=ligne; reset(); const out=[]; let bi=0;
 try{ gr.chords.forEach((c,ci)=>{ const sig=(typeof _chordSig==="function")?_chordSig(gr,c):4, cb=(typeof _chordBeats==="function")?_chordBeats(c,sig):(c.beats||4);
   const n=(typeof _gridBarPlan==="function")?_gridBarPlan(cb,sig).length:Math.max(1,Math.ceil(cb/4));
   for(let k=0;k<n;k++){ out.push({mes:out.length+1, chord:c, forme:formeAccord(c,gr,bi)}); bi++; } }); }
 finally{ ligne=sauve; }
 return out;
}
let G_={gr:null, seq:[], i:0};
function carteGuide(e, grand){
 const c=document.createElement("div"); c.className="ng-carte";
 const m=document.createElement("div"); m.className="ng-mes"; m.textContent="mesure "+e.mes; c.appendChild(m);
 const n=document.createElement("div"); n.className="ng-nom"; n.textContent=(typeof _accFr==="function")?_accFr(e.chord.name):e.chord.name; c.appendChild(n);
 const t=document.createElement("div"); t.className="ng-tete"+(e.forme?"":" inch"); t.textContent=e.forme ? e.forme.deg+" en tête" : "inchangé"; c.appendChild(t);
 let svg=null, grille="";
 try{ if(e.forme){ svg=buildChordDiagramSVG(e.forme.voicing,{highlightPc:(e.forme.root+e.forme.top)%12, highlightTuning:OUV, melodyOnTop:true, rolesRootPc:e.forme.root, nomAccord:e.forme.app}); grille=e.forme.voicing.map(v=>v.fret===null?"x":v.fret).join("-"); }
      else { const v=_parseVoicing(e.chord.voicing), r=_degRootPc(String(e.chord.name).split("/")[0]); svg=buildChordDiagramSVG(v,{highlightTuning:OUV, rolesRootPc:r?r.pc:null}); grille=e.chord.voicing; } }catch(x){}
 if(svg) c.appendChild(svg);
 const g=document.createElement("div"); g.className="ng-g"; g.textContent=grille; c.appendChild(g);
 c.addEventListener("click",()=>{ ecouter(e); if(!grand){ G_.i=e.mes-1; peindreGuide(); } });
 return c;
}
function ecouter(e){ try{ initAudio(); const m=e.forme ? e.forme.midis : voicingToMidi(_parseVoicing(e.chord.voicing), OUV); playMidiNotes(m, "sweep", "guitar"); }catch(x){} }
function peindreGuide(){
 const P=document.getElementById("ntGuide"); if(!P) return; const S=G_.seq; if(!S.length) return; G_.i=((G_.i%S.length)+S.length)%S.length;
 P.querySelectorAll(".ng-cordes .ng-b").forEach(b=>b.classList.toggle("on", b.dataset.c===NT.cordes));
 const gd=P.querySelector(".ng-grand .ng-place"); gd.innerHTML=""; gd.appendChild(carteGuide(S[G_.i], true));
 const L=P.querySelector(".ng-liste"); L.innerHTML=""; S.forEach((e,k)=>{ const c=carteGuide(e,false); if(k===G_.i) c.classList.add("on"); L.appendChild(c); });
}
function guide(gr){
 let P=document.getElementById("ntGuide");
 if(!P){ P=document.createElement("div"); P.id="ntGuide"; P.className="hidden";
   P.innerHTML=`<h2>📖 Les formes, une par une</h2><p class="ng-dim" id="ngTitre"></p>
   <div class="ng-ligne ng-cordes"><button class="ng-b" data-c="aigu">Cordes aiguës</button><button class="ng-b" data-c="milieu">Cordes du milieu</button></div>
   <div class="ng-grand"><button class="ng-fl" id="ngPrec" aria-label="Forme précédente">‹</button><div class="ng-place"></div><button class="ng-fl" id="ngSuiv" aria-label="Forme suivante">›</button></div>
   <p class="ng-dim">Le 1er tour, dans l'ordre où la rythmique le joue. Touche une forme pour l'entendre ; en rose, la note du haut. « inchangé » : la forme de la grille.</p>
   <div class="ng-liste"></div>
   <div class="ng-ligne"><button class="ng-b" id="ngImprimer">🖨️ Imprimer</button></div>
   <button class="back-fab" id="ngRetour" aria-label="Retour">&#8592;</button>`;
   document.body.appendChild(P);
   P.querySelectorAll(".ng-cordes .ng-b").forEach(b=>b.addEventListener("click",()=>{ NT.cordes=b.dataset.c; sauver(); G_.seq=sequence(G_.gr); peindreGuide(); }));
   P.querySelector("#ngPrec").addEventListener("click",()=>{ G_.i--; peindreGuide(); ecouter(G_.seq[G_.i]); });
   P.querySelector("#ngSuiv").addEventListener("click",()=>{ G_.i++; peindreGuide(); ecouter(G_.seq[G_.i]); });
   P.querySelector("#ngRetour").addEventListener("click",()=>{ P.classList.add("hidden"); });
   P.querySelector("#ngImprimer").addEventListener("click",()=>{ document.body.classList.add("nt-imprime"); setTimeout(()=>{ try{ window.print(); }finally{ setTimeout(()=>document.body.classList.remove("nt-imprime"),500); } },50); });
 }
 G_={gr, seq:sequence(gr), i:0};
 P.querySelector("#ngTitre").textContent=(gr.name||"")+" · "+(NT.cordes==="aigu"?"cordes aiguës":"cordes du milieu");
 P.classList.remove("hidden"); P.scrollTop=0; peindreGuide();
}
function grilleOk(gr){''')
rep('{k:"maj7",nom:"maj7 · ionien",     base:"maj7",app:"Cmaj7",mode:[0,2,4,5,7,9,11], deg:{0:"1",2:"9",4:"3",5:"4",7:"5",9:"6",11:"7"}},',
    '{k:"maj7",nom:"maj7 · ionien",     base:"maj7",app:"Cmaj7",mode:[0,2,4,5,7,9,11], deg:{0:"1",2:"9",4:"3",5:"11",7:"5",9:"13",11:"7"}},   // v1690 : les mêmes noms que les diagrammes (11, 13)')
rep('{k:"lyd", nom:"maj7 · lydien",     base:"maj7",app:"Cmaj7",mode:[0,2,4,6,7,9,11], deg:{0:"1",2:"9",4:"3",6:"#11",7:"5",9:"6",11:"7"}},',
    '{k:"lyd", nom:"maj7 · lydien",     base:"maj7",app:"Cmaj7",mode:[0,2,4,6,7,9,11], deg:{0:"1",2:"9",4:"3",6:"#11",7:"5",9:"13",11:"7"}},')
rep('{k:"7",   nom:"7 · mixolydien",    base:"7",   app:"C7",   mode:[0,2,4,5,7,9,10], deg:{0:"1",2:"9",4:"3",5:"4",7:"5",9:"13",10:"b7"}},',
    '{k:"7",   nom:"7 · mixolydien",    base:"7",   app:"C7",   mode:[0,2,4,5,7,9,10], deg:{0:"1",2:"9",4:"3",5:"11",7:"5",9:"13",10:"b7"}},')
rep(' "maj7:5":"La 4 frotte contre la 3 : on la pose sur l\'accord du II, sans la 3.",', ' "maj7:5":"La 11 (la 4) frotte contre la 3 : on la pose sur l\'accord du II, sans la 3.",')
rep(' "7:5":"La 4 frotte contre la 3 : accord sus4, sans la 3.",', ' "7:5":"La 11 (la 4) frotte contre la 3 : accord sus4, sans la 3.",')
rep('courant:()=>courant, reset, deuxAccords};', 'courant:()=>courant, reset, deuxAccords, sequence, guide};')
open(F, 'w', encoding='utf-8').write(s); print('OK v1690')
