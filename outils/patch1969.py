# python3 outils/patch1969.py [base v1968] — v1969 : La croche volée, la basse fait le rythme (Jérémy : « C'est mieux mais la basse a trop de notes. À la place, plus de rythme serait mieux je pense »).
# Avant : elle doublait le riff de la guitare, 9 ou 10 notes par mesure sur 6 ou 7 hauteurs, avec de grands sauts. Maintenant : la fondamentale répétée avec la grosse caisse, l'octave en accent, des silences ; 4 à 6 coups par mesure, trois hauteurs au plus. Dans la mesure de sept croches elle se tait à la fin : on entend le trou. La guitare garde le riff ; au départ, un charleston marque les temps sous la basse seule.
import sys; sys.path.insert(0,'outils')
from patch1968 import *
Q8=[("0,0,.55 .75,0,.2 1.5,12,.3 2,0,.55 2.75,0,.2 3.5,7,.35","0,0,.55 .75,0,.2 1.5,12,.3 2,0,.55 2.75,0,.2"),   # 1er tour : quatre temps, sept croches
    ("0,0,.35 .5,0,.2 1.5,0,.3 2,0,.55 2.75,12,.3 3.5,0,.35","0,0,.35 .5,0,.2 1.5,0,.3 2,0,.55 2.75,12,.3"),
    ("0,0,.55 .75,0,.2 1.5,12,.3 2.5,0,.2 2.75,0,.2 3.5,7,.35","0,0,.55 .75,0,.2 1.5,12,.3 2.5,0,.2 2.75,0,.3")]
LG={'c1':("0,0,1.3 1.5,0,.6 2.5,0,1.3","0,0,1.3 1.5,0,.6 2.5,0,.4 3,Q,.8","0,0,1.3 1.5,0,.3 2.5,0,1.3"),
    'c2':("0,0,.9 1.5,0,.4 2.5,0,.4 3.5,Q,.4","0,0,.9 1.5,0,.4 2,Q,.4 2.5,0,.4 3.5,0,.4","0,0,.4 .5,0,.4 1.5,0,.4 2.5,0,.4 3.5,Q,.4")}
def neuve(k,x):
    n,d,gr,nap,g3,b3,T=x
    if k in (4,5): gr="progVoleTic"
    if k>=4 and ("progVole" in gr): b3=[B(Q8[t][1 if d==3.5 else 0]) for t in range(3)]
    elif gr=="progLarge": b3=[B(z.replace('Q','-5' if n[0] in 'CD' else '7')) for z in LG['c1' if k<16 else 'c2']]
    return (n,d,gr,nap,g3,b3,T)
L3=[neuve(k,x) for k,x in enumerate(L2)]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-croche-volee"; ph,ch,t0=ecrire2(L3,K,V); assert t0==131.5
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; a=g.index('\nchords:'); g=g[:a]+'\nchords:[%s]}'%',\n'.join(ch)
    g=rep(g,'v1968 : ouverture calme */','v1968 : ouverture calme ; v1969 : la basse fait le rythme */')
    g=rep(g,'Puis le riff, basse et guitare ensemble, sur Mi m7','Puis le riff à la guitare, la basse au rythme, sur Mi m7')
    s=s[:i]+g+s[k:]
    s=rep(s,'\nprogVoleDoux:{label:','\nprogVoleTic:{label:"🌀 Prog, le charleston compte", hidden:true, kit:"rock", drum:{kick:[],snare:[],hihat:[[0,.4],[1,.55],[2,.4],[3,.55]]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1969\nprogVoleDoux:{label:')
    s=rep(s,'["power","progVoleDoux ','["power","progVoleTic progVoleDoux '); s=rep(s,'progVoleDoux:"guitar", ','progVoleDoux:"guitar", progVoleTic:"guitar", ')
    s,n=re.subn(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s); assert n==1
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1969 : La croche volée, la basse a moins de notes et plus de rythme"],   // v1969\n'%ID)
    s=rep(s,'>v1968 · 31/12</div>','>v1969 · 31/12</div>')
    open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
