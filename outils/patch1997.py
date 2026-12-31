# python3 outils/patch1997.py [base v1996] — v1997 : « Megadeth en duel — le Mi martèle, les accords montent » réécrite (Jérémy, sur la maquette : « Oui, écris la comme ça c'est déjà pas mal du tout », avec une deuxième guitare plus sombre et plus légère).
# ♩ 160, 99 s par tour. Deux guitares : la saturée brillante à gauche ; à droite la claire enregistrée, compressée, dans un ampli à peine saturé et sombre (phraseSon "guitare").
# 1er tour = la maquette ; 2e : la guitare sombre mène, d'autres questions, d'autres traits ; 3e : elles se coupent la parole toutes les deux noires, puis jouent les traits ensemble, à la tierce.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from megadeth import *
s_=lambda x:(x,""); g_=lambda x:("",x); n_=("","")
q4=lambda t,a,f:J(x4(t,a),"%g %s .9 v"%(t+1,f))
lo=lambda t:re.sub(r'([A-G]#?)(\d)',lambda m:m[1]+str(int(m[2])-1),t)
H0,H1=CQ[0][3],CQ[1][3]
T2=[n_,s_("0 C5 3.8 v|4 A4 3.6 v"),g_("0 B4 3.8 v|4 D5 3.6 v"),g_("0 D5 3.7 v"),g_("0 C5 3.7 v"),
 n_,s_("4 E5 .9|5 F5 .45|5.5 E5 .45|6 B4 1.8 v"),n_,g_("0 D5 .9|1 F5 .45|1.5 G5 .45|2 B5 1.8 v"),s_("0 F5 3.7 v"),g_("0 C6 3.7 v"),
 s_("0 B5 .9|1 A5 .45|1.5 G5 .45|2 E5 1.9 v"),s_("0 F5 .9|1 G5 .45|1.5 A5 .45|2 C6 1.9 v"),g_("0 B5 .9|1 D6 .45|1.5 B5 .45|2 G5 1.9 v"),g_("0 F5 .45|.5 A#5 .45|1 D6 .9 v"),g_("0 C6 1.85 v"),
 g_("0 E5 .45|.5 G5 .45|1 B5 2.8 v"),g_("0 A5 .9|1 C6 .45|1.5 A5 .45|2 F5 1.9 v"),s_("0 D5 .9|1 G5 .45|1.5 B5 .45|2 D6 1.9 v"),s_("0 D6 .9|1 A#5 .45|1.5 F5 .45"),s_("0 A5 1.85 v")]
T2+=[(C1[i],C2[i]) for i in range(8)]
T2+=[s_(J(x4(0,"B5 A5 G5 F5 E5 F5 G5 A5"),"2 B5 1.9 v")),g_(J(x4(0,"C5 F5 A5 C6 F6 C6 A5 F5"),"2 A5 1.9 v")),s_(J(x4(0,"G5 D5 B4 D5 G5 B5 G5 D5"),"2 G5 1.9 v")),g_(J(x4(0,"D6 A#5 D6 F5 D6 D5 F5 A#5"),"2 D6 1.9 v")),
 s_(J(x4(0,"E5 G5 E5 A5 E5 B5 E5 C6"),"2 B5 1.9 v")),g_(J(x6(0,"A5 F6 C6 A5 F6 C6"),"1 A5 2.9 v")),s_(J(x4(0,"D6 B5 C6 A5 B5 G5 A5 F5 G5 E5 F5 D5"),"3 G5 .9 v")),g_(J(x4(0,"A#4 D5 F5 A#5 D6 F6 D6 A#5 F5 D5 F5 A#5"),"3 D6 .9 v"))]
