# python3 outils/maquettes/haendel.py <base> <sortie> <opts A> <opts B> — deux maquettes pour « Haendel — le cercle des quintes » (31/12), autre chose que lent et orgue. Mélodies à nous ; le cercle de quintes est celui de la Passacaille.
# A « La passacaille qui accélère » ♩ 96 : même cercle, la mélodie joue 1, puis 2, 3, 4, 6 notes par temps ; violon et guitare saturée. B « Haendel en 7/8 » ♩ 132, prog : une croche volée, synthé lead et guitare saturée, un refrain droit au milieu, un passage à l'unisson.
# Le geste gardé : la main descend le manche par paires d'accords, cases 5, 3, 1, puis ouvert. Mêmes positions que l'ancienne, sans les grands barrés.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from baroque import *
VH={"Am":"5-x-7-5-5-x","Dm7":"x-5-7-5-6-x","G":"3-x-5-4-3-x","Cmaj7":"x-3-5-4-5-x","F":"1-x-3-2-1-x","Dm":"x-x-0-2-3-1","Esus4":"0-2-2-2-0-x","E":"0-2-2-1-0-x","Am^":"x-0-2-2-1-0"}
gH=lambda n:"E:harmonicMinor:4" if n in("E","Esus4") else "A:5"
RH={"Am":33,"Dm7":38,"G":31,"Cmaj7":36,"F":29,"Dm":38,"Esus4":28,"E":28,"Am^":33}
C8=["Am","Dm7","G","Cmaj7","F","Dm","E","Am^"]
def ar7(o,t='n',f=1,d=1.5): return ' '.join('%g%s%g@%d*%g'%(i*.5,t,min(d,3.45-i*.5),x,round(f*(1.2 if i in(0,3,5) else .85),2)) for i,x in enumerate(o))
def ar8(o,t='n',f=1,d=1.5,n=8): return ' '.join('%g%s%g@%d*%g'%(i*.5,t,min(d,n/2-.05-i*.5),x,round(f*(1.2 if i%4==0 else .85),2)) for i,x in enumerate(o[:n]))
O7=[[0,2,1,2,3,2,1],[0,1,2,3,1,2,3],[0,3,2,1,3,2,1],[0,1,3,2,3,1,2]]; O8=[[0,2,1,3,2,3,1,2],[0,1,2,3,2,1,2,3],[0,3,2,3,1,3,2,3]]
Q5=lambda n: 7 if RH[n]+7<=45 else -5
def b7(n,k=0): q=Q5(n); return ["0,0,1.4 1.5,0,.9 2.5,%d,.9"%q,"0,0,.9 1,0,.4 1.5,%d,.9 2.5,0,.4 3,%d,.4"%(q,q)][k%2]
def b4(n,k=0,d=4):
    q=Q5(n); return ("0,0,.9 1,%d,.9"%q if k%2==0 else "0,0,.4 .5,0,.4 1,%d,.4 1.5,0,.4"%q) if d==2 else ["0,0,1.4 1.5,0,.4 2,%d,1.4 3.5,0,.4"%q,"0,0,.9 1,0,.4 1.5,%d,.9 2.5,0,.4 3,%d,.9"%(q,q)][k%2]
