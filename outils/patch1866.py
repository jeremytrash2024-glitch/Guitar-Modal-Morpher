# python3 outils/patch1866.py — Triades & quartes debout : un manche aux proportions d'un manche, comme couché (demande de Jérémy)
J=[('R=Math.min(17,(H-40)/(n-1)/2+3,(W-46)/(b-a+1+(vide?1.4:0))*.77), x0=30+(vide?2*R+2:0), fw=(W-x0-4)/(b-a+1), y0=R+4, dy=(H-y0-R-20)/(n-1), X=q=>q===0?28+R:','x0=vide?40:30, fw=(W-x0-4)/(b-a+1), R=Math.min(17,(H-40)/(n-1)/2+3,fw*.6), dy=Math.min((H-2*R-28)/(n-1),fw*1.18), y0=R+4+Math.max(0,(H-2*R-28-dy*(n-1))/2), X=q=>q===0?R+3:'),
('y="${H-3}"','y="${Y(0)+R+20}"')]
C=[('#qtManche{grid-area:manche;min-height:0;}','#qtManche{grid-area:manche;min-height:0;} @media (orientation:portrait){ #qtManche{margin:0 -10px 0 -12px;} }')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
f('outils/tq1862/qt.js',J); f('outils/tq1862/qt.css',C); f('essai/complet.html',J+C+[('>v1865 · 24/12</div>','>v1866 · 24/12</div>')]); print('ok')
