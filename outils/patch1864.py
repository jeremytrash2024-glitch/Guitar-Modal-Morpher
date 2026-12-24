# python3 outils/patch1864.py — Triades & quartes : au toucher, les trois notes ensemble ou une à une (demande de Jérémy)
J=[('plaque:false,accord:false,','plaque:false,accord:false,une:false,'),
('f.midis.forEach((m,k)=>_melSon.note(m,.02+k*.03,1.8,-26));','f.midis.forEach((m,k)=>_melSon.note(m,.02+k*(M.une?.36:.03),M.une?k<2?.42:1.6:1.8,-26));'),
('b.setAttribute("aria-pressed",String(s===T.s0)); C.append(b); } }','b.setAttribute("aria-pressed",String(s===T.s0)); C.append(b); } const u=bouton(M.une?"Une à une":"Ensemble",()=>{ M.une=!M.une; garder(); u.textContent=M.une?"Une à une":"Ensemble"; if(joue) arreter(); if(L[i]) sonner(L[i]); },"Au toucher : les trois notes ensemble ou une à une"); u.id="qtUne"; C.append(u); }'),
('rang("Chaque forme",','rang("▶ joue chaque forme",'),
('plaque:M.plaque,accord:M.accord})','plaque:M.plaque,accord:M.accord,une:M.une})')]
C=[('#qtCordes{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:7px;}','#qtCordes{display:flex;gap:6px;} #qtPanel #qtCordes button{flex:1 1 0;} #qtPanel #qtCordes #qtUne{flex:0 0 80px;border-color:#6a2fb8;background:#1c1230;color:#d9b8ff;}')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
f('outils/tq1862/qt.js',J); f('outils/tq1862/qt.css',C); f('essai/complet.html',J+C+[('>v1863 · 24/12</div>','>v1864 · 24/12</div>')]); print('ok')
