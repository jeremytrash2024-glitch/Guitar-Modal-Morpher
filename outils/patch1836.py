# python3 outils/patch1836.py [base v1835] — le manche de l'Étude modale debout : un mode à la fois, une forme en grand (maquette B, choix de Jérémy) ; une étude s'ouvre toujours dans l'Étude modale
import sys
P=sys.argv[1] if len(sys.argv)>1 else 'essai/complet.html'
s=open(P,encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# où : tout l'Étude modale et ses sous-écrans, téléphone debout
r('try{ _npsVue=localStorage.getItem("gmmNpsVue")==="1"; }catch(e){}','''try{ _npsVue=localStorage.getItem("gmmNpsVue")==="1"; }catch(e){}
let _epGrand=true; try{ _epGrand=localStorage.getItem("gmmEpGrand")!=="0"; }catch(e){}   // v1836 : l'Étude debout, une forme en grand (ou tout le manche)
function _epDebout(){ try{ if(_activeGrid) return false; }catch(e){} const c=document.body.classList; let p=false; try{ p=window.matchMedia("(orientation: landscape)").matches; }catch(e){} return !p && c.contains("in-app") && !c.contains("grid-mode") && !c.contains("perf-on"); }
function _npsActif(){ return _epDebout() ? _epGrand : _npsVue; }''')
r('if(!_npsVue || !src || !src.formula) return null;','if(!_npsActif() || !src || !src.formula) return null;')
r('try{ if(_npsVue){ const _c=','try{ if(_npsActif()){ const _c=')
r('typeof _npsVue!=="undefined" && _npsVue && tous.length','typeof _npsVue!=="undefined" && _npsActif() && tous.length')
# la forme du second mode : celle qui tombe sous la même main que la forme du premier
r('  let P; try{ P=all3npsPositions(base, baseRoot); }catch(e){ return null; }\n  if(!P || !P.length) return null;\n  const moy=','''  let P; try{ P=all3npsPositions(base, baseRoot); }catch(e){ return null; }
  if(!P || !P.length) return null;
  if(_epDebout()){ const x=_epFormes(src,tgt,morph); if(!x) return null; const nS=inst.tunings.length, G=new Set(); (base===tgt && morph ? x.B : x.A).forEach((fr,k)=>fr.forEach(f=>G.add((nS-1-k)+":"+f))); return G; }   // v1836
  const moy=''')
r('function _npsVueCases(src, inst, tgt, p){','''function _epFormes(src,tgt,morph){   // v1836
  try{ const PA=all3npsPositions(src,effSrcRoot()); if(!PA || !PA.length) return null; const n=PA.length, i=_npsForme===null ? 0 : ((_npsForme%n)+n)%n, moy=fr=>{ const a=fr.flat(); return a.reduce((x,y)=>x+y,0)/a.length; };
    _npsDerniere={n, i, auto:0, par:src.formula.length>=7?3:2}; const A=PA[i].frets; if(!morph) return {A, B:A};
    const PB=all3npsPositions(tgt,effTgtRoot()), c=moy(A); if(!PB || !PB.length) return {A, B:A}; let b=PB[0], d=1e9; PB.forEach(q=>{ const e=Math.abs(moy(q.frets)-c); if(e<d-1e-6){ d=e; b=q; } }); return {A, B:b.frets}; }catch(e){ return null; } }
function _epFenetre(){   // le même cadre pour les deux modes : seules les pastilles bougent
  if(!_epGrand) return {a:1, n:12};
  const morph=refVal(appState.source)!==refVal(appState.target) || effSrcRoot()!==effTgtRoot(), x=_epFormes(modeOf(appState.source),modeOf(appState.target),morph); if(!x) return {a:1, n:12};
  const F=x.A.flat().concat(x.B.flat()), lo=Math.max(1,Math.min(...F)), hi=Math.max(...F); return {a:lo, n:Math.max(5,hi-lo+1), vide:F.includes(0)}; }
function _npsVueCases(src, inst, tgt, p){''')
r('try{ if(_npsActif()){ const _c=','try{ if(_epDebout() && _epGrand){ const w=_epFenetre(); frets=Math.max(12,w.a+w.n-1); } if(_npsActif()){ const _c=')
r(' const g0=(typeof _activeGrid!=="undefined" && _activeGrid) || null; if(!svg ||',' if(_epDebout()) return _epFenetre();   // v1836\n const g0=(typeof _activeGrid!=="undefined" && _activeGrid) || null; if(!svg ||')
i=s.index('window._FW=(!p && typeof _activeGrid'); j=s.index(') ? 80 : 50; }catch(e){',i)
s=s[:i]+'window._FW=(_epDebout() ? _epGrand : '+s[i+len('window._FW=('):j]+s[j:]
# pastilles plus grosses : de la place à gauche et au-dessus des numéros
r('const x0=(w.a===1) ? 0 : boardX','const _eg=_epDebout() && _epGrand, x0=(w.a===1) ? (_eg?-5:0) : boardX')
r('const H0=yb+14;','const H0=yb+(_eg?30:14);')
# un seul mode, bleu et orange
r('const _paysSeul=!_perfSeul && document.body.classList.contains("ep-pays");','const _epD=_epDebout();   // v1836\nconst _paysSeul=!_perfSeul && (_epD || document.body.classList.contains("ep-pays"));')
r('const _paysAccent=_paysSeul && window._epOnglet!==4','const _paysAccent=_paysSeul && (_epD || window._epOnglet!==4')
r('&& !(typeof backingOn!=="undefined" && backingOn);\nif((_perfSeul','&& !(typeof backingOn!=="undefined" && backingOn));\nif((_perfSeul')
r('if(_paysAccent && !(inS&&inT)){ if(p<50){','if(_paysAccent && !(inS&&inT)){ if(_epD){ fill="#ff8a2b"; stroke="#ff8a2b"; } else if(p<50){')
r('"font-weight":"700",fill:"#ffffff","font-family":"inherit",opacity:textOpacity});\nt.textContent=label;\ng.appendChild(t);\ng.addEventListener("click",()=>{\nif(sustainOn){','"font-weight":"700",fill:(_epD && fill==="#ff8a2b")?"#2b1200":"#ffffff","font-family":"inherit",opacity:textOpacity});\nt.textContent=label;\ng.appendChild(t);\ng.addEventListener("click",()=>{\nif(sustainOn){')
r('try{ _boardZoom(); }catch(e){}   // v1704','try{ _boardZoom(); }catch(e){} try{ if(window._epManche) window._epManche.maj(); }catch(e){}   // v1836   // v1704')
# une étude s'ouvre toujours dans l'Étude modale
i=s.index('const enGrille=document.body.classList.contains("grid-mode");'); j=s.index('appState.root=study.root;',i)
s=s[:i]+'document.body.classList.remove("onglet-sans-manche"); applyHomeChoice("study");   // v1835 : avant la chaîne, l\'Étude modale remet d\'abord celle de la dernière fois ; v1836 : toujours, d\'où qu\'on vienne\n'+s[j:]
i=s.index('if(enGrille){ window.scrollTo(0,0); return; }'); j=s.index('}, 80);\n}',i)
s=s[:i]+'window.scrollTo(0,0);\n}'+s[j+len('}, 80);\n}'):]
k=s.rindex('</body>'); s=s[:k]+'<style>'+open('outils/manche1836/me.css',encoding='utf-8').read()+'</style>\n<script>\n'+open('outils/manche1836/me.js',encoding='utf-8').read()+'</script>\n'+s[k:]
r('>v1835 · 23/12</div>','>v1836 · 23/12</div>')
open(P,'w',encoding='utf-8').write(s); print('ok')
