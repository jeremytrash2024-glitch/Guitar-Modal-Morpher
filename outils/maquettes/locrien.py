# python3 outils/maquettes/locrien.py <base> <sortie> <optsA> <optsB> — deux maquettes pour « Djent locrien » (31/12). Départ : la mélodie, un refrain qui se chante, comme dans la plupart de ses préférées.
# A « Le triton qui danse », ♩ 112 : une phrase de basse sur Mi–Si♭, un refrain qui se chante (Ré m, Si♭, Fa, Do), les deux ensemble à la fin, et le Mi monte enfin sur Fa. B « La falaise », ♩ 76 : on grimpe de Mi à Si♭ sur la corde de La, on tombe, on regrimpe plus haut (construction du Mur qui monte en Mi).
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from poly import *
S_,TI,DE2,LG,CO,FN,PA3="metalSilence","metalTic","metalDemi","progLarge","metalCoup","metalFin","metalPas"
KL="E:6"; gL=lambda n:KL
VT={"Dm":"x-5-7-7-6-x","Bb":"6-x-8-7-6-x","F":"x-8-7-5-6-x","C":"x-3-5-5-5-x","Em7b5":"x-7-8-7-8-x","Gm":"x-10-12-12-11-x","C^":"x-x-10-12-13-12","F^":"x-8-10-10-10-x"}
SI={"Em7b5":(6,5,3,1,3,1),"F":(7,5,4,2,4,2),"F^":(7,5,4,2,4,2),"Dm":(7,5,3,2,3,2),"Bb":(7,5,4,2,4,2),"C":(7,5,4,2,4,2),"C^":(7,5,4,2,4,2),"Gm":(7,5,3,2,3,2)}
def th(n,fin=0):   # la phrase de basse, deux mesures
    a,b,c,d,e,f=SI[n]; return f"0,0,.4 .75,0,.2 1.5,{a},.4 2,{b},.4 2.5,{c},.6 3.5,0,.4 4,0,.4 4.75,0,.2 5.5,{d},.9 6.5,{e},.4 7,{f},.4 7.5,{fin},.4"
dr=lambda n:"0,0,.4 .75,0,.2 1.5,0,.4 2.5,0,.9 3.5,0,.4 4,0,.4 4.75,0,.2 5.5,0,.4 6.5,0,.4 7.5,0,.4"
lg="0,0,1.4 1.5,0,.4 2,0,1.4 3.5,0,.4 4,0,1.4 5.5,0,.4 6,0,1.8"
PK=["1k.2@0*1.2 2.25k.17@1*1 3k.45@0*1.35","1k.2@0*1.2 1.25k.17@1*1 3k.2@0*1.2 3.25k.17@1*1",".5k.17@1*1 1k.45@0*1.3 3k.2@0*1.2"]; pk=lambda i:PK[i%3]+'/'+PK[(i+1)%3]
BO="metalBoite"
R1=[("Dm","0 A5 1|1 F5 .5|1.5 G5 .5|2 A5 1.9 v|4 C6 1.5 v|5.5 A#5 .5|6 A5 1.9 v"),("Bb","0 A#5 1|1 F5 .5|1.5 A5 .5|2 A#5 1.9 v|4 D6 1.5 v|5.5 C6 .5|6 A#5 1.9 v"),("F","0 C6 1|1 A5 .5|1.5 A#5 .5|2 C6 1.9 v|4 F6 1.5 v|5.5 E6 .5|6 C6 1.9 v"),("C","0 E6 1|1 D6 .5|1.5 C6 .5|2 G5 1.9 v|4 C6 1|5 D6 1|6 E6 1.8 v")]
R2=["0 F5 1|1 D5 .5|1.5 E5 .5|2 F5 1.9 v|4 A5 1.5 v|5.5 G5 .5|6 F5 1.9 v","0 F5 1|1 D5 .5|1.5 F5 .5|2 F5 1.9 v|4 A#5 1.5 v|5.5 A5 .5|6 F5 1.9 v","0 A5 1|1 F5 .5|1.5 G5 .5|2 A5 1.9 v|4 C6 1.5 v|5.5 C6 .5|6 A5 1.9 v","0 G5 1|1 F5 .5|1.5 E5 .5|2 E5 1.9 v|4 E5 1|5 F5 1|6 G5 1.8 v"]
AL=[("Dm",8,S_,2,LB[0]+'/'+LB[1],"0,0,x 4,0,x","",""),("Bb",8,S_,2,LB[2]+'/'+LB[0],"0,0,3.8 4,0,3.6","",""),("F",8,S_,3,LB[1]+'/'+LB[2],"0,0,3.8 4,0,3.6","4 C6 1.5 v|5.5 A#5 .5|6 A5 1.9 v",""),("C",8,S_,3,LB[0]+'/'+LB[1],"0,0,3.8 4,0,3.6","0 G5 3.6 v|4 C6 1|5 D6 1|6 E6 1.8 v",""),
 ("Em7b5",8,TI,-60,"0n.1@0*.01/0n.1@0*.01",th("Em7b5"),"",""),("Em7b5",8,TI,-6,"0n.1@0*.01/3k.45@0*1.3",th("Em7b5"),"",""),
 ("Em7b5",8,BO,-3,pk(0),th("Em7b5",1),"2 G5 .5|2.5 A5 .5|3 A#5 1.4 v|4.5 A5 .5|5 G5 2.8 v",""),("F",8,BO,-3,pk(1),th("F",-1),"2 A5 .5|2.5 A#5 .5|3 C6 1.4 v|4.5 A#5 .5|5 A5 2.8 v",""),
 ("Em7b5",8,BO,-2,pk(2),th("Em7b5",1),"","0 A#5 1|1 A5 .5|1.5 G5 .5|2 E5 1.9 v|4 G5 1|5 F5 .5|5.5 D5 .5|6 E5 1.9 v"),("F",8,BO,-2,pk(0),th("F"),"4 C6 1|5 E6 1|6 F6 1.9 v","0 C6 1|1 A#5 .5|1.5 A5 .5|2 F5 1.9 v")]
