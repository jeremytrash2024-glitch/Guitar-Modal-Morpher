# python3 outils/patch1973.py [base v1972] — v1973 : « Descente phrygienne », plus de balayages et de tapping, et un nouvel endroit (Jérémy : « Pas assez. Il faut aussi essayer de faire en sorte que les grilles ne tournent pas trop vite en rond »).
# Compté sur la v1972 : la suite Si m La Sol revenait quatre fois par tour. Ajouts : 1. un solo de 64 temps une quarte plus haut, en Si phrygien : le même escalier, une corde plus haut (cases 7, 5, 3, 2 sur la corde de La : Mi m, Ré, Do, Si m) ; 2. le retour descend sept marches d'affilée, Mi m Ré Do Si m La Sol Fa# m, au lieu de trois. 102 s par tour au lieu de 64, trois tours différents.
import sys; sys.path.insert(0,'outils')
from patch1972 import *
SW["C"]="G3 C4 G4 C5 E5 G5"; HAUT["C"]="C6"
V.update({"Em'":"x-7-9-9-8-x","D'":"x-5-7-7-7-x","C'":"x-3-5-5-5-x","Bm'":"x-2-4-4-3-x","G^":"x-10-12-12-12-x","A^":"x-12-14-14-14-x"})
def ecrire3(L,K,V):
    """comme ecrire2 ; un nom suivi de ' est en Si phrygien, de ^ un autre doigté du même accord"""
    ph=[[],[],[]]; ch=[]; t0=0
    for n,d,gr,nap,g3,b3,T in L:
        for t in range(3): ph[t]+=[[z[1],round(t0+z[0],3),z[2]]+z[3:] for z in P(T[t][0])]
        t0+=d; r=[x if isinstance(x[0][0],list) else [x] for x in g3]
        ch.append('{name:"%s",beats:%g,voicing:"%s",scale:"%s",groove:"%s",%s%snappeDb:%d,%s}'%(n.rstrip("'^"),d,V[n],"B:2" if "'" in n else K,gr,''.join('riff%s:%s,'%(['','2','3'][t],j(r[t])) for t in range(3)),''.join('basseLigne%s:%s,'%(['','2','3'][t],j(b3[t])) for t in range(3)),nap,','.join('soloEcrit%s:%s'%(['','2','3'][t],j(P(T[t][1]))) for t in range(3))))
    return ph,ch,t0
