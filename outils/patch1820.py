# python3 outils/patch1820.py [base v1819] — « La lumière qui baisse » : basse plus forte, guitare plus rythmée (4 mesures différentes) ; vue 3nps : la forme entière toujours visible (paysage et portrait)
import sys,re; sys.path.insert(0,'outils')
from recette import fin_grille
s=open(sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
a=s.index('{id:"fus-lumiere-baisse"'); z=fin_grille(s,a); g=s[a:z]
g,n=re.subn(r'basseSortieDb:[-\d.]+','basseSortieDb:%g'%(float(sys.argv[2]) if len(sys.argv)>2 else 8.8),g); assert n==1
g,n=re.subn(r'rythmeDb:[-\d.]+','rythmeDb:%g'%(float(sys.argv[3]) if len(sys.argv)>3 else 13.6),g); assert n==1
i=g.index('coupsNets:{'); j=g.index(']]]}, ',i)+6
g=g[:i]+'coupsNets:{sec:0.14, balai:0.012, alterne:true, frappes:[[[0,1.6],[1.75,0],[2.25,0,"u"],[2.75,0.5],[3.5,0,"u"]],[[0,0.6],[0.75,0,"u"],[1.5,0.9],[2.75,0],[3.25,0,"u"],[3.5,0]],[[0,1.35],[1.5,0,"u"],[1.75,0.6],[2.75,0],[3.5,0.35,"u"]],[[0,0.6],[0.75,0,"u"],[1.5,0],[1.75,0.85],[3,0],[3.25,0,"u"],[3.75,0]]]}, '+g[j:]
s=s[:a]+g+s[z:]
# le manche a autant de cases qu'en demande la forme 3nps affichée
r("const frets=(typeof _gridNtOn!==\"undefined\" && _gridNtOn) ? 15 : 12;   // v1681 : Note en tête — une forme de 4 cases tient toujours entre 1 et 15",
"""let frets=(typeof _gridNtOn!=="undefined" && _gridNtOn) ? 15 : 12;   // v1681 : Note en tête — une forme de 4 cases tient toujours entre 1 et 15
try{ if(_npsVue){ const _c=_npsVueCases(modeOf(appState.source), inst, modeOf(appState.target), appState.morphProgress/100); if(_c && _c.size) frets=Math.max(frets, ...[..._c].map(k=>+k.split(":")[1])); } }catch(e){}   // v1820 : la forme 3nps entière, même au-delà de la case 12 (Jérémy : « souvent on en perd »)
window._FB=frets; svg.classList.remove("board-zoom","board-decale");""")
r("if(frets>=15) svg.appendChild(el(\"circle\",{cx:boardX+14.5*fretW,cy:midY,r:6,fill:\"#565b6c\",opacity:0.7}));   // v1681",
"[15,17,19].forEach(f=>{ if(frets>=f) svg.appendChild(el(\"circle\",{cx:boardX+(f-0.5)*fretW,cy:midY,r:6,fill:\"#565b6c\",opacity:0.7})); });   // v1681, v1820")
r('const _fMax=(typeof _gridNtOn!=="undefined" && _gridNtOn) ? 15 : 12;','const _fMax=window._FB||12;')
r('N=5, max=(typeof _gridNtOn!=="undefined" && _gridNtOn)?15:12;\n const tous=[]','max=window._FB||12; let N=5;\n const tous=[]')
r(' const vus=forts.length ? forts : tous; if(!vus.length',' const nps=(typeof _npsVue!=="undefined" && _npsVue && tous.length);   // v1820 : en vue 3nps, le cadre prend toute la forme (6 ou 7 cases)\n if(nps){ const F=tous.map(x=>x.f).filter(f=>f>0); if(F.length) N=Math.max(5, Math.min(9, Math.max(...F)-Math.min(...F)+1)); }\n const vus=(nps || !forts.length) ? tous : forts; if(!vus.length')
r(' const w=paysage ? null : _boardZoomFenetre(svg); if(!w){',''' if(paysage && (window._FB||12)>12 && typeof _npsVue!=="undefined" && _npsVue){   // v1820 : couché, on garde 12 cases à l'écran, décalées vers la forme, numérotées
   const [,,W0,HT]=full.split(/\\s+/).map(Number), fw=(window._FW||50), a=window._FB-11, x0=46+(a-1)*fw-3, L=12*fw+6, NS="http://www.w3.org/2000/svg";
   svg.querySelectorAll(".bz-num").forEach(e=>e.remove());
   const nom=[...svg.querySelectorAll("text")].find(t=>t.getAttribute("fill")==="#f5c518" && +t.getAttribute("y")>HT-60), yb=nom?HT-44:HT; if(nom) nom.setAttribute("x", x0+L/2);
   for(let f=a; f<=window._FB; f++){ const t=document.createElementNS(NS,"text"); t.setAttribute("class","bz-num"); t.setAttribute("x",46+(f-0.5)*fw); t.setAttribute("y",yb+7); t.setAttribute("text-anchor","middle"); t.setAttribute("font-size","13"); t.setAttribute("fill","#9aa0ab"); t.textContent=f; svg.appendChild(t); }
   svg.classList.remove("board-zoom"); svg.classList.add("board-decale"); svg.setAttribute("viewBox", `${x0} 0 ${L} ${nom?HT:HT+12}`); return; }
 svg.classList.remove("board-decale");
 const w=paysage ? null : _boardZoomFenetre(svg); if(!w){''')
r('const full=(svg.classList.contains("board-zoom") && svg.dataset.vbFull)','const full=((svg.classList.contains("board-zoom") || svg.classList.contains("board-decale")) && svg.dataset.vbFull)')
r('>v1819 · 23/12</div>','>v1820 · 23/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
