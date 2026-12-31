# python3 outils/patch1991.py [base v1990] — v1991 : « Malmsteen, Baroque and roll — le diminué qui grimpe sur le Mi » réécrite, dans ❤️ Préférées (Jérémy, sur la 3e maquette : « Bien mieux. Elle va dans les préférées du coup »).
# ♩ 120, 110 s par tour. Clavecin, violon et guitare saturée ; guitare folk en arpèges, basse continue, batterie droite. Accords gardés, un cercle de quintes en plus.
# 1er tour = la maquette ; 2e : violon et guitare échangent leurs thèmes, le violon ouvre le duel, d'autres figures ; 3e : les thèmes se partagent accord par accord, le duel se resserre à deux temps, les deux ensemble au dernier cran du diminué.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from baroque import *
from patch1985 import groove
n_=("",""); s_=lambda x:(x,""); g_=lambda x:("",x); K_=[k for _,k in QU]
def haut(t): return '|'.join(' '.join([a[0],nt(a[1],1)]+a[2:]) for a in (x.split(' ') for x in t.split('|')))
mel={"Dm":"0 F5 1|1 E5 .5|1.5 D5 .5|2 A5 1.8 v","G":"0 B5 1|1 A5 .5|1.5 G5 .5","C":"0 E5 1|1 D5 .5|1.5 C5 .5|2 G5 1.8 v","F":"0 A5 1|1 G5 .5|1.5 F5 .5|2 C6 1.8 v","B":"0 D5 1|1 C5 .5|1.5 B4 .5|2 F5 1.8 v","E":"0 G#5 1|1 F5 .5|1.5 E5 .5"}
T2=[n_,s_("0 D5 3 v|3 C5 1|4 A4 3.6 v"),s_("0 B4 3 v|3 A4 1|4 G#4 1.9|6 E4 1.8 v"),s_("0 A4 1.9|2 G#4 1.9|4 A4 3.6 v"),
 g_("0 F5 3.8 v"),g_("0 G#5 3.8 v"),g_("0 B5 3.8 v"),(x4(2,"D6 B5 G#5 F5 D5 F5 G#5 B5"),"0 D6 1.8 v"),
 *[s_(I1[k]) for k in K_],n_,s_(J(x4(0,"E6 A5 F6 A5 E6 A5 D6 A5"),"2 C6 1.8 v")),*[g_(I2[k]) for k in K_],
 s_(mel["Dm"]),g_(J(mel["G"],x6(2,"G4 B4 D5 G5 D5 B4"),"3 G5 .9 v")),s_(mel["C"]),g_(mel["F"]),s_(mel["B"]),g_(J(mel["E"],x4(2,"B4 C5 D5 E5"),"3 G#5 .9 v")),("0 C6 1|1 B5 .5|1.5 A5 .5|2 E5 1.9 v","4 A5 1|5 B5 1|6 C6 1.8 v"),
 s_(J(x4(0,"A5 D6 A5 F5 A5 D5 F5 A5"),"2 D6 1.8 v")),g_(J(x6(0,"G4 B4 D5 B4 D5 G5 D5 G5 B5 G5 B5 D6"),"2 D6 1.8 v")),s_(J(x4(0,"G5 C6 E6 C6 G5 E5 G5 C6"),"2 E6 1.8 v")),g_(J(t3(0,"C6 F5 A5",4),"2 C6 1.8 v")),s_(J(x4(0,"B5 A5 G5 F5 E5 D5 C5 B4"),"2 D5 1.8 v")),g_(J("0 B5 .9 v",x6(1,"D6 B5 G#5 E5 D5 B4 G#4 B4 D5 E5 G#5 B5"),"3 D6 .9 v")),
 (J(x4(4,"C6 A5 E5 A5 C6 E6 C6 A5"),"6 E6 1.8 v"),J(x4(0,"A5 B5 C6 D6 E6 D6 C6 B5"),"2 A5 1.8 v")),
 s_(J(x4(0,"F5 G#5 B5 D6 B5 G#5 F5 G#5"),"2 B5 1.8 v")),g_(J(t3(0,"D6 G#5 B5",4),"2 D6 1.8 v")),s_(J(x4(0,"B5 D6 F6 D6 B5 D6 F6 G#6"),"2 F6 1.8 v")),("2 D6 1.8 v",J(x6(0,"F6 D6 B5 G#5 F5 D5 F5 G#5 B5 D6 B5 D6"),"2 F6 1.8 v")),
 ("0 G#5 .4","0 E5 .4"),n_,*[(I1[k],I2[k]) for k in K_],
 (I2["Am"],I1["Am"]),(I2["Dm/F"],J("0 D5 1.4 v|1.5 E5 .4",x6(2,"F4 A4 D5 F5 D5 A4"),"3 F5 .9 v")),(I2["E7"],I1["E7"]),(I2["fin"],J(x6(0,RUN),"2 A4 1.8 v")),
 ("0 E6 .4","0 B5 .4"),("0 E5 1|1 G#5 1|2 A5 5 v","0 C6 1|1 B5 1|2 A4 5 v")]