T2+=[(s_,g_)[i%2](q4(0,a,f)) for i,(a,f) in enumerate((("E5 G5 B5 G5","E5"),("C6 A5 C6 F5","C6"),("G5 B5 D6 B5","G5"),("D6 F5 A#5 D6","F6"),("B5 E5 G5 B5","G5"),("F6 E6 D6 C6","A5"),("D5 G5 D5 B5","G5"),("A#5 D6 F6 D6","A#5")))]
T2+=[(J(x4(0,"E4 F4 G4 A4 B4 C5 D5 E5"),"2 B4 1.9 v"),J(x4(0,"E6 D6 C6 B5 A5 G5 F5 E5"),"2 G5 1.9 v")),("0 C5 1.9 v|2 F5 1.8 v","0 F5 1.9 v|2 A5 1.8 v"),(J(x4(0,"B4 C5 D5 E5 F5 G5 F5 D5"),"2 G5 1.9 v"),J(x4(0,"G5 A5 B5 C6 D6 E6 D6 B5"),"2 D6 1.9 v")),("0 F5 3.7 v","0 A#5 3.7 v")]
T2+=[n_,g_(us(64)),(us(52),us(64)),("0 B5 .4","0 E5 .4")]+[(C3[i],C4[i]) for i in range(8)]
T2+=[(H0,lo(H0)),(H1,lo(H1)),("0 D6 .9|1 B5 .45|1.5 G5 .45|2 D5 1.9 v","0 B5 .9|1 G5 .45|1.5 D5 .45|2 B4 1.9 v"),("0 F5 1.9 v|2 A#5 1.8 v","0 D5 1.9 v|2 F5 1.8 v"),("0 E4 .45|.5 F4 .45|1 G4 .45|1.5 A#4 .45|2 G5 5 v","0 E5 .45|.5 F5 .45|1 G5 .45|1.5 A#5 .45|2 B5 5 v")]
T3=[n_,g_("4 F5 3.6 v"),("0 B4 3.8 v","4 D5 3.6 v"),("0 A#4 3.7 v","0 D5 3.7 v"),("0 A4 3.7 v","0 C5 3.7 v"),n_,g_("6 B5 1.8 v"),s_("2 C6 1.8 v"),g_("2 D6 1.8 v"),s_("2 F5 1.8 v"),g_("0 E5 .45|.5 F5 .45|1 A5 2.7 v"),
 ("2 E4 .45|2.5 G4 .45|3 B4 .9 v","0 E5 .45|.5 G5 .45|1 B5 .9 v"),("2 F4 .45|2.5 A4 .45|3 C5 .9 v","0 F5 .45|.5 A5 .45|1 C6 .9 v"),("0 D6 .9|1 B5 .9","2 G5 .9|3 D5 .9"),s_("0 A#5 .9|1 F5 .9"),g_("0 C6 .9|1 A5 .9"),
 ("0 B5 .45|.5 G5 .45|1 E5 .9 v","2 B5 .45|2.5 D6 .45|3 E6 .9 v"),("0 A5 .45|.5 F5 .45|1 C5 .9 v","2 C6 .45|2.5 E6 .45|3 F6 .9 v"),("0 B5 3.7 v","0 D6 3.7 v"),("0 A#5 1.85 v","0 D6 1.85 v"),("0 A5 1.85 v","0 C6 1.85 v")]
