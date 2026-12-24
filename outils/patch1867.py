# python3 outils/patch1867.py — Triades & quartes : le bouton Ensemble / Une à une commande aussi ▶, même en cours de lecture (Jérémy : « le toggle ne fonctionne pas »)
import re
J=[('plaque:false,accord:false,une:false,','accord:false,une:true,'),
('d=M.plaque?2*b:b,','d=M.une?b:2*b,'),
('bas&&!M.plaque?','bas&&M.une?'),
('.02+j*(M.plaque?.028:b/3),M.plaque?d+.1:b*.95,-26)','.02+j*(M.une?b/3:.028),M.une?b*.95:d+.1,-26)'),
(' rang("▶ joue chaque forme",[[false,"Note par note"],[true,"Plaquée"]],M.plaque,v=>{ M.plaque=v; });',''),
('if(joue) arreter(); if(L[i]) sonner(L[i]); },"Au toucher : les trois notes ensemble ou une à une")','if(!joue&&L[i]) sonner(L[i]); },"Les trois notes ensemble ou une à une")'),
('plaque:M.plaque,accord:M.accord,','accord:M.accord,')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
f('outils/tq1862/qt.js',J); f('essai/complet.html',J+[('>v1866 · 24/12</div>','>v1867 · 24/12</div>')]); assert 'M.plaque' not in open('outils/tq1862/qt.js',encoding='utf-8').read(); print('ok')
