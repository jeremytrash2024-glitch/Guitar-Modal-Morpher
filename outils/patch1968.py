# python3 outils/patch1968.py [base v1967] — v1968 : La croche volée ouvre doucement (Jérémy : « l'autre démarre trop vite »). Mesuré sur la v1966 : la basse partait tout de suite dans le riff, batterie et guitare pleines au bout de 4 s, synthé à 8 s.
# Ajout de quatre accords de deux mesures avant le riff (32 temps, 16,5 s) : la chanson, une note par temps, guitare claire et nappe seules, sans batterie ; la basse n'arrive qu'au troisième. Le Fa maj7 retombe sur le Mi du riff. Puis la basse seule, puis la guitare avec une batterie légère, et le groupe entier seulement avec le synthé (24 s). Le reste ne bouge pas.
import sys; sys.path.insert(0,'outils')
from patch1965 import *
def cal(n,nap,mel,ba,*T):
    """deux mesures : quatre notes qui montent, une par temps, puis l'accord qui respire ; mel = [notes MIDI de la montée], variantes par tour"""
    a,b,c,d=mel
    M1=["0n7@%d*.95 1n6@%d*.7 2n5@%d*.8 3n4.6@%d*1"%(a,b,c,d),"0n7@%d*.95 1n6@%d*.7 2n5@%d*.8 3n4.6@%d*1"%(a,c,b,d),"0n7@%d*.95 .5n6@%d*.6 1n5.5@%d*.7 2n5.5@%d*1"%(a,b,c,d)]
    M2=["1n2.8@%d*.6 2n1.9@%d*.65"%(b,c),"1n2.8@%d*.65 2.5n1.4@%d*.6"%(c,b),"1n2.8@%d*.6 2n1.9@%d*.65 3n.9@%d*.55"%(b,c,b)]
    return (n,8,"progVide",nap,[[[h[:4]+[round(h[4]*1.7,2)] for h in mes(m)] for m in (M1[t],M2[t])] for t in range(3)],[B(x) for x in ba],T)
# la grille sait écrire plusieurs mesures par accord
def ecrire2(L,K,V):
    ph=[[],[],[]]; ch=[]; t0=0
    for n,d,gr,nap,g3,b3,T in L:
        for t in range(3): ph[t]+=[[z[1],round(t0+z[0],3),z[2]]+z[3:] for z in P(T[t][0])]
        t0+=d; r=[x if isinstance(x[0][0],list) else [x] for x in g3]
        ch.append('{name:"%s",beats:%g,%svoicing:"%s",scale:"%s",groove:"%s",%s%snappeDb:%d,%s}'%(n,d,'sig:3.5,' if d==3.5 else '',V[n],K,gr,''.join('riff%s:%s,'%(['','2','3'][t],j(r[t])) for t in range(3)),''.join('basseLigne%s:%s,'%(['','2','3'][t],j(b3[t])) for t in range(3)),nap,','.join('soloEcrit%s:%s'%(['','2','3'][t],j(P(T[t][1]))) for t in range(3))))
    return ph,ch,t0
RIEN=("0,0,x 4,0,x",)*3   # chaque mesure a son événement, sinon l'app y rejoue la fondamentale
def B(t): return [[(float(y) if '.' in y else int(y)) if y!='x' else 'x' for y in x.split(',')] for x in t.split()]
DOUX=[cal("Am7",3,(45,60,64,69),RIEN,("",""),("4 C6 3.8 v",""),("","4 A5 3.8 v")),
 cal("Cmaj7",3,(48,59,64,67),RIEN,("",""),("4 G5 3.8 v",""),("","4 B5 1|5 G5 1|6 E5 1.9 v")),
 cal("G",3,(43,59,62,67),("0,0,3.8 4,0,3.8","0,0,3.8 4,7,1.8 6,0,1.8","0,0,5.8 6,4,1.8"),("",""),("4 D5 1|5 G5 1|6 B5 1.9 v",""),("","4 D6 3.8 v")),
 cal("Fmaj7",3,(53,60,64,69),("0,0,3.8 4,0,3.8","0,0,3.8 4,7,1.8 6,0,1.8","0,0,5.8 6,2,1.8"),("",""),("4 C6 3.6 v",""),("","4 C6 1|5 B5 1|6 A5 1.9 v"))]
f=lambda x:(x[0],x[1],"progVoleDoux7" if x[1]==3.5 else "progVoleDoux")+x[3:]
L2=DOUX+L[:2]+[f(L[2]),f(L[3])]+L[4:]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-croche-volee"; ph,ch,t0=ecrire2(L2,K,V); assert t0==131.5
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]
    a=g.index('\nphrase:'); g=g[:a]+'\nphrase:%s,\nphrase2:%s,\nphrase3:%s,\nchords:[%s]}'%(j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
    g=rep(g,'/* v1965 : réécrite en Prog, deux thèmes */','/* v1965 : réécrite en Prog, deux thèmes ; v1968 : ouverture calme */')
    g=rep(g,'desc:"Le geste : le riff, basse et guitare ensemble, sur Mi m7 (case 7) puis Fa maj7, l\'index une case plus haut.','desc:"Ça commence doucement : la chanson, une note par temps. Puis le riff, basse et guitare ensemble, sur Mi m7 (case 7) et Fa maj7, l\'index une case plus haut.')
    s=s[:i]+g+s[k:]
    s=rep(s,'\nprogVole7:{label:','''
progVoleDoux:{label:"🌀 Prog, la croche volée, léger", hidden:true, kit:"rock", drum:{kick:[[0,.7],[2,.6]],snare:[],hihat:[[1,.4],[3,.4]]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1968
progVoleDoux7:{label:"🌀 Prog, la croche volée, léger 7/8", hidden:true, kit:"rock", mesure:3.5, drum:{kick:[[0,.7],[2,.6]],snare:[[2.5,.35],[2.75,.45],[3,.6],[3.25,.75]],hihat:[[1,.4]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
progVole7:{label:''')
    s=rep(s,'["power","progVole ','["power","progVoleDoux progVoleDoux7 progVole '); s=rep(s,'progVole:"guitar", ','progVole:"guitar", progVoleDoux:"guitar", progVoleDoux7:"guitar", ')
    s,n=re.subn(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s); assert n==1
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1968 : La croche volée ouvre doucement, la chanson d\'abord, le riff ensuite"],   // v1968\n'%ID)
    s=rep(s,'>v1967 · 31/12</div>','>v1968 · 31/12</div>')
    open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',re.search(r'desc:"([^"]*)',g)[1].__len__())
