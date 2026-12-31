# python3 outils/patch1995.py [base v1994] — v1995 : « Haendel en sept temps — le cercle des quintes » réécrite (Jérémy, sur les deux maquettes : « Moi aussi je préfère la B »).
# ♩ 132, 120 s par tour. 7/8, un refrain droit en 4/4, un passage à l'unisson ; synthé lead et guitare saturée, électrique claire en arpèges. Mêmes accords et mêmes endroits qu'avant, sans les grands barrés.
# 1er tour = la maquette ; 2e : guitare et synthé échangent leurs places, l'unisson repart du milieu de l'accord ; 3e : ils se partagent le thème par paires d'accords, le premier refrain presque vide, l'unisson une octave plus haut, le thème finit en haut.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from haendel import *
s_=lambda x:(x,""); g_=lambda x:("",x); n_=("","")
haut=lambda t:re.sub(r'([A-G]#?)(\d)',lambda m:m[1]+str(int(m[2])+1),t)
R2=["0 C6 2.4 v|2.5 B5 .5|3 A5 .9","0 D6 2.4 v|2.5 C6 .5|3 B5 .9","0 E6 3.7 v","1 C6 .9|2 B5 .9|3 A5 .9","0 C6 2.4 v|2.5 A5 .5|3 C6 .9","0 B5 1.9 v|2 G5 1.8 v","0 G5 2.4 v|2.5 E5 .5|3 G5 .9","0 B5 3.7 v"]
R3=["0 A5 2.4 v|2.5 G5 .5|3 F5 .9","0 B5 2.4 v|2.5 A5 .5|3 G5 .9","0 C6 3.7 v","1 A5 .9|2 G5 .9|3 E5 .9","0 A5 2.4 v|2.5 F5 .5|3 A5 .9","0 G5 1.9 v|2 D5 1.8 v","0 E5 2.4 v|2.5 C5 .5|3 E5 .9","0 G#5 3.7 v"]
rp=[p for _,p,_ in RE]; rg=[g for _,_,g in RE]
A2=[s_(J(x4(0,"A5 B5 C6 D6 E6 D6 C6 B5 A5 G5"),"2.5 E5 .9 v")),s_("0 F5 .9|1 A5 .45|1.5 D6 1.9 v"),g_(J(x4(0,"D5 G5 B5 D6 B5 G5 D5 B4 D5 G5"),"2.5 B5 .9 v")),g_("0 C6 .9|1 B5 .45|1.5 G5 1.9 v"),s_(J(x4(0,"C6 F5 A5 C6 F5 A5 C6 F5 A5 C6"),"2.5 A5 .9 v")),s_("0 A5 .9|1 F5 .45|1.5 D5 1.9 v"),g_(J(x4(0,"G#5 B5 E5 G#5 D5 E5 B4 D5 G#4 B4"),"2.5 E5 .9 v")),("2.5 C6 .45|3 D6 .45","0 C5 2.4 v")]
B2=[s_(J(x6(0,"E6 C6 A5 E5 A5 C6"),"1 E6 2.4 v")),g_(J(x6(0,"D5 F5 A5 D6 F6 D6"),"1 A5 2.4 v")),s_(J(x4(0,"B5 D6 G5 B5 D5 G5 B4 D5"),"2 G5 1.4 v")),g_(J(x4(0,"G5 A5 B5 C6 D6 E6 D6 B5"),"2 C6 1.4 v")),s_(J(x4(0,"F5 G5 A5 B5 C6 D6 E6 D6 C6 B5"),"2.5 A5 .9 v")),g_(J(x6(0,"D5 A4 D5 F5 D5 F5 A5 F5 A5"),"1.5 D6 1.9 v")),s_(x4(0,"E6 D6 B5 G#5 B5 G#5 E5 D5 E5 G#5 B5 D6 F6 D6")),("0 E6 2.9 v","0 C6 2.9 v")]
A3=[g_(J(x4(0,"E5 F5 G5 A5 B5 C6"),"1.5 E6 1.9 v")),s_(J(x4(0,"D6 E6 D6 C6 A5 F5"),"1.5 A5 1.9 v")),g_(J(x4(0,"B5 G5 A5 F5 G5 D5"),"1.5 B4 1.9 v")),s_(J(x4(0,"C5 G5 E5 C6 G5 E6"),"1.5 G5 1.9 v")),("1.5 C6 1.9 v",J(x4(0,"A5 C6 F5 A5 C5 F5"),"1.5 A4 1.9 v")),s_(J(x4(0,"F6 E6 D6 A5 F5 D5"),"1.5 F5 1.9 v")),g_(J(x4(0,"B4 E5 G#5 B5 E6 D6"),"1.5 B5 1.9 v")),("0 C6 2.4 v","2.5 A5 .45|3 B5 .45")]
B3=[(J(x6(2,"A5 C6 E6 C6 A5 E5"),"3 A5 .45 v"),J(x6(0,"C6 A5 E5 C5 E5 A5"),"1 C6 .9 v")),s_(J(x6(0,"F5 A5 D6 F6 D6 A5"),"1 F5 2.4 v")),g_(J(x4(0,"G5 B5 D6 G5 B5 D6 G5 B5"),"2 D6 1.4 v")),s_(J(x4(0,"B5 C6 D6 E6 B5 C6 G5 B5"),"2 E5 1.4 v")),g_(J(x6(0,"F6 C6 A5 F5 A5 C6 A5 F5 C5"),"1.5 F5 1.9 v")),s_(J(x4(0,"D5 E5 F5 A5 D6 C6 A5 F5 E5 D5"),"2.5 A4 .9 v")),("0 B5 1.4 v|1.5 D6 1.9 v",x4(0,"G#4 B4 D5 E5 G#5 B5 D6 E6 D6 B5 G#5 B5 D6 E6")),("0 A5 2.9 v","0 C6 2.9 v")]
UM={n:[7,4,0,4,7,UN[n][3],7] if n in("G","Cmaj7","F","E") else [7,3,0,3,7,10,7] for n in UN}
def ul(n,o,t=UN): return '|'.join('%g %s .44'%(i*.5,nm(RH[n]+o+x)) for i,x in enumerate(t[n]))
U7=C8[:7]
T2=[n_]*4+[s_("0 C5 3.2 v"),s_("0 D5 3.2 v"),s_("0 B4 3.2 v"),s_("0 A4 2.4 v")]+[g_(x) for x in Q1]+[s_(x) for x in Q2]+[g_(R2[0]),g_(R2[1]),g_(R2[2]),s_(R2[3])]+[s_(R2[i]) for i in (4,5,6,7)]+A2+B2
T2+=[(ul(n,24 if RH[n]>=33 else 36,UM),ul(n,24,UM) if i>3 else "") for i,n in enumerate(U7)]+[("0 A5 .4","0 E5 .4")]+[(g,p) for p,g in zip(rp,rg)]+[(Q1[i],Q2[i]) for i in range(7)]+[("0 E5 1|1 D5 .5|1.5 B4 .5|2 C5 4.8 v","0 A5 6.5 v")]
T3=[n_,g_("0 F5 3.2 v"),n_,g_("0 E5 3.2 v"),n_,g_("0 D5 3.2 v"),n_,g_("0 A4 2.4 v")]+[(s_,g_)[i//2%2](Q1[i]) for i in range(8)]+[(g_,s_)[i//2%2](Q2[i]) for i in range(8)]+[g_(rp[0]),g_(rp[1]),g_(rp[2]),n_,n_,n_,s_(rp[6]),s_(rp[7])]+A3+B3
T3+=[(ul(n,36),ul(n,24)) for n in U7]+[("0 E6 .4","0 C6 .4")]+list(zip(R2,R3))+[(haut(Q1[i]),Q2[i]) for i in range(7)]+[("0 A5 3.7 v|4 C6 3.4 v",J(x6(0,"A4 C5 E5 A5 C6 E6"),"1 E6 2.9 v|4 A5 3.4 v"))]
assert len(T2)==len(T3)==len(LB_)==72,(len(T2),len(T3),len(LB_))
def b73(n): q=Q5(n); return "0,0,.4 .5,0,.4 1,%d,.4 1.5,0,.9 2.5,%d,.4 3,0,.4"%(q,q)
def b43(n): q=Q5(n); return "0,0,.4 .5,0,.4 1.5,0,.4 2,%d,.9 3,0,.4 3.5,%d,.4"%(q,q)
UB2=lambda n:' '.join('%g,%d,.42'%(i*.5,o) for i,o in enumerate(UM[n])); UG2=lambda n:' '.join('%gn.45@%d*1.1'%(i*.5,RH[n]+12+x) for i,x in enumerate(UM[n]))
LV=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(LB_):
    if i<8: G3=[g,ar7(O7[(i+1)%4]),ar7(O7[(i+3)%4])]; B_=[b,"0,0,3.2","0,0,1.4 1.5,%d,1.9"%Q5(n)]
    elif i<16: G3=[g,ar7(O7[(i+2)%4],'n',.5),ar7(O7[(i+3)%4],'n',.5)]; B_=[b,b7(n,1),b73(n)]
    elif d==4: G3=[g,ar8(O8[(i+2)%3]),ar8(O8[i%3],'n',1,1.2)]; B_=[b,b43(n),b4(n,(i+1)%2)]
    elif 48<=i<55: G3=[g,UG2(n),g]; B_=[b,UB2(n),b]
    elif i in(55,71): G3=[g]*3; B_=[b]*3
    else: G3=[g,ar7(O7[(i+2)%4]),ar7(O7[(i+1)%4],'n',1,1.1)]; B_=[b,b73(n) if i<24 or i>39 else b7(n,0),b7(n,i%2) if i<40 else b73(n)] if not 24<=i<32 else [b]*3
    LV.append((n,d,gr,nap,G3,B_,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-haendel-ballade"; ph,ch,t0=ecrire5(LV,VH,gH); assert t0==264.5,t0
    ch=[re.sub(r'(beats:3\.5,)',r'\1sig:3.5,',c.replace('name:"Am^"','name:"Am"')) for c in ch]
    OG=texte(ID,"A","A:5","{cadences:3, metrique:2}",'voix:"guitar", guitare:"electric", phraseSon:"rudess", rythmeDb:5, basseDb:-6, basseHarmoniques:-8, soloDb:-7.5, phraseDb:8, nappeDb:2','v1995 : réécrite',"Haendel en sept temps — le cercle des quintes",132,"metalSept","Le geste : la main descend le manche par paires d'accords, cases 5, 3, 1, puis tout en bas. Compte 3 + 2 + 2 croches ; au refrain, la mesure redevient droite (4 temps). Pour improviser : La mineur (La Si Do Ré Mi Fa Sol), et Sol# sur Mi. Une petite idée sur deux accords, puis la même un cran plus bas : le cercle fait le reste.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=rep(s,'["cla-haendel-quintes","metal-haendel-ballade","version Metal, en ballade",','["cla-haendel-quintes","metal-haendel-ballade","version Metal, en 7/8",')
    s=nouveaute(s,ID,"v1995 : Haendel en sept temps — le cercle des quintes en 7/8, synthé lead et guitare (Metal)",1995)
    s=rep(s,'>v1994 · 31/12</div>','>v1995 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1])); print(OG[:700])
    mi=lambda x:NO.index(x[:-1])+12*int(x[-1])+12; O=[40,45,50,55,59,64]
    for i,x in enumerate(LV):
        pcs={(O[k]+int(y))%12 for k,y in enumerate(VH[x[0]].split('-')) if y!='x'}
        for t in range(3):
            p,q=P(x[6][t][0]),P(x[6][t][1])
            for w,z in [('p',z) for z in p]+[('g',z) for z in q]:
                if z[2]>=1.4 and mi(z[1])%12 not in pcs and any((mi(z[1])-c)%12 in(1,11) for c in pcs): print(i,x[0],'tour',t+1,w,z,'frotte')
                if mi(z[1])>90: print('trop haut',i,t,z)
            for A in (p,q):
                for a,b in zip(A,A[1:]):
                    if b[0]<a[0]+a[2]-3e-3: print('chevauche',i,t,a,b)
            for z in p:
                for w in q:
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,x[0],'tour',t+1,z,w)
