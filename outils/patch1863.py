# python3 outils/patch1863.py — Triades & quartes : la nappe monte, la guitare baisse (Jérémy : « la guitare est trop forte comparée à la nappe »)
R=[('.02+k*.03,1.8,-23)','.02+k*.03,1.8,-26)'),(':b*.95,-23)',':b*.95,-26)'),('.01,1.4,-23)','.01,1.4,-26)'),('M.accord?.42:[.55,.13,.5,.12][k]','M.accord?.6:[.88,.21,.8,.19][k]')]
for P in ('essai/complet.html','outils/tq1862/qt.js'):
    s=open(P,encoding='utf-8').read()
    for a,b in R+([('>v1862 · 24/12</div>','>v1863 · 24/12</div>')] if P.startswith('essai') else []):
        assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
print('ok')