T3=[s_("6 E5 1.8 v"),s_("0 F5 3 v|3 E5 1|4 D5 3.6 v"),n_,s_("4 C5 1.9|6 A4 1.8 v"),
 s_("0 F5 3.8 v"),g_("0 G#5 3.8 v"),s_("0 B5 3.8 v"),g_(J("0 D6 1.8 v",x6(2,"B5 D6 F6 D6 B5 G#5 F5 D5 B4 D5 F5 G#5"))),
 g_(I1["Am"]),s_(I1["Dm/F"]),g_(I1["E7"]),s_(I1["fin"]),n_,s_(J("0 A5 .9 v",x4(1,"B5 C6 D6 E6"),"2 F6 .9 v|3 E6 .9 v")),s_(I2["Am"]),g_(I2["Dm/F"]),s_(I2["E7"]),g_(I2["fin"]),
 g_(mel["Dm"]),s_(mel["G"]+"|2 D6 1.8 v"),("0 G5 1|1 F5 .5|1.5 E5 .5|2 C6 1.8 v",mel["C"]),(mel["F"],mel["Dm"]),g_(J(x6(0,"B5 F5 D5 B4 D5 F5"),"1 B5 2.8 v")),s_("0 G#5 .9|1 B5 .9|2 E6 1.8 v"),("4 A5 1|5 C6 1|6 E6 1.8 v","0 C6 1.9 v|2 A5 1.9 v"),
 (J(x4(2,"D6 C6 B5 A5"),"3 F5 .9 v"),J(x6(0,"F4 A4 D5 F5 A5 D6"),"1 A5 .9 v")),(J(x4(2,"D6 B5 G5 B5"),"3 D6 .9 v"),J(x4(0,"B5 G5 D5 G5"),"1 B5 .9 v")),(J(x4(2,"E6 C6 G5 C6"),"3 E6 .9 v"),J(t3(0,"G5 C5 E5",2),"1 G5 .9 v")),(J(x4(2,"F6 E6 D6 C6"),"3 A5 .9 v"),J(x6(0,"C6 A5 F5 C5 A4 F4"),"1 F5 .9 v")),("0 B5 1.8 v","2 D5 1.8 v"),g_(J(x6(0,"E5 G#5 B5 G#5 B5 D6 B5 D6 E6 D6 B5 G#5"),"2 E5 1.8 v")),
 (J(x4(4,"E6 D6 C6 B5 A5 G#5 F5 E5"),"6 A5 1.8 v"),J(x4(0,"A5 E6 G#5 E6 A5 E6 B5 E6"),"2 C6 1.8 v")),
 ("2 D6 1.8 v",J(x6(0,"F4 G#4 B4 D5 F5 G#5"),"1 F5 2.8 v")),s_(J(x4(0,"G#5 F5 G#5 B5 D6 B5 D6 F6"),"2 D6 1.8 v")),g_(J(x6(0,"B5 G#5 F5 D5 F5 G#5"),"1 B5 .9 v|2 D6 1.8 v")),(J(x4(0,"F5 G#5 B5 D6 F6 D6 F6 G#6"),"2 G#6 1.8 v"),J(x4(0,"D5 F5 G#5 B5 D6 B5 D6 F6"),"2 F6 1.8 v")),
 ("0 E6 .4","0 B5 .4"),n_,*[(haut(I1[k]),I1[k]) for k in K_],(I2["Am"],I1["Am"]),(I2["Dm/F"],I1["Dm/F"]),(I2["E7"],I1["E7"]),(I2["fin"],J(x6(0,"A4 C5 E5 A5 E5 C5 E5 A5 C6 A5 C6 E6"),"2 E5 1.8 v")),
 ("0 B5 .4","0 G#5 .4"),("0 E6 1|1 G#6 1|2 A6 5 v","0 C6 1|1 B5 1|2 C6 5 v")]
