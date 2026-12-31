# python3 outils/maquettes/grieg.py <base> <sortie> <opts> — maquette de « Grieg en galop — le roi de la montagne » (31/12 ; thème de Grieg, 1875, domaine public). Accords et doigtés gardés.
# Le thème part de la basse seule, tout bas, et passe à la guitare, puis au violon ; le tempo grimpe à chaque accord (♩ 84 → 179) ; à la fin, des coups et des silences, comme chez Grieg. Une voix à la fois, sauf au sommet.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from locrien import *
VG={"Bm":"x-2-4-4-3-2","D":"x-5-4-2-3-2","Gmaj7":"3-x-4-4-3-2","Em9":"0-x-2-4-3-2","F#7b9":"2-x-2-3-2-3"}
gG=lambda n:"F#:harmonicMinor:4" if n=="F#7b9" else "B:5"
C5=[("Bm",12),("D",4),("Gmaj7",4),("Em9",4),("F#7b9",8)]
def nt(x,o): return x[:-1]+str(int(x[-1])+o)
def seq(N,t0=0,o=0):   # sept notes : six croches, une noire
    n=N.split(); return '|'.join('%g %s %g%s'%(t0+t,nt(x,o),d,v) for x,t,d,v in zip(n,(0,.5,1,1.5,2,2.5,3),(.44,)*6+(.9,),('',)*6+(' v',)))
