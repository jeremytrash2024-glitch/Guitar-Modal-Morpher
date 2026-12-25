# python3 outils/patch1877.py — Chromatismes : guitare trop forte et « mauvaise » (Jérémy) → −8 dB, la guitare de Triades & quartes (sans le grave gonflé), notes liées, nappe baissée, et le son au choix
J=[('joue?"■ Arrêter":"▶ Jouer"','joue?"■ Stop":"▶ Jouer"'),
('window._crSon=_sonFab("gmmCrSon",[["claire","Électrique"]],"claire",true);','window._crSon=_sonFab("gmmCrSon",[["claire","Électrique"],["nylon","Nylon"],["acier","Folk"],["piano","Piano"]],"claire");'),
('<button type="button" id="crJouer"></button><button type="button" id="crMoins"','<button type="button" id="crJouer"></button><select id="crSon" aria-label="Son"></select><button type="button" id="crMoins"'),
('L[i].chroma?-24.5:-22','L[i].chroma?-32:-30'),
('.02,.25,"warm_pad"','.02,.2,"warm_pad"'),
('i===14?2.4:.95]','i===14?2.4:1.1]'),
('[[g,0,.5],[g+1,.5,.5],[g+2,1,2.2]]','[[g,0,.58],[g+1,.5,.58],[g+2,1,2.2]]'),
('i===14?2.4:.5])}','i===14?2.4:.58])}'),
('note(g+k,.04+k*T/2,k===2?1.3:T/2)','note(g+k,.04+k*T/2,k===2?1.3:T*.58)'),
('  $("crManche").addEventListener("click"','  _crSon.sons.forEach(x=>$("crSon").append(new Option(x[1],x[0]))); $("crSon").value=_crSon.son(); $("crSon").addEventListener("change",e=>{ _crSon.regler(e.target.value).then(ok=>{ if(ok&&!joue&&vu) geste(); }); });   // un son choisi s\'entend tout de suite\n  $("crManche").addEventListener("click"')]
C=[('#crBas{grid-area:b;display:grid;grid-template-columns:minmax(0,1fr) 48px 62px 48px;','#crBas{grid-area:b;display:grid;grid-template-columns:minmax(0,1fr) 88px 42px 54px 42px;'),
('#crTete{grid-area:t;','#crPanel #crBas #crSon{padding:0 4px;background-image:none;text-align:center;text-align-last:center;font-size:13px;} #crTete{grid-area:t;'),
('#crBas{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;align-self:end;} #crJouer{grid-column:1/-1;}','#crBas{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;align-self:end;} #crJouer{grid-column:1/3;}')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
f('outils/chroma1876/cr.js',J); f('outils/chroma1876/cr.css',C)
f('essai/complet.html',J+C+[('>v1876 · 25/12</div>','>v1877 · 25/12</div>')]); print('ok')