T3+=[g_(C1[0]),g_(C1[1]),g_(C1[2]),n_,s_(C1[4]),s_(C1[5]),s_(C1[6]),(C2[7],C1[7])]
T3+=[(q4(2,b,y),q4(0,a,x)) for a,x,b,y in (("E5 G5 B5 E6","B5","B4 E5 G5 B5","E5"),("A5 C6 F6 C6","A5","F5 A5 C6 A5","F5"),("D6 B5 G5 D5","G5","B5 G5 D5 B4","D5"),("F5 A#5 D6 F6","D6","D5 F5 A#5 D6","A#5"))]
T3+=[g_(J(x4(0,"B5 E5 C6 E5 D6 E5 C6 E5"),"2 B5 1.9 v")),(J(x6(0,"C6 A5 F5 C5 F5 A5"),"1 C6 .9 v"),J(x6(2,"F5 A5 C6 F6 C6 A5"),"3 F6 .9 v")),g_(J(x4(0,"G5 B5 A5 C6 B5 D6 C6 E6 D6 B5 G5 B5"),"3 D6 .9 v")),s_(J(x4(0,"F5 G5 A5 A#5 C6 D6 C6 A#5 A5 G5 F5 D5"),"3 A#5 .9 v"))]
T3+=[(q4(0,"E5 F5 G5 E5","G5"),q4(0,"G5 A5 B5 G5","B5")),(q4(0,"F5 G5 A5 F5","A5"),q4(0,"A5 B5 C6 A5","C6")),(q4(0,"G5 A5 B5 G5","B5"),q4(0,"B5 C6 D6 B5","D6")),(q4(0,"A#5 A5 F5 A#5","D6"),q4(0,"D6 C6 A#5 D6","F6")),g_("0 E6 1.85 v"),s_("0 C6 1.85 v"),g_("0 D6 1.85 v"),s_("0 A#5 1.85 v")]
T3+=[(J(x4(0,"G5 A5 B5 C6 B5 A5 G5 F5"),"2 E5 1.9 v"),J(x4(0,"B5 C6 D6 E6 D6 C6 B5 A5"),"2 G5 1.9 v")),("0 C6 1.9 v|2 A5 1.8 v","0 F6 1.9 v|2 C6 1.8 v"),(J(x4(0,"B5 C6 B5 A5 G5 A5 G5 D5"),"2 B5 1.9 v"),J(x4(0,"D6 E6 D6 C6 B5 C6 B5 G5"),"2 D6 1.9 v")),("0 D6 3.7 v","0 F6 3.7 v")]
T3+=[(us(52),us(64))]*3+[("0 E5 .4","0 E6 .4")]+[(C3[i],C4[i]) if i<4 else (C4[i],C3[i]) for i in range(8)]
T3+=[(H0,"0 G5 .9|1 B5 .45|1.5 C6 .45|2 E6 1.9 v"),(H1,"0 E6 .9|1 D6 .45|1.5 C6 .45|2 A5 1.9 v"),("0 B5 .9|1 C6 .45|1.5 B5 .45|2 G5 1.9 v","0 D6 .9|1 E6 .45|1.5 D6 .45|2 B5 1.9 v"),("0 A#5 1.9 v|2 D6 1.8 v","0 D6 1.9 v|2 F6 1.8 v"),("0 A#4 .45|.5 A4 .45|1 G4 .45|1.5 F4 .45|2 B5 5 v","0 A#5 .45|.5 A5 .45|1 G5 .45|1.5 F5 .45|2 E6 5 v")]
assert len(T2)==len(T3)==len(MM)==66,(len(T2),len(T3),len(MM))
G3c="0,0,.42 1,0,.42 1.5,0,.2 1.75,0,.2 2,0,.42 3,0,.42 3.5,0,.2 3.75,0,.2"
def ga3(d): return ' '.join(' '.join('%g,%s'%(float(y.split(',')[0])+4*m,y.split(',',1)[1]) for y in G3c.split()) for m in range(d//4)) if d>=4 else "0,0,.42 .5,0,.2 .75,0,.2 1,12,.42 1.5,0,.42"
LV=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(MM):
    if i<5: O_=[[0,3,2,1,0,2,1,3],[0,2,3,1,0,1,2,3]]; G=[g]+[arq((O_[(i+t)%2]),d) for t in (0,1)]; B_=[b]*3 if i==0 else [b,"0,0,1.9 2,0,1.8"+(" 4,0,3.6" if d==8 else ""),"0,0,2.9 3,0,.8"+(" 4,0,2.9 7,0,.8" if d==8 else "")]
    elif i==5: G=[g]*3; B_=[b,gal(1,8),ga3(8)]
    elif gr in(GA_,GL) and not 49<=i<53: G=[g,ks(i+2,d),ks(i+1 if i%4 else i+3,d)]; B_=[b,gal(i+1,d) if d>=4 else "0,0,.9 1,0,.42 1.5,0,.2 1.75,0,.2",ga3(d)]
    elif gr==DE: G=[g,arc(OC[(i+2)%3]),arc(OC[i%3])]; B_=[b,bd(n,i),bd(n,i+1)]
    elif i==65: G=[g]*3; B_=[b,"0,0,.42 .5,1,.42 1,3,.42 1.5,6,.42 2,0,1.9 4,0,3",b]
    else: G=[g]*3; B_=[b]*3
    LV.append((n,d,gr,nap,G,B_,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-megadeth-mi"; ph,ch,t0=ecrire5(LV,VM,gM); assert t0==264,t0
    ch=[c.replace('name:"Em^"','name:"Em"') for c in ch]
    OG=texte(ID,"E","E:2","{modal:2, immobile:2, cadences:1}",'voix:"guitar", guitare:"electric", phraseSon:"guitare", rythmeDb:5.5, basseDb:-4, basseHarmoniques:-8, soloDb:-6.5, phraseDb:8.5, nappeDb:2','v1997 : réécrite',"Megadeth en duel — le Mi martèle, les accords montent",160,GA_,"Le geste : le Mi grave à vide ne bouge jamais, la main monte dessus, Mi m, Fa, Sol, puis Si♭, la note du diable. Au refrain, la basse quitte enfin le Mi : Do, Ré, Mi m, Sol, Si. Pour improviser : Mi phrygien (Mi Fa Sol La Si Do Ré), Si♭ sur Si♭/Mi ; au refrain, Mi mineur avec Fa#, et Ré# sur Si. Coupe une des deux guitares et prends sa place dans le duel.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=guitare2(s)
    s=nouveaute(s,ID,"v1997 : Megadeth en duel — deux guitares qui se répondent sur un Mi qui martèle (Metal)",1997)
    s=rep(s,'>v1996 · 31/12</div>','>v1997 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
    mi=lambda x:NO.index(x[:-1])+12*int(x[-1])+12; O=[40,45,50,55,59,64]
    for i,x in enumerate(LV):
        pcs={(O[k]+int(y))%12 for k,y in enumerate(VM[x[0]].split('-')) if y!='x'}
        for t in range(3):
            p,q=P(x[6][t][0]),P(x[6][t][1])
            for w,z in [('g2',z) for z in p]+[('g1',z) for z in q]:
                if z[2]>=1.4 and mi(z[1])%12 not in pcs: print(i,x[0],'tour',t+1,w,z,'FROTTE' if any((mi(z[1])-c)%12 in(1,11) for c in pcs) else 'couleur')
                if mi(z[1])>90: print('trop haut',i,t,z)
            for A in (p,q):
                for a,b in zip(A,A[1:]):
                    if b[0]<a[0]+a[2]-3e-3: print('chevauche',i,t,a,b)
            for z in p:
                for w in q:
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.4 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,x[0],'tour',t+1,z,w)
