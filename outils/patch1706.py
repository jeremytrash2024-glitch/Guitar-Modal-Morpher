#!/usr/bin/env python3
"""v1706 — le manche cadré du portrait (v1704) : plus petit, à la taille de l'outil Arpèges (Jérémy : « bien trop gros, l'autre est très bien »),
et il suit ce qui est affiché/joué (Jérémy : « des fois je n'avais que deux pastilles pour tout l'arpège ») : 7 cases ; avec l'arpège affiché,
la fenêtre qui montre le plus de notes différentes de l'arpège (toutes si possible), la rafale ⚡ et la forme de Note en tête entières,
au plus près du doigté de l'accord."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1705 · 17/12</div>', '>v1706 · 17/12</div>')
rep('''function _boardZoomFenetre(){''', '''function _boardZoomFenetre(svg){
 const g0=(typeof _activeGrid!=="undefined" && _activeGrid) || null;
 if(svg && g0 && Array.isArray(g0.chords) && g0.chords.length){   // v1706 : ce qui est affiché
   const caseDe=cx=>Math.max(0, Math.round((cx-46)/50+0.5)), N=7, max=(typeof _gridNtOn!=="undefined" && _gridNtOn)?15:12;
   const arp=[]; if(typeof _fbArpMode!=="undefined" && _fbArpMode>0) svg.querySelectorAll("g.note-hit").forEach(gg=>{ if(gg.getAttribute("opacity")) return; const c=gg.querySelector("circle"), m=+gg.getAttribute("data-midi"); if(c) arp.push({f:caseDe(+c.getAttribute("cx")), pc:((m%12)+12)%12}); });
   const obl=[]; svg.querySelectorAll("#ntLayer circle, #rfgLayer circle").forEach(c=>obl.push(caseDe(+c.getAttribute("cx"))));
   if(arp.length || obl.length){
     const i=(typeof _gridAudibleIdx==="number")?_gridAudibleIdx:0, ch=g0.chords[((i%g0.chords.length)+g0.chords.length)%g0.chords.length];
     let ctr=6; try{ const F=_parseVoicing(ch.voicing||"").map(v=>v.fret).filter(f=>f!==null&&f>0); if(F.length) ctr=F.reduce((a,b)=>a+b,0)/F.length; }catch(e){}
     const dedans=(f,a)=> (f>=a && f<=a+N-1) || (f===0 && a===1);
     let best=null; for(let a=1;a<=max-N+1;a++){ const v=arp.filter(x=>dedans(x.f,a)); const pcs=new Set(v.map(x=>x.pc)).size, ob=obl.filter(f=>dedans(f,a)).length;
       const sc=ob*1000+pcs*100+v.length-Math.abs(a+(N-1)/2-ctr); if(!best||sc>best.sc) best={a, sc}; }
     return {a:best.a, n:N}; } }
 return _boardZoomFenetreDoigte();
}
function _boardZoomFenetreDoigte(){''')
rep('''const lo=Math.min(...pos), hi=Math.max(...pos), n=Math.max(5, hi-lo+1);''', '''const lo=Math.min(...pos), hi=Math.max(...pos), n=Math.max(7, hi-lo+1);''')
rep('''if(!pos.length) return {a:1, n:5};''', '''if(!pos.length) return {a:1, n:7};''')
rep(''' const w=paysage ? null : _boardZoomFenetre();''', ''' const w=paysage ? null : _boardZoomFenetre(svg);''')
rep('svg#board.board-zoom{min-width:0 !important;max-height:62vh;}', 'svg#board.board-zoom{min-width:0 !important;width:auto !important;max-width:100%;height:270px !important;max-height:270px;margin:0 auto;}')
open(F, 'w', encoding='utf-8').write(s); print('OK v1706')