def U(n,t): return vite(t,SW[n])
def D_(n,t): return vite(t,inv(n))
def dbl(t,notes): return '|'.join('%g %s .24'%(t+i*.25,n) for i,n in enumerate(notes.split()))   # doubles croches du synthé
def J(*x): return '|'.join(y for y in x if y)
def haut12(t): return ' '.join(','.join([a,str(12-int(b)) if b in('0','12') else str(int(b)+5),c]) for a,b,c in (x.split(',') for x in t.split()))   # Mi m : part du Mi du haut, pour que la basse descende vraiment
def grave(n): return (lambda x:x.replace(',12,',',-5,')) if n[0]=='D' else (lambda x:x)   # Ré : la quinte du dessous, l'octave serait trop haute
DB="0,0,1.2 1.5,0,1.2 3,0,.8"; DC="0,0,1.2 1.5,0,.4 2,0,.9 3,0,.8"; DD="0,0,.4 .5,0,.8 1.5,0,1.2 3,0,.4 3.5,0,.4"
def b8(f=lambda x:x): return [B(f(a)+' '+plus4(f(b))) for a,b in ((DB,DC),(DC,DD),(DD,DB))]
def b4(f=lambda x:x): return [B(f(x)) for x in (GA,GB,GC)]
def l8(n,r,*T,nap=0): return (n,8,"metalDemi",nap,tours(r,1),b8(haut12 if n[0]=='E' else grave(n)),T)
def l4(n,r,*T,nap=1): return (n,4,"metalGalop",nap,tours(r),b4(haut12 if n[0]=='E' else grave(n)),T)
TB={"Em":("G5 B4 E5","B5 E5 G5"),"D":("F#5 A4 D5","A5 D5 F#5"),"C":("E5 G4 C5","G5 C5 E5")}   # tapping : l'index cases 7, 5, 3, puis plus haut
SOLO=[
 l8("Em'",0,("",J("0 E5 1|1 G5 1|2 B5 1.9 v",U("Em",4),"5 E6 2.8 v")),(J("0 B5 1.5 v|1.5 A5 .5|2 G5 .5|2.5 F#5 .5|3 E5 .9 v",dbl(4,"E5 G5 B5 E6 D6 B5 G5 E5"),"6 G5 1.8 v"),""),("4 G5 3.6 v",J(tape(0,TB["Em"][0],4),tape(2,TB["Em"][1],4),"4 B5 3.6 v"))),
 l8("D'",1,("",J("0 D6 1|1 C6 .5|1.5 B5 .5|2 A5 1.9 v",U("D",4),"5 D6 2.8 v")),(J("0 A5 1.5 v|1.5 G5 .5|2 F#5 .5|2.5 E5 .5|3 D5 .9 v",dbl(4,"D5 F#5 A5 D6 C6 A5 F#5 D5"),"6 F#5 1.8 v"),""),("4 F#5 3.6 v",J(tape(0,TB["D"][0],4),tape(2,TB["D"][1],4),"4 A5 3.6 v"))),
 l8("C'",2,("",J(U("C",0),D_("C",1),"2 G5 1.9 v",tape(4,TB["C"][0],4),"6 E5 1.8 v")),("",J(U("C",0),"1 C6 .9 v|2 B5 .5|2.5 A5 .5|3 G5 .9 v",U("C",4),D_("C",5),"6 E5 1.8 v")),("4 E5 3.6 v",J(tape(0,TB["C"][0],4),tape(2,TB["C"][1],4),"4 G5 3.6 v"))),
 l8("C'",0,("",J(tape(0,TB["C"][0],2),tape(1,TB["C"][1],2),tape(2,"C6 E5 G5",4),"4 F#6 3.5 v")),(J(dbl(0,"C5 E5 G5 C6 D5 F#5 A5 D6 E5 G5 B5 E6"),"3 F#6 4.6 v"),"4 A5 3.6 v"),("4 A5 3.6 v",J(tape(0,"C6 E5 G5",4),U("C",2),D_("C",3),"4 F#5 3.6 v")),nap=1),
 l4("Em'",1,("",J(U("Em",0),D_("Em",1),"2 G5 1.9 v")),("0 E5 .5|.5 G5 .5|1 B5 .9 v",J(U("Em",2),"3 E6 .9 v")),("1 B5 2.8 v",J(U("Em",0),"1 E6 2.8 v"))),
 l4("D'",2,("",J(U("D",0),D_("D",1),"2 F#5 1.9 v")),("0 D5 .5|.5 F#5 .5|1 A5 .9 v",J(U("D",2),"3 D6 .9 v")),("1 A5 2.8 v",J(U("D",0),"1 D6 2.8 v"))),
 l4("C'",0,("",J(U("C",0),D_("C",1),"2 E5 1.9 v")),("0 C5 .5|.5 E5 .5|1 G5 .9 v",J(U("C",2),"3 C6 .9 v")),("1 G5 2.8 v",J(U("C",0),"1 C6 2.8 v"))),
 l4("Bm'",1,("0 D6 3.6 v","0 F#5 3.6 v"),("0 F#5 3.6 v","0 D5 3.6 v"),("1 D5 2.8 v",J(D_("Bm",0),"1 F#5 2.8 v")),nap=2),
 l4("Em'",2,("2 E6 1.9 v",J(tape(0,TB["Em"][0],4),"2 G5 1.9 v")),("2 G5 1.9 v",J(tape(0,TB["Em"][1],4),"2 B5 1.9 v")),(dbl(0,"E6 B5 G5 B5 E6 B5 G5 B5"),J(U("Em",2),"3 E6 .9 v")),nap=2),
 l4("D'",0,("2 D6 1.9 v",J(tape(0,TB["D"][0],4),"2 F#5 1.9 v")),("2 F#5 1.9 v",J(tape(0,TB["D"][1],4),"2 A5 1.9 v")),(dbl(0,"D6 A5 F#5 A5 D6 A5 F#5 A5"),J(U("D",2),"3 D6 .9 v")),nap=2),
 l4("C'",1,("2 C6 1.9 v",J(tape(0,TB["C"][0],4),"2 E5 1.9 v")),("2 E5 1.9 v",J(tape(0,TB["C"][1],4),"2 G5 1.9 v")),(dbl(0,"C6 G5 E5 G5 C6 G5 E5 G5"),J(U("C",2),"3 C6 .9 v")),nap=2),
 l4("C'",2,("",J(U("C",0),D_("C",1),U("C",2),"3 C6 .9 v")),("0 G5 2.8 v",J(tape(0,TB["C"][0],2),tape(1,TB["C"][1],2),tape(2,"C6 E5 G5",2),"3 C6 .9 v")),("0 E6 3.6 v",J(U("C",0),D_("C",1),U("C",2),"3 G5 .9 v")),nap=2)]
