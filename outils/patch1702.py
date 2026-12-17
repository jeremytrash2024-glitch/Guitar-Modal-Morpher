#!/usr/bin/env python3
"""v1702 — la rafale se voit sur la grille (choix de Jérémy : « les deux » ; ici le manche de la rafale) :
en portrait, un petit manche sous les réglages ⚡ ; en paysage, sur le grand manche. Rafale en pastilles bleues pleines,
note d'arrivée en jaune, la note jouée s'allume. Doigté : le chemin qui bouge le moins (cases 1 à 12, 15 avec Note en tête)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1701 · 17/12</div>', '>v1702 · 17/12</div>')
# moteur : après le calcul des événements du Solo
rep('''const relBase=barStart-audioCtx.currentTime;
evs.forEach(e=>{const rel=Math.max(0.09,relBase+e.beat*beatSec''', '''const relBase=barStart-audioCtx.currentTime;
if(_gridRafOn && window._rafG) try{ window._rafG.programmer(evs, relBase, beatSec, ch, gr, chordIdx); }catch(e){}   // v1702 : la rafale se voit
evs.forEach(e=>{const rel=Math.max(0.09,relBase+e.beat*beatSec''')
rep('''if(window._nt && window._nt.dessinerManche) window._nt.dessinerManche();''',
    '''if(window._nt && window._nt.dessinerManche) window._nt.dessinerManche(); if(window._rafG) window._rafG.dessinerGrand();   // v1702''')
rep('''let best=null; for(let m=64;m<=79;m++)''', '''let best=null; for(let m=64;m<=76;m++)''')   # v1702 : la cible reste sous la case 12 du Mi aigu (Mi4 à Mi5)
rep('''function stopGridPlay(pause){''', '''function stopGridPlay(pause){
try{ if(window._rafG) window._rafG.effacer(); }catch(e){}   // v1702''')
# portrait : le petit manche, après les réglages
rep('''  reg("rfgSens", ()=>(RFo().sens||1)>0?"⚡ Elle monte ↗":"⚡ Elle descend ↘", ()=>{ const R=RFo(); R.sens=-(R.sens||1); }); }''',
'''  reg("rfgSens", ()=>(RFo().sens||1)>0?"⚡ Elle monte ↗":"⚡ Elle descend ↘", ()=>{ const R=RFo(); R.sens=-(R.sens||1); });
  { const m=document.createElement("div"); m.id="rfgManche"; m.className="rfg-manche";   // v1702 : la rafale en cours, sous les réglages
    const paint=()=>{ m.style.display=_gridRafOn?"":"none"; if(_gridRafOn && window._rafG) window._rafG.dessinerPetit(); };
    paint(); _gridToggleSync.push({b:m, paint}); toggles.appendChild(m); } }''')
CSS = '''<style>/* v1702 — la rafale sur la grille */
.rfg-manche{flex-basis:100%;width:100%;background:#000;border-radius:12px;padding:4px 2px;min-height:40px;}
.rfg-manche svg{display:block;margin:0 auto;}
.rfg-manche .rfg-vide{color:#7d8597;font-size:.8rem;text-align:center;padding:10px 4px;}
.rfg-pt.rf-joue{stroke:#fff !important;stroke-width:3.5 !important;}
</style>
'''
JS = r'''<script>/* v1702 — ⚡ Rafales sur la grille : la rafale se voit (petit manche en portrait, grand manche en paysage) */
(function(){
const OUV=[40,45,50,55,59,64], NS="http://www.w3.org/2000/svg";
const LAB={0:"R",1:"b2",2:"2",3:"b3",4:"3",5:"4",6:"b5",7:"5",8:"b6",9:"6",10:"b7",11:"7"};
let cur=null;   // {notes:[{midi,corde,fret,lab,arr}]}
function maxCase(){ return (typeof _gridNtOn!=="undefined" && _gridNtOn) ? 15 : 12; }
/* une position de main : une fenêtre de 5 cases (comme 3 notes par corde) ; chaque note sur la corde la plus proche de la précédente ;
   la fenêtre choisie est celle qui contient tout, la plus proche de la rafale d'avant (au début, vers la case 5) */
let fenPrec=5;
function placer(midis){
 const M=maxCase(); let best=null;
 for(let w=1; w<=M-4; w++){
   const out=[]; let pc=null, okW=true;
   for(const m of midis){ const cs=OUV.map((o,c)=>({c, f:m-o})).filter(x=>x.f>=w && x.f<=w+4 && x.f>=1 && x.f<=M);
     if(!cs.length){ okW=false; break; }
     cs.sort((x,y)=> pc===null ? x.c-y.c : (Math.abs(x.c-pc)-Math.abs(y.c-pc)) || (x.c-y.c));
     out.push(cs[0]); pc=cs[0].c; }
   if(!okW) continue;
   const sauts=out.reduce((t,x,i)=>t+(i?Math.abs(x.c-out[i-1].c):0),0);
   const score=Math.abs(w-fenPrec)*1.0+sauts*0.8;
   if(!best || score<best.score) best={out, score, w};
 }
 if(!best) return null; fenPrec=best.w; return best.out;
}
function rootOf(c){ const k=(typeof kvParseChord==="function")?kvParseChord(c && c.name):null; return k?k.root:null; }
function programmer(evs, relBase, beatSec, ch, gr, chordIdx){
 const L=gr.chords.length, i=((chordIdx%L)+L)%L, nx=gr.chords[(i+1)%L];
 const raf=evs.filter(e=>e.raf==="rafale"), arr=evs.filter(e=>e.raf==="arrivee");
 const at=(beat,fn)=>{ const ms=Math.max(0,(relBase+beat*beatSec)*1000); _gridPlayTimers.push(setTimeout(()=>{ if(_gridPlayOn && _gridRafOn) fn(); }, ms)); };
 if(raf.length){
   const cible=_rafCible(nx), midis=raf.map(e=>e.midi).concat(cible!==null?[cible]:[]), pos=placer(midis);
   if(pos){ const r0=rootOf(ch), r1=rootOf(nx);
     const notes=midis.map((m,k)=>{ const a=(k===midis.length-1 && cible!==null), r=a?r1:r0; return {midi:m, corde:pos[k].c, fret:pos[k].f, arr:a, lab:r===null?"":LAB[((m-r)%12+12)%12]}; });
     at(raf[0].beat-0.5, ()=>{ cur={notes}; dessinerPetit(); dessinerGrand(); });
     raf.forEach(e=>at(e.beat, ()=>allumer(e.midi))); }
 }
 arr.forEach(e=>at(e.beat, ()=>allumer(e.midi, true)));
}
function allumer(midi, arrivee){
 document.querySelectorAll(".rfg-pt.rf-joue").forEach(x=>x.classList.remove("rf-joue"));
 document.querySelectorAll('.rfg-pt[data-m="'+midi+'"]'+(arrivee?'[data-arr="1"]':'')).forEach(x=>x.classList.add("rf-joue"));
}
function dessinerPetit(){
 const box=document.getElementById("rfgManche"); if(!box) return;
 if(!cur){ box.innerHTML='<div class="rfg-vide">⚡ La rafale s\'affichera ici, en fin d\'accord, avec sa note d\'arrivée en jaune.</div>'; return; }
 const N=cur.notes, fMin=Math.max(1,Math.min(...N.map(x=>x.fret))-1), fMax=Math.max(...N.map(x=>x.fret))+1;
 const W=40, H=22, X0=26, Y0=12, larg=X0+(fMax-fMin+1)*W+10, haut=Y0+5*H+26;
 let g=`<svg xmlns="${NS}" width="100%" viewBox="0 0 ${larg} ${haut}" style="max-width:${Math.round(larg*1.3)}px">`;
 for(let f=fMin; f<=fMax+1; f++){ const x=X0+(f-fMin)*W; g+=`<line x1="${x}" y1="${Y0}" x2="${x}" y2="${Y0+5*H}" stroke="#3a4152" stroke-width="1.5"/>`; }
 for(let f=fMin; f<=fMax; f++) g+=`<text x="${X0+(f-fMin+0.5)*W}" y="${Y0+5*H+18}" fill="#7d8597" font-size="11" text-anchor="middle">${f}</text>`;
 const NC=["Mi","La","Ré","Sol","Si","Mi"];
 for(let c=0;c<6;c++){ const y=Y0+(5-c)*H; g+=`<line x1="${X0}" y1="${y}" x2="${X0+(fMax-fMin+1)*W}" y2="${y}" stroke="#8a93a6" stroke-width="${c<3?1.6:1}"/><text x="${X0-8}" y="${y+4}" fill="#7d8597" font-size="10" text-anchor="end">${NC[c]}</text>`; }
 N.forEach(x=>{ const cx=X0+(x.fret-fMin+0.5)*W, cy=Y0+(5-x.corde)*H;
   g+=`<circle class="rfg-pt" data-m="${x.midi}" data-arr="${x.arr?1:0}" cx="${cx}" cy="${cy}" r="10" fill="${x.arr?"#f5c518":"#2f7df6"}" stroke="${x.arr?"#f5c518":"#2f7df6"}" stroke-width="1.5"/>`;
   g+=`<text x="${cx}" y="${cy+4}" fill="${x.arr?"#2a1d00":"#fff"}" font-size="10" font-weight="700" text-anchor="middle" pointer-events="none">${x.lab}</text>`; });
 box.innerHTML=g+"</svg>";
}
function dessinerGrand(){
 const svg=document.getElementById("board"); if(!svg) return;
 const old=svg.querySelector("#rfgLayer"); if(old) old.remove();
 if(!cur || typeof _gridRafOn==="undefined" || !_gridRafOn) return;
 const inst=(typeof INSTRUMENTS!=="undefined" && typeof appState!=="undefined") ? INSTRUMENTS[appState.instrument] : null; if(!inst || inst.tunings.length!==6) return;
 const openW=38, fretW=50, rowH=54, padTop=26, boardX=openW+8;
 const L=document.createElementNS(NS,"g"); L.id="rfgLayer"; L.setAttribute("pointer-events","none");
 cur.notes.forEach(x=>{ const cx=boardX+(x.fret-0.5)*fretW, cy=padTop+(5-x.corde)*rowH;
   const c=document.createElementNS(NS,"circle"); c.setAttribute("cx",cx); c.setAttribute("cy",cy); c.setAttribute("r","19"); c.setAttribute("class","rfg-pt");
   c.setAttribute("data-m",x.midi); c.setAttribute("data-arr",x.arr?"1":"0"); c.setAttribute("fill",x.arr?"#f5c518":"#2f7df6"); c.setAttribute("stroke","#ffffff"); c.setAttribute("stroke-width","3");   /* plus grosses que les pastilles de la gamme, cerclées de blanc */ L.appendChild(c);
   const t=document.createElementNS(NS,"text"); t.setAttribute("x",cx); t.setAttribute("y",cy+4.5); t.setAttribute("text-anchor","middle"); t.setAttribute("font-size","13"); t.setAttribute("font-weight","800");
   t.setAttribute("fill",x.arr?"#2a1d00":"#fff"); t.textContent=x.lab; L.appendChild(t); });
 svg.appendChild(L);
}
function effacer(){ cur=null; const svg=document.getElementById("board"); const o=svg && svg.querySelector("#rfgLayer"); if(o) o.remove(); dessinerPetit(); }
window._rafG={programmer, placer, dessinerPetit, dessinerGrand, effacer, etat:()=>cur, montrer:n=>{ cur={notes:n}; dessinerPetit(); dessinerGrand(); }};
})();
</script>
'''
rep('<script>/* v1649 — défilement : 0 à chaque écran de l\'accueil', CSS + JS + '<script>/* v1649 — défilement : 0 à chaque écran de l\'accueil')
open(F, 'w', encoding='utf-8').write(s); print('OK v1702')