AL+=[(n,8,DE2,3,LB[i%3]+'/'+LB[(i+1)%3],lg,R2[i] if i>1 else "",m) for i,(n,m) in enumerate(R1)]
SW3={"Gm":"D3 G3 D4 G4 A#4 D5","C":"G3 C4 G4 C5 E5 G5","F":"C4 F4 A4 C5 F5 A5","Bb":"F3 A#3 F4 A#4 D5 F5","E":"E4 G4 A#4 E5 G5 A#5","Dm":"A3 D4 A4 D5 F5 A5","Am":"E3 A3 E4 A4 C5 E5"}
v6=lambda n,t:serie(t,SW3[n],6); w6=lambda n,t:serie(t,' '.join(reversed(SW3[n].split())),6)
AL+=[("Gm",8,BO,1,pk(1),dr("Gm"),"",J("0 D6 1|1 A#5 .5|1.5 C6 .5|2 D6 1.9 v",v6("Gm",4),"5 G5 2.8 v")),("C^",8,BO,1,pk(2),dr("C^"),"4 G5 3.6 v",J(t3(0,"E5 G4 C5",4),t3(2,"G5 C5 E5",4),"4 C6 1|5 D6 1|6 E6 1.8 v")),
 ("F^",8,BO,1,pk(0),dr("F^"),"0 A5 3.6 v",J(v6("F",0),w6("F",1),v6("F",2),"3 C6 1.4 v|4.5 A#5 .5|5 A5 2.8 v")),("Bb",8,BO,1,pk(1),dr("Bb"),"4 D6 3.6 v",J(t3(0,"D5 F4 A#4",4),t3(2,"F5 A#4 D5",4),"4 A#5 1|5 C6 1|6 D6 1.8 v")),
 ("Em7b5",8,BO,1,pk(2),dr("Em7b5"),"0 A#5 7.6 v",J(v6("E",0),w6("E",1),t3(2,"A#5 E5 G5",4),"4 D6 1|5 C6 1|6 A#5 1.8 v")),("Em7b5",4,CO,-60,"0p.3*1.3","0,0,.3","","2 E5 1.8 v")]
