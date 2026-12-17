#!/usr/bin/env python3
"""v1709 — cadrage du portrait corrigé (Jérémy : « ça devient vraiment du n'importe quoi » — manche vide ou à moitié vide ;
choix : garder le cadrage, corrigé). Le cadre de 7 cases se place sur les pastilles réellement dessinées, dans tous les modes
(gamme, gamme + arpège, arpège, vue position) : celles qui ne reculent pas d'abord, la rafale et Note en tête entières ;
le plus de notes différentes, puis au plus près de l'accord. Rien de dessiné : manche entier."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1708 · 17/12</div>', '>v1709 · 17/12</div>')
old = open('/tmp/old_fen.txt', encoding='utf-8').read()
new = '''function _boardZoomFenetre(svg){   // v1709 : sur ce qui est dessiné, dans tous les modes
 const g0=(typeof _activeGrid!=="undefined" && _activeGrid) || null; if(!svg || !g0 || !Array.isArray(g0.chords) || !g0.chords.length) return null;
 const caseDe=cx=>Math.max(0, Math.round((cx-46)/50+0.5)), N=7, max=(typeof _gridNtOn!=="undefined" && _gridNtOn)?15:12;
 const tous=[], forts=[];
 svg.querySelectorAll("g.note-hit").forEach(gg=>{ const c=gg.querySelector("circle"); if(!c) return; const m=+gg.getAttribute("data-midi"), o=parseFloat(gg.getAttribute("opacity")||"1");
   const x={f:caseDe(+c.getAttribute("cx")), pc:((m%12)+12)%12}; tous.push(x); if(o>=0.9) forts.push(x); });
 const obl=[]; svg.querySelectorAll("#ntLayer circle, #rfgLayer circle").forEach(c=>obl.push(caseDe(+c.getAttribute("cx"))));
 const vus=forts.length ? forts : tous; if(!vus.length && !obl.length) return null;   // rien de dessiné : manche entier
 const i=(typeof _gridAudibleIdx==="number")?_gridAudibleIdx:0, ch=g0.chords[((i%g0.chords.length)+g0.chords.length)%g0.chords.length];
 let ctr=null; try{ const F=_parseVoicing(ch.voicing||"").map(v=>v.fret).filter(f=>f!==null&&f>0); if(F.length) ctr=F.reduce((a,b)=>a+b,0)/F.length; }catch(e){}
 if(ctr===null){ const F=vus.map(x=>x.f).concat(obl); ctr=F.reduce((a,b)=>a+b,0)/F.length; }
 const dedans=(f,a)=> (f>=a && f<=a+N-1) || (f===0 && a===1);
 let best=null; for(let a=1;a<=max-N+1;a++){ const v=vus.filter(x=>dedans(x.f,a)); const pcs=new Set(v.map(x=>x.pc)).size, ob=obl.filter(f=>dedans(f,a)).length;
   const tout=(v.length===vus.length && ob===obl.length) ? 10000 : 0;   // tout ce qui est dessiné tient dans le cadre : c'est le bon
   const sc=tout+ob*1000+pcs*100+0.2*v.length-Math.abs(a+(N-1)/2-ctr); if(!best||sc>best.sc) best={a, sc}; }
 return {a:best.a, n:N};
}
'''
rep(old, new)
open(F, 'w', encoding='utf-8').write(s); print('OK v1709')
