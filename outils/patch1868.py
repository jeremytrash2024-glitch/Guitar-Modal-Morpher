# python3 outils/patch1868.py — Triades & quartes : électrique claire par défaut (son à part de Ma mélodie), notes qui sonnent, et la ligne sous le manche un peu plus grande
import re
D='window._melSon=(function(){\n  const SONS=[["nylon","Nylon"],["acier","Folk"],["piano","Piano"]], CLE="gmmMelSon",'
H=[(D,'window._sonFab=function(CLE,SONS,DEF){\n  const'),
('return SONS.some(x=>x[0]===s)?s:"nylon"; }catch(e){ return "nylon"; } })(), voix=[], jeton=0;','return SONS.some(x=>x[0]===s)?s:DEF; }catch(e){ return DEF; } })(), voix=[], jeton=0;'),
('return {note,taire,prete,choisir,regler,sons:SONS,son:()=>son};\n})();','return {note,taire,prete,choisir,regler,sons:SONS,son:()=>son};\n};\nwindow._melSon=_sonFab("gmmMelSon",[["nylon","Nylon"],["acier","Folk"],["piano","Piano"]],"nylon");')]
J=[('const d=E("div"); d.className="qt-l"; A.forEach(','const d=E("div"); d.className=A.length>3?"qt-l qt-w":"qt-l"; A.forEach('),
('.02+k*(M.une?.36:.03),M.une?k<2?.42:1.6:1.8,','.02+k*(M.une?.36:.03),2.3-k*(M.une?.3:0),'),
('M.une?b*.95:d+.1,','M.une?b*1.15:d+.1,'),
('window._qt=(function(){\n','window._qtSon=_sonFab("gmmQtSon",[["claire","Électrique"],["nylon","Nylon"],["acier","Folk"],["piano","Piano"]],"claire");\nwindow._qt=(function(){\n'),
('const s=E("span",null," → puis "+nom(g));','const s=E("span",null,"→ puis "+nom(g));'),
('aug(f)?", quarte augmentée":"");','aug(f)?", quarte augmentée":""," ");')]
C=[('#qtIci{grid-area:ici;height:19px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;text-align:center;font-size:min(14px,3.75vw);line-height:19px;color:#fff;}',
 '#qtIci{grid-area:ici;height:19px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;text-align:center;font-size:min(14px,3.75vw);line-height:19px;color:#fff;} @media (orientation:portrait) and (min-height:661px){ #qtPanel #qtIci{height:48px;font-size:17px;line-height:25px;} #qtIci b{font-size:19px;} #qtIci span{display:block;font-size:16px;line-height:22px;} }')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
f('outils/tq1862/qt.js',J); q='outils/tq1862/qt.js'; s=open(q,encoding='utf-8').read(); n=s.count('_melSon.'); s=s.replace('_melSon.','_qtSon.'); open(q,'w',encoding='utf-8').write(s)
f('outils/tq1862/qt.css',C)
P='essai/complet.html'; f(P,H+C+[('>v1867 · 24/12</div>','>v1868 · 24/12</div>')]); s=open(P,encoding='utf-8').read(); i=s.index('// v1862 — Triades & quartes'); k=s.index('</script>',i); s=s[:i]+open(q,encoding='utf-8').read()+s[k:]; open(P,'w',encoding='utf-8').write(s); print('ok',n)
