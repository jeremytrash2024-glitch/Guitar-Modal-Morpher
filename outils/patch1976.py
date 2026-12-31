# python3 outils/patch1976.py [base v1975] — v1976 : « Descente phrygienne », guitare rythmique funk (idée de Jérémy : « Je me demande si avec la guitare rythmique en rythme funk pour descente phrygienne ça sonnerait pas encore mieux »).
# Coups secs dans les trous du galop de la basse, un seul par mesure qui sonne, quatre mesures différentes ; l'ouverture et le pont clair restent en arpèges. Moteur : riff « k », le coup net [temps, "k", durée, 1 = vers le haut, force], toutes les cordes s'arrêtent ensemble.
import sys; sys.path.insert(0,'outils')
from patch1973 import *
FK=["0k.2@0*1 1.25k.17@1*.75 1.5k.2@0*.95 2.25k.17@1*.75 3.25k.17@1*.8 3.5k.45@0*1.05",
    "0k.2@0*1 .25k.17@1*.7 1.5k.5@0*1 2.25k.17@1*.75 3.5k.2@0*.95 3.75k.17@1*.75",
    ".25k.17@1*.8 1.25k.17@1*.75 1.5k.2@0*1 1.75k.17@1*.7 2.25k.17@1*.8 3.25k.2@0*.9 3.5k.45@0*1",
    "0k.45@0*1.05 1.25k.17@1*.75 1.5k.2@0*.95 1.75k.17@1*.7 3.25k.17@1*.8 3.5k.2@0*1 3.75k.17@1*.75"]
FL=["0k.2@0*1.05 .75k.17@1*.75 1.5k.45@0*1 2.75k.17@1*.75 3.25k.17@1*.8","0k.45@0*1 1.25k.17@1*.75 1.5k.2@0*.95 2.5k.2@0*.9 3.75k.17@1*.8","0k.2@0*1.05 .75k.17@1*.75 1.25k.17@1*.7 1.5k.2@0*.95 2.5k.45@0*1"]   # demi-temps : plus d'air
def funk(L):
    o=[]; n=0
    for i,x in enumerate(L):
        if x[2] in ("metalGalop","metalGalopLeger","metalDemi"):
            P_=FL if x[2]=="metalDemi" else FK; m=x[1]//4
            o.append(x[:4]+([[[h[:4]+[round(h[4]*FORCE,2)] for h in mes(P_[(n+q+t)%len(P_)])] for q in range(m)] for t in range(3)],)+x[5:]); n+=m
        else: o.append(x)
    return o
FORCE=1.25; A3=funk(A2)
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-heavy-phrygien"; ph,ch,t0=ecrire3(A3,K,V); assert t0==204,t0
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; a=g.index('\nchords:'); g=g[:a]+'\nchords:[%s]}'%',\n'.join(ch)
    g=rep(g,'v1973 : solo en Si phrygien, retour en sept marches */','v1973 : solo en Si phrygien, retour en sept marches ; v1976 : guitare funk */'); s=s[:i]+g+s[k:]
    s=rep(s,'    if(typ==="b" || typ==="h" || typ==="n"){','    if(typ==="k"){   /* v1976 — coup net : les cordes partent presque ensemble et s\'arrêtent toutes au même instant ; idx 1 = vers le haut, trois cordes aiguës */\n      const up=(idx|0)===1, cs=up ? _asc.slice(-3).reverse() : _asc.slice(-4), tot=Math.max(0.07,(dur||0.2)*beatSec), v=vel(up?0.46:0.54,beat)*fo; _coupNet=true; _coupNetRel=0.03; try{ cs.forEach((m,i)=>playGuitarMidi(m, Math.max(0.04,tot-0.03-i*0.004), Math.max(0.08,t0)+i*0.004, v*(1-i*0.04))); } finally{ _coupNet=false; } return; }\n    if(typ==="b" || typ==="h" || typ==="n"){')
    s=nouveaute(s,ID,"v1976 : Descente phrygienne, guitare rythmique funk, coups secs dans les trous du galop",1976)
    s=rep(s,'>v1975 · 31/12</div>','>v1976 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