AL+=[(n,8,BO,4,pk(i),th(n),m,R2[i]) for i,(n,m) in enumerate(R1)]
AL+=[("Em7b5",8,DE2,3,LB[0]+'/'+LB[1],lg,"0 A#5 1|1 A5 .5|1.5 G5 .5|2 E5 1.9 v|4 G5 1.5 v|5.5 F5 .5|6 E5 1.9 v","0 G5 3.6 v|4 A#4 3.6 v"),("F",8,FN,4,"0r7*1.2/0n.1@0*.01","0,0,3.8 4,0,3","0 F5 1|1 A5 1|2 C6 5.5 v","0 C5 1|1 F5 1|2 A5 5.5 v")]
# ---------- B : la falaise
VF={"Em7b5":"x-7-8-7-8-x","F":"x-8-10-10-10-x","Gm":"x-10-12-12-11-x","Am":"x-12-14-14-13-x","Bb":"x-13-15-15-15-x","C":"x-x-10-12-13-12","Dm":"x-x-12-14-15-13","F^":"x-8-7-5-6-x"}
ar=lambda i,d=8:'/'.join(LB[(i+k)%3] for k in range(d//4)); l1="0,0,3.8 4,0,3.6"; l4="0,0,3.6"; ps="0,0,.9 1.5,0,.4 2,0,.9 4,0,.9 5.5,0,.4 6,0,.9 7,0,.8"; p44="0,0,.9 1.5,0,.4 2,0,.9 3,0,.8"
BF=[("Em7b5",8,S_,2,ar(0),"0,0,x 4,0,x","",""),("F",8,S_,2,ar(1),l1,"0 E5 1|1 F5 1|2 A5 5.6 v",""),("Gm",8,S_,3,ar(2),l1,"0 F5 1|1 G5 1|2 A#5 5.6 v","4 D5 1|5 C5 1|6 A#4 1.8 v"),("Am",4,S_,3,ar(0,4),l4,"0 G5 .5|.5 A5 .5|1 C6 2.8 v",""),
 ("Bb",12,PA3,4,ar(1,12),"0,0,3.8 4,0,3.8 8,0,3.6","0 A5 1|1 A#5 1|2 D6 6 v","4 F5 1|5 G5 1|6 A#5 5.6 v"),
 ("Gm",4,PA3,2,ar(0,4),p44,"","0 D6 1|1 C6 .5|1.5 A#5 .5|2 G5 1.8 v"),("F",4,PA3,2,ar(1,4),p44,"","0 C6 1|1 A#5 .5|1.5 A5 .5|2 F5 1.8 v"),("Em7b5",8,PA3,1,ar(2),ps,"4 A#5 1|5 G5 1|6 E5 1.8 v","0 A#5 1|1 A5 .5|1.5 G5 .5|2 E5 5.6 v"),
 ("Em7b5",8,DE2,2,ar(0),ps,"0 D5 1|1 E5 1|2 G5 5.6 v","4 A#4 1|5 D5 1|6 E5 1.8 v"),("F",8,DE2,2,ar(1),ps,"0 E5 1|1 F5 1|2 A5 5.6 v","4 C5 1|5 E5 1|6 F5 1.8 v"),("Gm",4,DE2,3,ar(2,4),p44,"0 F5 .5|.5 G5 .5|1 A#5 2.8 v",""),("Am",4,DE2,3,ar(0,4),p44,"","0 G5 .5|.5 A5 .5|1 C6 2.8 v"),
 ("Bb",8,DE2,4,ar(1),ps,"0 A5 1|1 A#5 1|2 D6 5.6 v","4 F5 1|5 A#5 1|6 F6 1.8 v")]
v8=lambda n,t:serie(t,SW3[n]+' '+{"Dm":"D6 A5","C":"C6 G5","Bb":"A#5 F5","Am":"A5 E5"}[n],8)
k4=["0k.15@0*1.3 1k.15@1*1.1 1.75k.3@0*1.3 3k.15@1*1.1",".5k.15@1*1.1 1k.3@0*1.3 2.75k.15@1*1.1 3.25k.15@0*1.2"]; c4="0,0,.4 .5,0,.4 1.5,0,.4 2,0,.9 3.5,0,.4"
SO=[("Dm","0 D6 3.6 v",J(v8("Dm",0),"1 A5 2.8 v")),("C","",J("0 G5 .5|.5 C6 .5|1 E6 1.4 v",t9(2.5,"G5 C5 E5",3),"3.5 G5 .45")),("Bb","0 D6 3.6 v",J(v8("Bb",0),v8("Bb",1),"2 F5 1.9 v")),("Am","",J("0 E5 .5|.5 A5 .5|1 C6 2.8 v")),
 ("Dm","0 F6 3.6 v",J(t9(0,"F5 A4 D5",3),t9(1,"A5 D5 F5",3),"2 D6 1.9 v")),("C","0 E6 3.6 v",J(t9(0,"E5 G4 C5",3),t9(1,"G5 C5 E5",3),"2 C6 1.9 v")),("Bb","0 D6 1|1 F6 2.8 v",J(v8("Bb",0),v8("Bb",1),v8("Bb",2),"3 A#5 .9 v")),("Bb","0 F6 3.6 v",J(t9(0,"D5 F4 A#4",3),t9(1,"F5 A#4 D5",3),t9(2,"A#5 D5 F5",3),"3 D6 .9 v"))]
BF+=[(n,4,"metalDispute",3,k4[i%2],c4,p,g) for i,(n,p,g) in enumerate(SO)]
BF+=[("Em7b5",8,S_,-60,"0n3.6@70*1.4/0n3.6@64*1.5","0,0,x 4,0,x","",""),
 ("Em7b5",8,PA3,3,ar(0),l1,"4 E5 1|5 F5 1|6 G5 1.8 v","0 D5 1|1 E5 1|2 G5 1.9 v"),("F^",8,DE2,4,ar(1),ps,"0 F5 1|1 G5 1|2 A5 1.9 v|4 A#5 1|5 C6 1|6 F6 1.9 v","2 C5 1|3 F5 1|4 G5 1|5 A5 1|6 C6 1.9 v"),("F^",8,FN,4,"0r7*1.2/0n.1@0*.01","0,0,3.8 4,0,3","0 F6 7 v","0 A5 7 v")]
BOITE='\nmetalBoite:{label:"🤘 Le triton danse", hidden:true, kit:"metal", drum:{kick:[[0,1],[.75,.55],[1.5,.9],[2.5,.7],[3.5,.6]],snare:[[1,.85],[3,1]],hihat:[[0,.5],[.5,.35],[1,.5],[1.5,.35],[2,.5],[2.5,.35],[3,.5],[3.5,.35]]}, guitar:{mode:"strum",hits:[[0,.9]]}},'
if __name__=='__main__':
    s=lire(sys.argv[1]); pa,ca,ta=ecrire4(AL,VT,gL); pb,cb,tb=ecrire4(BF,VF,gL); print('A',ta,round(ta*60/112),'s ; B',tb,round(tb*60/76),'s')
    o='voix:"guitar", guitare:"electric", nappe:"cordesE", phraseSon:"%s", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'
    G=tete("maq-a","A",112,"metalDemi",KL,"E",o%("rudess",*sys.argv[3].split(',')),pa,ca)+',\n'+tete("maq-b","B",76,"metalDemi",KL,"E",o%("violon",*sys.argv[4].split(',')),pb,cb)
    i=s.index('{id:"metal-heavy-phrygien"'); s=s[:i]+G+',\n'+s[i:]
    s=rep(s,'\nmetalGalop:{label:',BOITE+'\nmetalGalop:{label:'); s=rep(s,'metalSilence metalCoeur ','metalSilence metalBoite metalCoeur '); s=rep(s,'metalCoeur:"guitar", ','metalCoeur:"guitar", metalBoite:"guitar", ')
    open(sys.argv[2],'w',encoding='utf-8').write(s)
    N={n:i for i,n in enumerate(["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"])}; O=[40,45,50,55,59,64]; mi=lambda x:N[x[:-1]]+12*int(x[-1])+12
    for nom,L,V_ in (('A',AL,VT),('B',BF,VF)):
        for i,(n,d,gr,nap,r,b,p,q) in enumerate(L):
            v=[O[k]+int(x) for k,x in enumerate(V_[n].split('-')) if x!='x']; pcs={x%12 for x in v}
            for w,z in [('p',z) for z in P(p)]+[('g',z) for z in P(q)]:
                assert mi(z[1])%12 in (4,5,7,9,10,0,2),z
                if z[2]>=1.4 and mi(z[1])%12 not in pcs and any((mi(z[1])-c)%12 in(1,11) for c in pcs): print(nom,i,n,w,z,'frotte')
            for z in P(p):
                for w in P(q):
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.8 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(nom,i,n,z,w)