def tri(N,t0=0,o=0): n=N.split(); return '|'.join('%g %s %g'%(t0+t,nt(x,o),d) for x,t,d in zip(n,(0,.5,1),(.44,.44,.9)))
a1=lambda o,t=0:seq("B4 C#5 D5 E5 F#5 D5 F#5",t,o); a2=lambda o,t=4:J(tri("F5 C#5 F5",t,o),tri("E5 C5 E5",t+2,o))
a3=lambda o,t=8:'|'.join('%g %s .44'%(t+i*.5,nt(x,o)) for i,x in enumerate("B4 C#5 D5 E5 F#5 D5 F#5 B5".split()))
dd=lambda o:'|'.join('%g %s .44'%(i*.5,nt(x,o)) for i,x in enumerate("A5 F#5 D5 F#5".split()))+'|2 %s 1.8 v'%nt("A5",o)
gg=lambda o:seq("G4 A4 B4 C#5 D5 B4 D5",0,o); ee=lambda o:seq("E5 F#5 G5 A5 B5 G5 B5",0,o); f1=lambda o:seq("F#5 G5 A#5 B5 C#6 A#5 C#6",0,o); f2=lambda o:J(tri("D6 A#5 D6",4,o),tri("C#6 A#5 C#6",6,o))
def bth(m): return ' '.join('%g,%d,%g'%x for x in m)   # le thème à la basse, en demi-tons depuis la fondamentale
q=(0,.5,1,1.5,2,2.5,3); l=(.4,)*6+(.8,)
B1=[bth(list(zip(q,(0,2,3,5,7,3,7),l))+[(4,6,.4),(4.5,2,.4),(5,6,.8),(6,5,.4),(6.5,1,.4),(7,5,.8)]+[(8+i*.5,x,.4) for i,x in enumerate((0,2,3,5,7,3,7,12))]),bth([(0,7,.4),(.5,4,.4),(1,0,.4),(1.5,4,.4),(2,7,1.8)]),bth(zip(q,(0,2,4,6,7,4,7),l)),bth(zip(q,(0,2,3,5,7,3,7),l)),bth(list(zip(q,(0,1,4,5,7,4,7),l))+[(4,8,.4),(4.5,4,.4),(5,8,.8),(6,7,.4),(6.5,4,.4),(7,7,.8)])]
def rep4(p,d): return ' '.join(' '.join('%g,%s'%(float(x.split(',')[0])+4*b,x.split(',',1)[1]) for x in p.split()) for b in range(d//4))
def gt(ps,d,k=0): return '/'.join(ps[(b+k)%len(ps)] for b in range(d//4))
P2=["1k.2@1*1.1 3k.2@1*1.1","1k.2@1*1.1 3k.45@0*1.2"]; P3=["1k.2@0*1.2 2.5k.17@1*1 3k.45@0*1.3","1k.2@0*1.2 1.5k.17@1*1 3k.2@0*1.2"]; P4_=["1.5k.17@1*1.1 1.25k.17@1*.9 3.25k.17@1*1 3.5k.4@0*1.3","1.25k.17@1*1 1.5k.2@0*1.2 3.5k.17@1*1.1"]; P4_[0]="1.25k.17@1*.9 1.5k.17@1*1.1 3.25k.17@1*1 3.5k.4@0*1.3"
b2_="0,0,.4 2,0,.4"; b3x="0,0,.4 1.5,0,.3 2,0,.4 3.5,0,.3"; gal="0,0,.3 .5,0,.2 .75,0,.2 1,0,.2 2,0,.3 2.5,0,.2 2.75,0,.2 3,0,.2"; gal2="0,0,.3 .5,0,.2 .75,0,.2 1,0,.2 2,0,.3 2.5,0,.2 2.75,0,.2 3,{0},.3"
SW3.update({"Bm":"F#3 B3 F#4 B4 D5 F#5","Em":"B3 E4 G4 B4 E5 G5","F#":"C#4 F#4 A#4 C#5 F#5 A#5","G":"D3 G3 D4 G4 B4 D5"})
def force(b,f): return ' '.join('%s,%g'%(x,f) for x in b.split())
MG=[]
nu=["0n.1@0*.01"]
st=[ # (rythme, nappe, coups, basse, [(violon, guitare)] par accord)
 (S_,-60,nu,None,[("","")]*5),
 (S_,-60,None,b2_,[("",J(a1(-1),a2(-1),a3(-1))),("",dd(-1)),("0 F#5 3.8 v",""),("0 F#5 3.8 v",""),("0 G5 7.6 v","")]),
 (PA3,1,P2,b3x,[(J(a1(0),a2(0),a3(0)),""),(dd(0),""),("","0 F#4 3.8 v"),("","0 F#4 3.8 v"),(J(f1(-1),f2(-1)),"")]),
 ("metalGalopLeger",2,P3,gal,[(a1(0),a2(0)),("",dd(0)),(gg(1),""),("",J(v6("Em",0),w6("Em",1),"2 B5 1.8 v")),("0 C#6 3.6 v",J(t3(4,"A#5 C#5 F#5",4),"6 G5 1.8 v"))]),
 ("metalGalop",3,P4_,gal,[(J(a1(1),a2(1),a3(0)),J(a1(0),a2(0))),(dd(0),""),("",J(v6("G",0),w6("G",1),"2 F#5 1.8 v")),("0 F#6 3.8 v",""),(J(f1(0),"4 G6 3.6 v"),J("0 F#5 3.6 v",v6("F#",4),w6("F#",5),"6 A#5 1.8 v"))])]
i=0; X=[]
for k,(gr,nap,co,ba,T) in enumerate(st):
    for q_,((n,d),(p,so)) in enumerate(zip(C5,T)):
        if k==0: g,b='/'.join(nu*(d//4)),force(B1[q_],(.09,.11,.15,.2,.28)[q_])
        else:
            g=gt(["1k.2@1*1 3k.2@1*1"] if co is None else co,d,q_); b=rep4(ba,d)
        if k==3 and n=="Bm": p,so=J(a1(0),a3(0)),a2(0)
        MG.append((n,d,gr if k!=1 or q_<2 else TI,nap,g,b,p,so)); X.append(round(.75*(1.6/.75)**(i/24),3)); i+=1
MG+=[("Bm",4,CO,-60,"0p.25*.85","0,0,.3","0 B5 .4","0 B4 .4"),("Bm",4,CO,-60,"0p.25*.85","0,0,.3","0 B5 .4","0 B4 .4"),("Bm",4,S_,-60,"0n.1@0*.01","0,0,x","",a1(-1).rsplit('|',1)[0]),("F#7b9",4,CO,-60,"0p.25*.85","0,0,.3","0 A#5 .4","0 F#5 .4"),("Bm",8,FN,3,"0r7*1.4/0n.1@0*.01","0,0,3.8 4,0,3","0 B5 6.5 v","0 D5 6.5 v")]
X+=[1.5,1.5,1,1.5,1.2]
ANC='vel:fant?0.2:(k?0.64:0.72), role:fant?"fantome"'
def moteur(s): return rep(s,ANC,'vel:(fant?0.2:(k?0.64:0.72))*(typeof x[3]==="number"?x[3]:1), role:fant?"fantome"')   # 4e valeur d'une note de basse : sa force
def avec(ch): return [re.sub(r'(beats:[\d.]+,)',r'\1tempoX:%g,'%x,c,count=1) for c,x in zip(ch,X)]
if __name__=='__main__':
    s=moteur(lire(sys.argv[1])); p_,c_,t_=ecrire4(MG,VG,gG); print(t_,'temps,',round(sum(y[1]/x for y,x in zip(MG,X))*60/112,1),'s ; tempo',[round(112*x) for x in X][::5])
    o='voix:"guitar", guitare:"electric", nappe:"cordesE", phraseSon:"violon", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%tuple(sys.argv[3].split(','))
    G=tete("maq-a","A",112,"metalGalop","B:5","B",o,p_,avec(c_)); i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+G+',\n'+s[i:])
