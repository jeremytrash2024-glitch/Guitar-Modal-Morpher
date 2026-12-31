# python3 outils/patch1974.py [base v1973] — v1974 : « Ceux qui se croisent », même demande de Jérémy (« Pas assez […] que les grilles ne tournent pas trop vite en rond »).
# Ajout de 56 temps entre les croisements et le silence : un tapping tendu sur Fa# m et Sol, puis un autre escalier, qui grimpe le long de la corde de La (Ré case 5, Mi m 7, Sol 10, La 12) pendant que la mélodie tombe en balayages, et redescend pendant qu'elle remonte ; un grand Si m. Un balayage aussi dans le silence du 1er tour. 117 s par tour au lieu de 79.
import sys; sys.path.insert(0,'outils')
from patch1973 import *
def h8(n,gr,r,b,*T,nap=0): return (n,8,gr,nap,[[mes(FO[(r+t)%3]),mes(FO[(r+t+1)%3])] for t in range(3)],b,T)
def h4(n,gr,r,*T,nap=1): return (n,4,gr,nap,[[mes(FO[k])] for k in ORD[r]],b3,T)
PED=Bs("0,0,3.8 4,0,2.8 7,0,.8","0,0,2.8 3,0,.8 4,0,3.6","0,0,1.8 2,0,1.8 4,0,2.8 7,0,.8"); GR8=Bs(DB+' '+plus4(DC),DC+' '+plus4(DB),DD+' '+plus4(DB))
def tomb(n,l,v2,v3): return ("",J(D_(n,0),f"1 {l} 2.8 v")),(v2,U(n,3)),(v3,J(D_(n,0),f"1 {l} 2.8 v"))
def mont(n,v,h): return (v,""),("",J(U(n,0),f"1 {h} 2.8 v")),(v,U(n,3))
HAUTE=[
 h8("F#m",PA,0,PED,("4 A5 3.6 v",J(tape(0,"C#5 F#4 A4",8),"4 C#5 3.6 v")),("0 C#5 1.5 v|1.5 D5 .5|2 C#5 1.9 v|4 F#5 3.6 v",J(U("F#m",3),"4 A5 3.6 v")),("4 F#5 3.6 v",J(tape(0,"F#5 A4 C#5",4),tape(2,"A5 C#5 F#5",4),"4 C#6 3.6 v"))),
 h8("G",PA,1,PED,("4 B5 3.6 v",J(tape(0,"D5 G4 B4",8),"4 D5 3.6 v")),("0 D5 1.5 v|1.5 E5 .5|2 D5 1.9 v|4 G5 3.6 v",J(U("G",3),"4 B5 3.6 v")),("4 G5 3.6 v",J(tape(0,"G5 B4 D5",4),tape(2,"B5 D5 G5",4),"4 D6 3.6 v")),nap=1),
 h4("D",DE,2,*tomb("D","F#5","0 D6 .5|.5 C#6 .5|1 A5 2.8 v","1 A5 2.8 v")),h4("Em",DE,0,*tomb("Em","E5","0 B5 .5|.5 A5 .5|1 G5 2.8 v","1 G5 2.8 v")),h4("G^",DE,1,*tomb("G","D5","0 G5 .5|.5 F#5 .5|1 D5 2.8 v","1 B5 2.8 v"),nap=2),h4("A^",DE,2,*tomb("A","C#5","0 E5 .5|.5 D5 .5|1 C#5 2.8 v","1 E5 2.8 v"),nap=2),
 h4("A^",DI,0,*mont("A","0 C#5 .5|.5 E5 .5|1 A5 2.8 v","A5"),nap=2),h4("G^",DI,1,*mont("G","0 D5 .5|.5 G5 .5|1 B5 2.8 v","B5"),nap=2),h4("Em",DI,2,*mont("Em","0 G5 .5|.5 B5 .5|1 E6 2.8 v","E6"),nap=2),h4("D",DI,0,*mont("D","0 A5 .5|.5 D6 .5|1 F#6 2.8 v","F#6"),nap=2),
 h8("Bm",DE,2,GR8,*ech("0 F#6 .5|.5 D6 .5|1 B5 6 v","0 B4 .5|.5 D5 .5|1 F#5 6 v"),("0 D6 3.8 v|4 F#5 3.6 v",J(tape(0,TP["Bm"],4),tape(2,"B5 D5 F#5",4),"4 B5 3.6 v")),nap=2)]
C2=C[:24]+HAUTE+[plus(C[24],0,1,U("Em",3))]+C[25:]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-ceux-qui-se-croisent"; ph,ch,t0=ecrire3(C2,K,V); assert t0==172,t0
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; a=g.index('\nphrase:'); g=g[:a]+'\nphrase:%s,\nphrase2:%s,\nphrase3:%s,\nchords:[%s]}'%(j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
    g=re.sub(r'desc:"[^"]*"','desc:"Le geste : la main descend cases 7, 5, 3, 2 (Si m, La, Sol, Fa# m), puis remonte. Au milieu, un autre escalier grimpe sur la corde de La, cases 5, 7, 10, 12 (Ré, Mi m, Sol, La). Quand la main descend, la mélodie monte ; quand elle remonte, la mélodie tombe. À la fin, tous sur le même Fa#. Pour improviser : Fa# phrygien partout (Fa# Sol La Si Do# Ré Mi), toujours à l\'inverse de ta main gauche."',g,count=1)
    g=rep(g,'/* v1972 */','/* v1972 ; v1974 : le deuxième escalier */'); s=s[:i]+g+s[k:]
    s=nouveaute(s,ID,"v1974 : Ceux qui se croisent, un deuxième escalier, plus de balayages et de tapping",1974)
    s=rep(s,'>v1973 · 31/12</div>','>v1974 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',g)[1]))