assert len(T2)==len(T3)==len(BQ)==48,(len(T2),len(T3),len(BQ))
RT={"Am":33,"Am^":33,"Dm/F":29,"E7":28,"Dm":38,"G":31,"C":36,"F":29,"Bm7b5":35}
def oct3(n,k): return ba(n,k).replace('2,0,','2,%d,'%(12 if RT[n]+12<=48 else -5))
KC=[K1,K2,cv([0,1,2,3,2,3,1,2],d=1.1)]; K16=[K3,K4,cv([0,3,2,3,1,3,2,3,0,3,2,3,1,3,2,1],.25,.4,.85)]
LB3=[]; tn=["0,0,3.8 4,0,3.6","0,0,1.9 2,0,1.9 4,0,3.6","0,0,3.8 4,0,1.9 6,0,1.8"]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(BQ):
    if i<4: G3=[g]+[KC[(i+t)%3]+'/'+KC[(i+t+1)%3] for t in (1,2)]; B3=[b]*3 if i==0 else tn
    elif i<8: G3=[K3,K16[2],K4]; f=(.15,.25,.4,.65)[i-4]; B3=[b,' '.join('%d,0,.8,%g'%(q,f) for q in range(4)),' '.join('%g,0,.35,%g'%(q,f) for q in (0,.5,1,2,2.5,3,3.5))]
    elif i<18: k=(i-8)%3 if i<12 else i-12; G3=[g]+[FO[(k+t)%3] for t in (1,2)]; B3=[b,ba(n,i+1),oct3(n,i)]
    elif i<25: G3=[g]+[(K16[t]+'/'+KC[t]) if d==8 else K16[t] for t in (2,0)]; w=lambda k:(noires(n,k)+(' '+plus4(noires(n,k+1)) if d==8 else '')); B3=[b,w(1).replace('0,0,.9 1,0,.9','0,0,1.4 1.5,0,.4'),w(0).replace('1,0,.9','1,%d,.9'%(12 if RT[n]+12<=48 else -5))]
    elif i<32: G3=[g,'/'.join([FD[1],FD[0]][:d//4]),'/'.join([fo([0,3,2,3,1,3,2,3],.7),FD[1]][:d//4])]; B3=[b,ba(n,i+1)+(' '+plus4(ba(n,i)) if d==8 else ''),oct3(n,i)+(' '+plus4(oct3(n,i+1)) if d==8 else '')]
    elif i<36: G3=[g,fo([0,2,1,3,2,3,1,3],.75),fo([0,1,3,2,3,1,3,2],.75)]; B3=[b,"0,0,.42 .5,0,.42 1,0,.42 1.5,0,.42 2,0,.9 3,0,.42 3.5,0,.42","0,0,.42 .5,0,.42 1.5,0,.42 2,0,.42 2.5,0,.42 3.5,0,.42"]
    elif 38<=i<46: q=i-38; G3=[g,tri_(K16[(q+2)%3],FO[(q+1)%3]),tri_(K16[(q+1)%3],FO[(q+2)%3])]; B3=[b,ba(n,q+1),oct3(n,q)]
    else: G3=[g]*3; B3=[b]*3
    LB3.append((n,d,gr,nap,G3,B3,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-malmsteen-sensible"; ph,ch,t0=ecrire5(LB3,VB_,gB_); assert t0==220,t0
    ch=[c.replace('name:"Am^"','name:"Am"') for c in ch]
    OG=texte(ID,"A",KA,"{cadences:3, voicings:1}",'voix:"guitar", guitare:"electric", phraseSon:"violon", rythmeDb:19, basseDb:-2.5, basseHarmoniques:-8, soloDb:-7.5, phraseDb:9, nappeDb:3, clavecinGain:1.2','v1991 : réécrite',"Malmsteen, Baroque and roll — le diminué qui grimpe sur le Mi",120,MB,"Le geste : une seule forme de diminué, cases 3, 6, 9 puis 12, qui grimpe sur le Mi grave à vide. Autour, La m, Ré m/Fa, Mi 7, et un cercle de quintes : Ré m, Sol, Do, Fa, Si m7♭5. Pour improviser : La mineur harmonique (La Si Do Ré Mi Fa Sol#) ; Sol naturel sur le cercle de quintes ; sur les diminués, Fa Sol# Si Ré. Lance un trait, puis pose-toi sur une longue. Et change de figure à chaque fois.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=clav(s); s=rep(s,'metalSilence metalBaroque metalBoite ','metalSilence metalBaroque metalBoite ')
    s=nouveaute(s,ID,"v1991 : Malmsteen, Baroque and roll — clavecin, violon et guitare, un duel et des balayages (Metal)",1991)
    s=rep(s,'const PREFEREES="cin-berceuse-chateau ','const PREFEREES="cin-berceuse-chateau metal-malmsteen-sensible ')
    s=rep(s,'>v1990 · 31/12</div>','>v1991 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
    N={n:i for i,n in enumerate(["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"])}; O=[40,45,50,55,59,64]; mi=lambda x:N[x[:-1]]+12*int(x[-1])+12
    for i,x in enumerate(LB3):
        pcs={(O[k]+int(y))%12 for k,y in enumerate(VB_[x[0]].split('-')) if y!='x'}
        for t in range(3):
            p,q=P(x[6][t][0]),P(x[6][t][1])
            for w,z in [('p',z) for z in p]+[('g',z) for z in q]:
                if z[2]>=1.4 and mi(z[1])%12 not in pcs and any((mi(z[1])-c)%12 in(1,11) for c in pcs): print(i,x[0],'tour',t+1,w,z,'frotte')
            for A in (p,q):
                for a,b in zip(A,A[1:]):
                    if b[0]<a[0]+a[2]-3e-3: print('chevauche',i,t,a,b)
            for z in p:
                for w in q:
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,x[0],'tour',t+1,z,w)