G2=["C","D","E","F#","G","A","B"]
def tierce2(t):
    o=[]
    for x in t.split('|'):
        a=x.split(' '); k=G2.index(a[1][:-1])+2; a[1]=G2[k%7]+str(int(a[1][-1])+(k>6)); o.append(' '.join(a))
    return '|'.join(o)
def duo2(t): return '|'.join(x+'|'+y for x,y in zip(t.split('|'),tierce2(t).split('|')))
tE="0 B5 1|1 A5 .5|1.5 G5 .5|2 B5 1.9 v"; tD="0 A5 1|1 G5 .5|1.5 F#5 .5|2 A5 1.9 v"; tC="0 G5 1|1 F#5 .5|1.5 E5 .5|2 G5 1.9 v"
RET=[l4(n+"'",r,(h,duo2(t)),(t,J(U(n,2),f"3 {HAUT[n]} .9 v")),(h,J(tape(0,TB[n][1],4),f"2 {TB[n][1].split()[0]} 1.9 v")),nap=3) for n,r,h,t in (("Em",0,"0 G6 3.8 v",tE),("D",1,"0 F#6 3.8 v",tD),("C",2,"0 E6 3.8 v",tC))]
def plus(x,t,qui,passage):
    """ajoute un passage rapide à la mélodie d'un accord déjà écrit (tour t)"""
    T=[list(y) for y in x[6]]; T[t][qui]=J(T[t][qui],passage); return x[:6]+(tuple(map(tuple,T)),)
A2=A[:21]+SOLO+A[21:23]+RET+A[23:]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-heavy-phrygien"; ph,ch,t0=ecrire3(A2,K,V); assert t0==204,t0
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; a=g.index('\nphrase:'); g=g[:a]+'\nphrase:%s,\nphrase2:%s,\nphrase3:%s,\nchords:[%s]}'%(j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
    g=re.sub(r'desc:"[^"]*"','desc:"Le geste : la main descend l\'escalier sur la corde de Mi, cases 7, 5, 3 : Si m, La, Sol. Il manque la marche du bas, Fa# m : elle vient à la fin. Au milieu, le solo : même escalier, une corde plus haut (Mi m, Ré, Do, Si m). Pour improviser : Fa# phrygien (Fa# Sol La Si Do# Ré Mi) ; pendant le solo, Si phrygien, le Do# devient Do. Balayages et tapping : retombe toujours sur une note longue."',g,count=1)
    g=rep(g,'/* v1971 : réécrite */','/* v1971 : réécrite ; v1973 : solo en Si phrygien, retour en sept marches */'); s=s[:i]+g+s[k:]
    s=nouveaute(s,ID,"v1973 : Descente phrygienne, un solo en plus (balayages et tapping) et un tour deux fois plus long",1973)
    s=rep(s,'>v1972 · 31/12</div>','>v1973 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',g)[1]))
