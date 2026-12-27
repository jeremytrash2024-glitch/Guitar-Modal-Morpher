# python3 outils/patch1915.py [base v1914] — v1915 : accords augmentés, la pastille dit #5 (elle disait b6). Vu en livrant « Deux doigts, quatre accords » ; Jérémy : « Oui, bien vu. »
# Un seul endroit décide : _degSur12. Le nom de l'accord d'abord (aug, +, #5 → #5 ; alt, b13, b6 → inchangé), sinon ses notes : tierce majeure, pas de quinte juste, pas de b7 → #5.
import sys; sys.path.insert(0,'outils')
from recette import *
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
s=rep(s,'const SEMITONE_DEGREE_LABELS=["R","b2","2","b3","3","4","b5","5","b6","6","b7","7"];','''const SEMITONE_DEGREE_LABELS=["R","b2","2","b3","3","4","b5","5","b6","6","b7","7"];
function _degSur12(semi, S, nom){   // v1915 — le degré d'une note lue sur un accord : la quinte augmentée s'écrit #5, pas b6
const d=((semi%12)+12)%12, n=String(nom||"");
if(d===8 && (/aug|\\+|#5/.test(n) || (!/alt|b13|b6/.test(n) && S && S.has(4) && !S.has(7) && !S.has(10)))) return "#5";
return SEMITONE_DEGREE_LABELS[d]; }''')
a='lblTxt=SEMITONE_DEGREE_LABELS[((notePc-opts.rolesRootPc)%12+12)%12];'; assert s.count(a)==2
s=s.replace(a,'lblTxt=_degSur12(notePc-opts.rolesRootPc, _S12, opts.nomRole);')
s=rep(s,'const hlPc = (opts.highlightPc!==undefined && opts.highlightPc!==null) ? opts.highlightPc : null;\nvoicing.forEach((v,s)=>{\nconst x=padSideLeft+s*colGap;','''const hlPc = (opts.highlightPc!==undefined && opts.highlightPc!==null) ? opts.highlightPc : null;
const _S12=(colorTuning && opts.rolesRootPc!==undefined && opts.rolesRootPc!==null) ? new Set(voicing.map((v,s)=>(v.fret===null||v.fret===undefined)?null:((colorTuning[s]+v.fret-opts.rolesRootPc)%12+12)%12).filter(x=>x!==null)) : null;   // v1915 : les notes de l'accord, vues de sa fondamentale
voicing.forEach((v,s)=>{
const x=padSideLeft+s*colGap;''')
s=rep(s,'cmLabelMode:_diagLabelMode(),\nrolesRootPc:_cr?_cr.pc:null','cmLabelMode:_diagLabelMode(),\nnomRole:c.name,   // v1915\nrolesRootPc:_cr?_cr.pc:null')
s=rep(s,'(_fbA.joue && _semi===1) ? "b9" : SEMITONE_DEGREE_LABELS[_semi]);','(_fbA.joue && _semi===1) ? "b9" : _degSur12(_semi, new Set([..._fbA.pcs].map(p=>((p-_fbA.rootPc)%12+12)%12)), _fbA.nom));')
s=rep(s,'>v1914 · 27/12</div>','>v1915 · 27/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
