# python3 outils/patch1934.py [base v1933] — v1934, demandes de Jérémy sur « La boîte à musique cassée » :
# 1. manche cadré (portrait), vue Gamme : plus de doublon. Dans 5 cases, la même hauteur ne tombe deux fois qu'entre la 1re case de la corde de Si et la dernière de la corde de Sol : on cache celle de la corde de Si.
#    L'arpège seul (« toutes les cases », v1712), la vue 3nps, les cordes à vide et le paysage ne changent pas.
# 2. La dim7 de cette grille : x-0-4-5-4-x (mêmes notes, 3 doigts au lieu de 4). Les autres grilles ne bougent pas.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
i=s.index('{id:"cin-boite-musique-cassee"'); j=fin_grille(s,i); g=s[i:j]
s=s[:i]+rep(g,'voicing:"5-x-4-5-4-x"','voicing:"x-0-4-5-4-x"')+s[j:]
s=rep(s,'''function _boardZoom(){
 const svg=document.getElementById("board"); if(!svg) return;
''','''function _boardDoublons(svg, w){   // v1934 (Jérémy : « la 5 corde de Si fait doublon ») : vue Gamme cadrée, une hauteur = une seule pastille ; on cache la case la plus basse
 svg.querySelectorAll("g.note-hit.bz-double").forEach(g=>{ g.classList.remove("bz-double"); g.style.display=""; });
 if(!w || _fbArpMode===2 || _epDebout()) return; const vu={};
 svg.querySelectorAll("g.note-hit").forEach(g=>{ const c=g.querySelector("circle"); if(!c) return; const f=Math.round((+c.getAttribute("cx")-46)/(window._FW||50)+0.5); if(f<w.a || f>w.a+w.n-1 || +c.getAttribute("cx")<46) return;
   const m=g.getAttribute("data-midi"), a=vu[m]; if(!a){ vu[m]={g,f}; return; }
   const bas=f<a.f?{g,f}:a; if(bas===a) vu[m]={g,f}; bas.g.classList.add("bz-double"); bas.g.style.display="none"; });
}
function _boardZoom(){
 const svg=document.getElementById("board"); if(!svg) return; _boardDoublons(svg,null);
''')
s=rep(s,' svg.classList.remove("board-decale");\n const w=paysage ? null : _boardZoomFenetre(svg);',' svg.classList.remove("board-decale");\n const w=paysage ? null : _boardZoomFenetre(svg); _boardDoublons(svg,w);')
s=rep(s,'filter(c=>!c.closest("#soloLiveLayer") && +c.getAttribute("r")>=10)','filter(c=>!c.closest("#soloLiveLayer,.bz-double") && +c.getAttribute("r")>=10)')
s=rep(s,'>v1933 · 28/12</div>','>v1934 · 28/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