# ---------- B : 7/8
D7=3.5
Q1=["0 E5 1.4|1.5 A5 .9|2.5 E5 .9","0 F5 2.4 v|2.5 E5 .45|3 D5 .45","0 D5 1.4|1.5 G5 .9|2.5 D5 .9","0 E5 2.4 v|2.5 D5 .45|3 C5 .45","0 C5 1.4|1.5 F5 .9|2.5 C5 .9","0 D5 2.4 v|2.5 C5 .45|3 B4 .45","0 B4 .9|1 C5 .45|1.5 D5 .9|2.5 G#4 .9","0 A4 2.9 v"]
Q2=["0 A5 1.4|1.5 C6 .9|2.5 A5 .9","0 A5 2.4 v|2.5 G5 .45|3 F5 .45","0 G5 1.4|1.5 B5 .9|2.5 G5 .9","0 G5 2.4 v|2.5 F5 .45|3 E5 .45","0 F5 1.4|1.5 A5 .9|2.5 F5 .9","0 F5 2.4 v|2.5 E5 .45|3 D5 .45","0 D5 .9|1 E5 .45|1.5 F5 .9|2.5 B4 .9","0 C5 2.9 v"]
RE=[("F","0 A5 2.4 v|2.5 G5 .5|3 A5 .9","0 F5 2.4 v|2.5 E5 .5|3 F5 .9"),("G","0 B5 2.4 v|2.5 A5 .5|3 B5 .9","0 G5 2.4 v|2.5 F5 .5|3 G5 .9"),("Am","0 C6 3.7 v","0 A5 3.7 v"),("Am","","1 B5 .9|2 A5 .9|3 E5 .9"),("F","0 A5 2.4 v|2.5 C6 .5|3 A5 .9","0 F5 2.4 v|2.5 A5 .5|3 F5 .9"),("G","0 G5 1.9 v|2 D5 1.8 v","0 D5 1.9 v|2 B4 1.8 v"),("Cmaj7","0 E5 2.4 v|2.5 F5 .5|3 G5 .9","0 C5 2.4 v|2.5 D5 .5|3 E5 .9"),("E","0 G#5 3.7 v","0 B4 3.7 v")]
S1=[("",J(x4(0,"A4 C5 E5 A5 C6 E6 C6 A5 E5 C5"),"2.5 A4 .9 v")),("","0 D5 .9|1 F5 .45|1.5 A5 1.9 v"),(J(x4(0,"B5 A5 G5 F5 G5 F5 E5 D5 E5 D5"),"2.5 B4 .9 v"),""),("0 C5 .9|1 E5 .45|1.5 G5 1.9 v",""),("",J(x4(0,"F5 C6 A5 F5 C6 A5 F5 C6 A5 C6"),"2.5 F6 .9 v")),("","0 D6 .9|1 A5 .45|1.5 F5 1.9 v"),(J(x4(0,"E5 F5 G#5 A5 B5 C6 D6 C6 B5 A5"),"2.5 G#5 .9 v"),""),("0 A5 2.4 v","2.5 E5 .45|3 G5 .45")]
S2=[("",J(x6(0,"A4 C5 E5 A5 C6 E6"),"1 E6 2.4 v")),(J(x6(0,"D6 A5 F5 D5 F5 A5"),"1 D6 2.4 v"),""),("",J(x4(0,"D6 B5 G5 D5 G5 B5 D6 B5"),"2 G5 1.4 v")),(J(x4(0,"E6 D6 C6 B5 C6 B5 A5 G5"),"2 E5 1.4 v"),""),("",J(x4(0,"A5 G5 F5 E5 F5 G5 A5 B5 C6 A5"),"2.5 C6 .9 v")),(J(x6(0,"F6 D6 A5 D6 A5 F5 A5 F5 D5"),"1.5 F5 1.9 v"),""),("",x4(0,"B4 D5 E5 G#5 B5 D6 B5 G#5 E5 G#5 B5 D6 E6 G#6")),("0 C6 2.9 v","0 E6 2.9 v")]
UN={"Am":[0,3,7,10,7,3,2],"Dm7":[0,3,7,10,7,3,2],"G":[0,4,7,9,7,4,2],"Cmaj7":[0,4,7,11,7,4,2],"F":[0,4,7,11,7,4,2],"Dm":[0,3,7,10,7,3,2],"E":[0,4,7,10,7,4,1]}
NO=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]; nm=lambda m:NO[m%12]+str(m//12-1)
ML="metalSept"; L7="progArp7"; SI="metalSilence"
LB_=[(n,D7,SI,0,ar7(O7[i%4]),"0,0,x" if i<4 else "0,0,3.2","","") for i,n in enumerate(C8)]
LB_+=[(n,D7,L7,2,ar7(O7[(i+1)%4],'n',.5),b7(n,0),Q1[i],"") for i,n in enumerate(C8)]
LB_+=[(n,D7,ML,2,ar7(O7[(i+2)%4]),b7(n,i),"",Q2[i]) for i,n in enumerate(C8)]
LB_+=[(n,4,DE2,4,ar8(O8[i%3]),b4(n,0),p,"" if i!=3 else g) for i,(n,p,g) in enumerate(RE)]
LB_+=[(n,D7,ML,0,ar7(O7[(i+3)%4]),b7(n,1),*S1[i]) for i,n in enumerate(C8)]
LB_+=[(n,D7,ML,0,ar7(O7[i%4]),b7(n,1),*S2[i]) for i,n in enumerate(C8)]
UB=lambda n:' '.join('%g,%d,.42'%(i*.5,o) for i,o in enumerate(UN[n]))
def ug(n,o=24): return '|'.join('%g %s .44'%(i*.5,nm(RH[n]+o+x)) for i,x in enumerate(UN[n]))
UG=lambda n:' '.join('%gn.45@%d*1.1'%(i*.5,RH[n]+12+x) for i,x in enumerate(UN[n]))
LB_+=[(n,D7,SI if i<2 else ML,-60,UG(n),UB(n),ug(n,24) if i>3 else "",ug(n,24) if i<4 else ug(n,36 if RH[n]<33 else 24)) for i,n in enumerate(C8[:7])]
LB_+=[("Am^",D7,CO,-60,"0p.3*.7","0,0,.3","0 E5 .4","0 A5 .4")]
LB_+=[(n,4,DE2,4,ar8(O8[(i+1)%3]),b4(n,1),p,g) for i,(n,p,g) in enumerate(RE)]
LB_+=[(n,D7,ML,3,ar7(O7[(i+1)%4]),b7(n,1),Q2[i] ,Q1[i]) for i,n in enumerate(C8[:7])]
LB_+=[("Am^",8,FN,3,' '.join('%gn7@%d*1.2'%(i*.12,i) for i in range(5))+'/0n.1@0*.01',"0,0,3.8 4,0,3","0 C6 6.5 v","0 E5 1|1 D5 .5|1.5 B4 .5|2 A4 4.8 v")]
# ---------- A : 1, 2, 3, 4, 6 notes par temps
W0=["E5","F5","D5","E5","C5","D5","B4","A4"]
N1=["E5 A5 C6 A5","F5 D5 F5 A5","D5 G5 B5 G5","E5 C5 E5 G5","C5 F5 A5 F5","D5 A4 D5 F5","B4 E5 G#5 B5"]
q1=lambda x:'|'.join('%d %s .92'%(i,n) for i,n in enumerate(x.split()))
sr=lambda x,k:J(serie(0,x,k)); x3=lambda t,a:serie(t,a,3)
N2=["A5 E5 C6 A5","F5 A5 D6 A5","B5 G5 D5 G5","G5 E5 C6 B5","A5 F5 C5 F5","A5 F5 D5 F5","E5 G#5 B5 D6"]
N3=["C6 A5 E5 A5 E5 C5","D6 C6 A5 F5 A5 C6","D6 B5 G5 B5 G5 D5","E5 G5 B5 C6 B5 G5","C6 A5 F5 A5 F5 C5","A4 D5 F5 A5 F5 D5","B5 G#5 E5 G#5 B5 D6"]
N4=["A5 B5 C6 B5 A5 G5 F5 E5","F5 E5 D5 E5 F5 G5 A5 F5","G5 A5 B5 A5 G5 F5 E5 D5","E5 D5 C5 D5 E5 F5 G5 E5","F5 G5 A5 G5 F5 E5 D5 C5","D5 C5 B4 A4 D5 E5 F5 D5","E5 F5 G#5 F5 E5 D5 B4 G#4"]
N4b=["A5 E5 B5 E5 C6 E5 A5 E5","D6 A5 C6 A5 A5 F5 D5 F5","B5 D5 A5 D5 G5 D5 B5 D5","C6 G5 B5 G5 E5 G5 C5 E5","A5 C5 G5 C5 F5 C5 A5 C5","F5 A5 D6 A5 F5 D5 A4 D5","G#5 E5 B5 E5 D6 E5 B5 E5"]
N6=["A4 C5 E5 A5 C6 E6 C6 A5 E5 C5 E5 A5","D6 A5 F5 D5 F5 A5 D6 F6 D6 A5 F5 D5","G4 B4 D5 G5 B5 D6 G5 B5 D6 B5 G5 D5","E6 C6 G5 E5 G5 C6 E6 C6 B5 G5 E5 C5","F5 A5 C6 F6 C6 A5 F5 A5 C6 A5 F5 C5","A5 D6 F6 D6 A5 F5 D5 F5 A5 F5 D5 A4"]
C7=C8[:7]
LA_=[(n,4,SI,1,ar8(O8[i%3],'f',.9),"0,0,x" if i<4 else "0,0,3.7","0 %s 3.8 v"%W0[i] if i>=4 else "","") for i,n in enumerate(C8)]
LA_+=[(n,4,DE2,2,ar8(O8[(i+1)%3],'f'),"0,0,1.9 2,%d,1.8"%Q5(n),"",q1(N1[i]) if i<7 else "0 A5 2.8 v") for i,n in enumerate(C8)]
LA_+=[(n,2,DE2 if i%2==0 else MB,2,ar8(O8[(i+2)%3],'f',1,1.5,4),b4(n,0,2),sr(N2[i],2) if i<7 else "0 A5 1.8 v","") for i,n in enumerate(C8)]
LA_+=[(n,2,MB,1,ar8(O8[i%3],'f',1,1.5,4),b4(n,1,2),"",sr(N3[i],3) if i<7 else "0 A5 1.8 v") for i,n in enumerate(C8)]
RA_=[("F","0 A5 2.4 v|2.5 G5 .5|3 F5 .9",""),("G","0 G5 2.4 v|2.5 A5 .5|3 B5 .9",""),("Cmaj7","0 C6 2.8 v",""),("Am","","0 A5 1.9 v|2 E5 1.8 v"),("Dm7","","0 F5 2.4 v|2.5 E5 .5|3 D5 .9"),("Am","","0 E5 2.8 v"),("Esus4","0 B5 1.8 v|2 A5 1.8 v",""),("E","0 G#5 2.8 v","0 E5 2.8 v")]
LA_+=[(n,4,S_,3,ar8(O8[i%3],'f',.9),"0,0,3.7",p,g) for i,(n,p,g) in enumerate(RA_)]
LA_+=[(n,2,MB,0,ar8(O8[(i+1)%3],'f',1,1.5,4),b4(n,1,2),sr(N4[i],4) if i<7 else "0 A5 1.8 v","") for i,n in enumerate(C8)]
LA_+=[(n,2,MB,0,ar8(O8[(i+2)%3],'f',1,1.5,4),b4(n,1,2),"",sr(N4b[i],4) if i<7 else "0 A5 1.8 v") for i,n in enumerate(C8)]
S6=lambda i:serie(0,N6[i],6)
LA_+=[(n,2,MB,0,ar8(O8[i%3],'f',1,1.5,4),b4(n,1,2),*(("0 %s 1.8 v"%{0:"E6",2:"D6",4:"C6"}[i],S6(i)) if i in(0,2,4) else (S6(i),"0 %s 1.8 v"%{1:"F5",3:"E5",5:"D5"}[i]) if i in(1,3,5) else ("0 G#5 .4|1 G#5 .4","0 B4 .4|1 B4 .4"))) for i,n in enumerate(C7)]
LA_+=[("Am^",2,CO,-60,"0p.3*.7","0,0,.3","0 E6 .4","0 A5 .4")]
F1=["0 A5 2.4 v|2.5 B5 .5|3 C6 .9","0 D6 2.4 v|2.5 C6 .5|3 A5 .9","0 G5 2.4 v|2.5 A5 .5|3 B5 .9","0 C6 2.4 v|2.5 B5 .5|3 G5 .9","0 F5 2.4 v|2.5 G5 .5|3 A5 .9","0 A5 1.9 v|2 F5 1.8 v","0 G#5 1.9 v|2 B5 1.8 v"]
F2=["0 C5 3.7 v","0 F5 3.7 v","0 B4 3.7 v","0 E5 3.7 v","0 A4 3.7 v","0 D5 3.7 v","0 E5 1.9 v|2 D5 1.8 v"]
LA_+=[(n,4,DE2,4,ar8(O8[i%3],'f',1.05),b4(n,1),F1[i],F2[i]) for i,n in enumerate(C7)]
LA_+=[("Am^",8,FN,3,' '.join('%gf7@%d*1.2'%(i*.12,i) for i in range(5))+'/0n.1@0*.01',"0,0,3.8 4,0,3","0 A5 6.5 v","0 C5 3.6 v|4 A4 3.4 v")]
if __name__=='__main__':
    s=lire(sys.argv[1]); out=[]; mi=lambda x:NO.index(x[:-1])+12*int(x[-1])+12; O=[40,45,50,55,59,64]
    for ID,L,bpm,a,o in (("maq-a",LA_,96,sys.argv[3],'phraseSon:"violon"'),("maq-b",LB_,132,sys.argv[4],'phraseSon:"rudess"')):
        p_,c_,t_=ecrire4(L,VH,gH); print(ID,t_,'temps',round(t_*60/bpm,1),'s')
        c_=[re.sub(r'(beats:3\.5,)',r'\1sig:3.5,',c) for c in c_]; a=a.split(',')
        opt='voix:"guitar", guitare:"electric", nappe:"cordesE", %s, soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%((o,)+tuple(a))
        out.append(tete(ID,ID,bpm,MB,"A:5","A",opt,p_,c_))
        for i,(n,d,gr,nap,r,b,p,q) in enumerate(L):
            pcs={(O[k]+int(x))%12 for k,x in enumerate(VH[n].split('-')) if x!='x'}
            for w,z in [('p',z) for z in P(p)]+[('g',z) for z in P(q)]:
                if z[2]>=1.4 and any((mi(z[1])-c)%12 in(1,11) for c in pcs) and mi(z[1])%12 not in pcs: print(ID,i,n,w,z,'frotte')
            for z in P(p):
                for w in P(q):
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(ID,i,n,z,w)
    i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+',\n'.join(out)+',\n'+s[i:])
