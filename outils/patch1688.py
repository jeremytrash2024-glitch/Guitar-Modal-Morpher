#!/usr/bin/env python3
"""v1688 — Note en tête sur toutes les grilles (choix de Jérémy : « partout, ligne au plus proche »).
Grilles à 1 ou 2 accords : inchangé (la gamme monte puis redescend, une forme par mesure).
Autres grilles : la note du haut fait une ligne. Sur un même accord qui dure plusieurs mesures, elle avance d'un degré par mesure
(et rebrousse chemin aux bouts) ; à chaque changement d'accord, on prend la forme dont la note du haut avance d'un pas (1 ou 2 demi-tons)
dans le sens de la ligne ; à défaut la plus proche ; la ligne rebrousse chemin vers Sol5 et vers Do4. Seuls les m7, maj7, 7 et m7♭5 changent ; les autres accords gardent
leur forme. La ligne repart à chaque lecture."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1687 · 16/12</div>', '>v1688 · 16/12</div>')
rep('function _gridResetBarIndex(){ _gridBarIndex=0; if(typeof _keysResetVoicing==="function") _keysResetVoicing(); }',
    'function _gridResetBarIndex(){ _gridBarIndex=0; if(typeof _keysResetVoicing==="function") _keysResetVoicing(); try{ if(window._nt && window._nt.reset) window._nt.reset(); }catch(e){} }   // v1688 : la ligne de Note en tête repart')
rep('''function formeAccord(chord, gr, barIdx){
 const A=formesToutes(chord, gr); if(!A || A.filter(a=>a.ok).length<2) return null;''', '''/* v1688 — grilles de plus de 2 accords : une ligne au plus proche */
let ligne={bar:null, forme:null, chord:null, i:null, dir:1, haut:null};
function reset(){ ligne={bar:null, forme:null, chord:null, i:null, dir:1, haut:null}; }
function deuxAccords(gr){ return !!(gr && Array.isArray(gr.chords) && new Set(gr.chords.map(c=>c.name)).size<=2); }
function formeLigne(chord, gr, barIdx){
 if(ligne.bar===barIdx && ligne.chord===chord && ligne.forme) return ligne.forme;   // la même mesure, demandée deux fois (accords décalés)
 const A=formesToutes(chord, gr); if(!A) return null; const ok=A.map((a,k)=>a.ok?k:-1).filter(k=>k>=0); if(ok.length<2) return null;
 let i;
 if(ligne.chord===chord && ligne.i!==null && ligne.bar!==null && barIdx===ligne.bar+1){   // le même accord continue : un degré de plus
   const p=ok.indexOf(ligne.i); let q=p+ligne.dir; if(q<0 || q>=ok.length){ ligne.dir=-ligne.dir; q=p+ligne.dir; } i=ok[Math.max(0,Math.min(ok.length-1,q))];
 } else {   // nouvel accord : la note du haut la plus proche de la précédente
   const ref=(ligne.haut===null) ? 67 : ligne.haut; let best=null;
   if(ref>=79) ligne.dir=-1; else if(ref<=60) ligne.dir=1;   // la ligne rebrousse chemin aux bords du registre
   ok.forEach(k=>{ const d=A[k].haut-ref, ad=Math.abs(d);
     const sc=(d===0 ? 2.5 : ad<=2 ? ad*0.6 : ad*1.2) + ((d!==0 && Math.sign(d)!==ligne.dir)?0.8:0);   // un pas (1 ou 2 demi-tons) dans le sens de la ligne ; rester sur place coûte
     if(!best || sc<best.sc) best={k, sc, d}; });
   i=best.k; if(best.d) ligne.dir=Math.sign(best.d);
 }
 const f=A[i]; ligne={bar:barIdx, forme:f, chord, i, dir:ligne.dir, haut:f.haut};
 return f;
}
function formeAccord(chord, gr, barIdx){
 if(!deuxAccords(gr)) return formeLigne(chord, gr, barIdx);
 const A=formesToutes(chord, gr); if(!A || A.filter(a=>a.ok).length<2) return null;''')
rep(''' if(new Set(gr.chords.map(c=>c.name)).size>2) return false;
''', '')
rep('grilleOk, montrer, effacer, dessinerManche, courant:()=>courant};', 'grilleOk, montrer, effacer, dessinerManche, courant:()=>courant, reset, deuxAccords};')
open(F, 'w', encoding='utf-8').write(s); print('OK v1688')
