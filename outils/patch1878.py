# python3 outils/patch1878.py — Chromatismes : nappe +6 dB, au-dessus de la guitare comme dans Triades & quartes (Jérémy : « le pad n'est toujours pas assez fort ») ; nylon par défaut (son choix ; clé neuve, pour que l'ancien réglage ne reste pas)
J=[('_sonFab("gmmCrSon",[["claire","Électrique"],["nylon","Nylon"],["acier","Folk"],["piano","Piano"]],"claire")','_sonFab("gmmCrSon2",[["nylon","Nylon"],["claire","Électrique"],["acier","Folk"],["piano","Piano"]],"nylon")'),('.02,.2,"warm_pad"','.02,.41,"warm_pad"')]
def f(P,R):
    s=open(P,encoding='utf-8').read()
    for a,b in R: assert s.count(a)==1,(P,s.count(a),a); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
f('outils/chroma1876/cr.js',J); f('essai/complet.html',J+[('>v1877 · 25/12</div>','>v1878 · 25/12</div>')]); print('ok')
