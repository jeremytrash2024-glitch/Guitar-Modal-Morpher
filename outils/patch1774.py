import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1774 — guitare qui coupe net, 6 grilles choisies par Jérémy. coupsNets.part = part de temps maximale d'un coup sec (0,24 par défaut) :
# à 132 et 152, 0,24 temps ne laisserait que ~0,1 s, l'attaque seule.
rep('>v1773 · 21/12</div>','>v1774 · 22/12</div>')
rep('Math.min(_cn.sec, 0.24*beatSec)','Math.min(_cn.sec, (_cn.part||0.24)*beatSec)')
NV=[("fus-stern-trois-notes-lam","{sec:0.16, part:0.3, tient:0, temps:0.8}","Fusion"),("fus-carlton-blues","{sec:0.14, tient:0, temps:0.85}","Fusion"),
    ("fus-carlton-triton","{sec:0.14, tient:0, temps:0.85}","Fusion"),("fus-side-slip-la","{sec:0.16, part:0.3, tient:0, temps:0.8}","Fusion"),
    ("jz-blues-fa","{sec:0.14, part:0.34, tient:0, temps:0.8}","Jazz"),("jz-wes-solmineur","{sec:0.14, part:0.34, tient:0, temps:0.8}","Jazz")]
for i,c,f in NV: rep('{id:"%s",'%i,'{id:"%s", coupsNets:%s,'%(i,c))
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n'+''.join('["%s","v1774 : la guitare coupe net, seul le premier temps de l\'accord sonne (%s)"],   // v1774\n'%(i,f) for i,_,f in NV))
open(p,'w',encoding='utf-8').write(s); print("ok")
