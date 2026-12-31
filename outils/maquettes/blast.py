# python3 outils/maquettes/blast.py <base> <sortie> — deux maquettes pour « Blast glacial » (31/12, réponse C) : A rapide au trémolo, B lente. Un seul tour écrit (copié trois fois).
import sys; sys.path.insert(0,'outils')
from patch1976 import *
MOTS['z']='trémolo'
def ecrire4(L,V,gam):
    ph=[]; ch=[]; t0=0
    for n,d,gr,nap,g,b,p_,s_ in L:
        ph+=[[z[1],round(t0+z[0],3),z[2]]+z[3:] for z in P(p_)]; t0+=d
        r=[mes(x) for x in g.split('/')]; so=P(s_); bb=B(b); so_=j(so)
        for q in so+P(p_): assert q[0]+q[2]<=d+1e-3,(n,d,q)
        ch.append('{name:"%s",beats:%g,voicing:"%s",scale:"%s",groove:"%s",riff:%s,basseLigne:%s,nappeDb:%d,soloEcrit:%s}'%(n.rstrip("^*"),d,V[n],gam(n),gr,j(r),j(bb),nap,so_))
    return ph,ch,t0
def serie(t,notes,par): N=notes.split(); return '|'.join('%g %s %g'%(round(t+i/par,3),n,round(.96/par,3)) for i,n in enumerate(N))
def tete(ID,nom,tempo,gr,K,rac,opts,ph,ch): return '''{id:"%s", lecons:{modal:2}, root:"%s", scale:"%s", fondamentale:"nom", feel:"droit", echo:true, nappeAccord:true, soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, jeuVivant:true, %s,
name:"%s", tempo:%d, groove:"%s", desc:"maquette",
phrase:%s,
chords:[%s]}'''%(ID,rac,K,opts,nom,tempo,gr,j(ph),',\n'.join(ch))
# ---------- A : le Ré gelé (corde de Sol, case 7, sous cinq accords), ♩ 172
VA={"Dm":"x-5-7-7-6-x","Bb":"6-x-8-7-6-x","Gm":"x-10-8-7-8-x","Ebmaj7":"x-6-8-7-8-x","Asus4":"5-x-7-7-5-x","A":"5-x-7-6-5-x","F":"x-8-7-5-6-x","C":"x-3-5-5-5-x"}
gA=lambda n:{"Ebmaj7":"D:2","A":"D:harmonicMinor:0"}.get(n,"D:5")
RA={"Dm":38,"Bb":34,"Gm":31,"Ebmaj7":39,"Asus4":33,"A":33,"F":29,"C":36}
SA={"Dm":"A3 D4 A4 D5 F5 A5 D6 A5","Bb":"F3 A#3 F4 A#4 D5 F5 A#5 F5","Gm":"D3 G3 D4 G4 A#4 D5 G5 D5","Ebmaj7":"A#3 D#4 A#4 D#5 G5 A#5 D#6 A#5","A":"E3 A3 E4 A4 C#5 E5 A5 E5"}
up=lambda n,t:serie(t,SA[n],4); dn=lambda n,t:serie(t,' '.join(reversed(SA[n].split()[:7]))+' '+SA[n].split()[1],4); tp=lambda t,c,k:serie(t,' '.join([c]*k),4)
CAL="0n7@0*1.6 2n5@2*1.3/0n4@1*1.2 2n5@2*1.3/0n7@3*1.5 2n5@2*1.3/0n4@1*1.2 2n5@2*1.2"
R4=["0k.3@0*1.25 1.5k.25@1*1 2.5k.3@0*1.2 3.5k.5@0*1.25",".5k.25@1*1 1k.3@0*1.2 2.5k.8@0*1.25 3.5k.25@1*1","0k.8@0*1.3 1.5k.25@1*1 2k.25@1*.95 3k.3@0*1.2 3.5k.25@1*1","0k.3@0*1.25 .5k.25@1*1 2k.3@0*1.2 2.5k.25@1*1 3.5k.5@0*1.25"]
fk=lambda i:R4[i%4]+'/'+R4[(i+1)%4]
LB=["0n4@0*1.2 1n3@1*.9 2n2@2*1 3n1@3*1.1","0n4@0*1.2 1n3@2*.9 2n2@3*1.1 3n1@1*.9","0n4@0*1.2 1.5n2.5@1*.9 2n2@2*1 3n1@3*1.1"]; lb=lambda i:LB[i%3]+'/'+LB[(i+1)%3]
def bs(n): q=12 if RA[n]+12<=48 else -5; return f"0,0,.9 1.5,0,.4 2,0,.9 3.5,0,.4 4,0,.9 5.5,0,.4 6.5,{q},.4 7.5,0,.4"
bl=lambda n:"0,0,3.4 4,0,1.9 6,0,1.8"
nu="0,0,x 4,0,x 8,0,x 12,0,x"; te="0,0,3.8 4,0,3.8 8,0,3.8 12,0,3.8"
Si,Lg="metalSilence","progLarge"; BL,BD="blast","metalBlastLeger"
A_=[("Dm",16,Si,2,CAL,nu,"",""),("Bb",16,Si,2,CAL,nu,"",""),("Gm",16,Si,2,CAL,te,"",""),("Asus4",16,Si,2,CAL,te,"8 D6 7.5 v","")]
P1=[("Dm","0 F5 4 z|4 A5 2 z|6 D6 2 z",""),("Bb","0 F5 4 z|4 A#5 2 z|6 D6 2 z",""),("Gm","0 G5 4 z|4 A#5 2 z|6 D6 2 z",""),("Ebmaj7","0 A#5 4 z|4 G5 2 z|6 D6 2 z",""),("Dm","0 D6 4 z|4 C6 2 z|6 A5 2 z","0 F6 7.6 v"),("Bb","0 A#5 4 z|4 A5 2 z|6 F5 2 z","0 D6 7.6 v"),("Asus4","0 E5 4 z|4 D5 4 z","0 A5 7.6 v"),("A","0 C#5 7.6 z","0 E6 7.4 v")]
A_+=[(n,8,BD if i<4 else BL,-3 if i<4 else -1,fk(i),bs(n),p,g) for i,(n,g,p) in enumerate(P1)]
DE_=[("F","0 A5 3 v|3 C6 1|4 F6 3.6 v",""),("C","0 E6 3 v|3 D6 1|4 C6 3.6 v",""),("Gm","0 A#5 3 v|3 C6 1|4 D6 3.6 v",""),("Bb","0 D6 1|1 C6 1|2 A#5 5.6 v",""),("F","0 A5 3 v|3 C6 1|4 F6 3.6 v","0 F5 3 v|3 A5 1|4 C6 3.6 v"),("C","0 E6 3 v|3 D6 1|4 C6 3.6 v","0 C6 3 v|3 A#5 1|4 G5 3.6 v"),("Ebmaj7","0 A#5 3 v|3 D6 1|4 G6 3.6 v","0 G5 3 v|3 A#5 1|4 D6 3.6 v"),("Asus4","0 E6 4 v|4 D6 3.6 v","0 A5 7.6 v")]
A_+=[(n,8,Lg,1 if i<4 else 2,lb(i),bl(n),p,g) for i,(n,p,g) in enumerate(DE_)]
SO=[("Dm",J(up("Dm",0),"2 D6 1.9 v",dn("Dm",4),"6 F5 1.9 v"),""),("Bb",J(tp(0,"F5 A#4 D5",4),"3 F5 .9 v",tp(4,"A#5 D5 F5",4),"7 A#5 .9 v"),""),("Gm",J(up("Gm",0),dn("Gm",2),"4 G5 1.9 v",up("Gm",6)),""),("Ebmaj7",J(tp(0,"G5 A#4 D#5",4),tp(3,"A#5 D#5 G5",4),"6 A#5 1.9 v"),"0 D6 7.6 v"),
 ("Dm",J(up("Dm",0),dn("Dm",2),up("Dm",4),"6 D6 1.9 v"),""),("Bb","0 A#5 3 v|3 A5 1|4 F5 3.6 v","4 D6 3.6 v"),("Asus4",J(tp(0,"E5 A4 D5",8),"6 E5 1.9 v"),""),("A",J(up("A",0),dn("A",2),"4 C#6 3.5 v"),"4 E6 3.5 v")]
A_+=[(n,8,BL,-1,fk(i+2),bs(n),p,g) for i,(n,g,p) in enumerate(SO)]
A_+=[("Asus4",4,"metalCoup",-60,"0p.3*1.2 2n1.9@62*1.7","0,0,.3","",""),("A",4,Si,-60,"0n3.6@61*1.8","0,0,x","","")]
FI=[("Dm","0 A5 3 v|3 C6 1|4 F6 3.6 v","0 F5 4 z|4 A5 2 z|6 D6 2 z"),("Bb","0 D6 3 v|3 C6 1|4 A#5 3.6 v","0 F5 4 z|4 D5 4 z"),("Gm","0 A#5 3 v|3 C6 1|4 D6 3.6 v","0 G5 4 z|4 A#5 4 z"),("Ebmaj7","0 A#5 3 v|3 D6 1|4 G6 3.6 v","0 G5 4 z|4 A#5 4 z")]
A_+=[(n,8,BL,3,fk(i),bs(n),p,g) for i,(n,p,g) in enumerate(FI)]+[("Dm",16,"metalFin",3,"0p12*1.2/0n.2@2*.01/0n.2@2*.01/0n.2@2*.01","0,0,3.8 4,0,3.8 8,0,3.8 12,0,3","0 F6 1|1 E6 1|2 D6 12 v","0 F5 2 z|2 D5 12 v")]
# ---------- B : l'écho, ♩ 66
VB={"C#m":"x-4-6-6-5-x","A":"5-x-7-6-5-x","E":"x-7-6-4-5-x","G#m":"4-x-6-4-4-x","F#m":"x-9-11-11-10-x","D":"x-5-7-7-7-x","G#":"4-x-6-5-4-x","B":"7-x-9-8-7-x"}
gB=lambda n:{"D":"C#:2","G#":"C#:harmonicMinor:0"}.get(n,"C#:5")
SB={"A":"E3 A3 E4 A4 C#5 E5 A5 E5","B":"F#3 B3 F#4 B4 D#5 F#5 B5 F#5","C#m":"G#3 C#4 G#4 C#5 E5 G#5 C#6 G#5","F#m":"C#3 F#3 C#4 F#4 A4 C#5 F#5 C#5","D":"A3 D4 A4 D5 F#5 A5 D6 A5","G#":"D#3 G#3 D#4 G#4 C5 D#5 G#5 D#5"}
u8=lambda n,t:serie(t,SB[n],8); d8=lambda n,t:serie(t,' '.join(reversed(SB[n].split()[:7]))+' '+SB[n].split()[1],8); t9=lambda t,c,k:serie(t,' '.join([c]*k),9)
NB=["0r3.6*1.1 3.5u.3*.8","0p1.4*1.1 1.5h.3*.8 2.5d1.4@1*.9","0r2.4*1.1 2.5h.3*.8 3h.9*.9","0p.4*1 1h.3*.8 1.5h2.3*1.1"]; nb=lambda i:NB[i%4]+'/'+NB[(i+1)%4]
PA,DM,BZ="metalPas","metalDemi","metalBlizzard"
def cal_(t,x): return '|'.join('%g %s'%(float(y.split(' ',1)[0])+t,y.split(' ',1)[1]) for y in x.split('|'))
c1="0 G#5 1|1 F#5 .5|1.5 E5 .5|2 C#5 1.9 v"; c2="0 E5 1|1 F#5 .5|1.5 E5 .5|2 A5 1.9 v"
lo="0,0,3.8 4,0,3.6"; pas="0,0,.9 1.5,0,.4 2.5,0,.9 4,0,.9 5.5,0,.4 6.5,0,.4 7,7,.8"; pas5=pas.replace(",7,.8",",-5,.8"); p4="0,0,.4 .5,0,.4 1.5,0,.4 2,0,.4 2.75,0,.2 3.5,0,.4"
B_=[("C#m",8,Si,0,"0r3.6*1.1/0r3.6*1","0,0,x 4,0,x","",""),("C#m",8,Si,0,nb(0),"0,0,x 4,0,x",cal_(4,c1),c1),("A",8,Si,0,nb(2),lo,cal_(4,c2),c2),
 ("E",8,Si,1,nb(1),lo,"4 G#5 1|5 B5 .5|5.5 G#5 .5|6 F#5 1.9 v","0 G#5 1|1 B5 .5|1.5 G#5 .5|2 E5 1.9 v"),("G#m",8,Si,1,nb(3),lo,"4 D#5 1|5 E5 .5|5.5 D#5 .5|6 G#5 1.9 v","0 D#5 1|1 E5 .5|1.5 D#5 .5|2 B4 1.9 v"),
 ("F#m",8,PA,0,nb(0),pas,"3.5 A5 1|4.5 G#5 .5|5 F#5 .5|5.5 C#6 2.3 v","0 A5 1|1 G#5 .5|1.5 F#5 .5|2 C#6 1.4 v"),("D",8,PA,0,nb(2),pas5,"3 F#5 1|4 E5 .5|4.5 D5 .5|5 D6 2.8 v","0 F#5 1|1 E5 .5|1.5 D5 .5|2 A5 .9 v"),
 ("C#m",8,DM,1,nb(1),pas,"2 E5 .5|2.5 G#5 .5|3 B5 .9 v|6 C#6 .5|6.5 B5 .5|7 E6 .9 v","0 E5 .5|.5 G#5 .5|1 C#6 .9 v|4 C#6 .5|4.5 B5 .5|5 G#5 .9 v"),("G#",8,DM,2,nb(3),pas,"1 C6 .5|1.5 D#6 .4|2.5 D#6 .4|3.5 D#6 .4|4 D#6 3.6 v","0 C6 .5|.5 D#6 .4|2 D#6 .4|3 D#6 .4|4 G#5 3.6 v")]
SQ=[("A",J(u8("A",0),"1 A5 2.8 v"),"0 C#6 3.6 v"),("B",J(u8("B",0),d8("B",1),"2 F#5 1.9 v"),"0 D#6 3.6 v"),("C#m",J(u8("C#m",0),d8("C#m",1),u8("C#m",2),"3 C#6 .9 v"),"0 E6 3.6 v"),("C#m",J(t9(0,"G#5 C#5 E5",9),"3 G#5 .9 v"),"0 G#5 2.8 v"),
 ("F#m",J(t9(0,"C#6 F#5 A5",6),"2 C#6 1.9 v"),"0 A5 3.6 v"),("B",J(u8("B",0),d8("B",1),"2 B5 1.9 v"),"0 F#5 3.6 v"),("D",J(t9(0,"A5 D5 F#5",3),u8("D",1),d8("D",2),"3 A5 .9 v"),"0 D6 3.6 v"),("G#",J(u8("G#",0),d8("G#",1),u8("G#",2),"3 G#5 .9 v"),"0 D#6 3.6 v")]
NC=["0k.12@0*1.4 .5k.1@1*1.1 1.5k.3@0*1.4 2.5k.1@1*1.1 3.25k.1@1*1.1 3.5k.12@0*1.3",".25k.1@1*1.1 .75k.12@0*1.3 1.75k.1@1*1.1 2.25k.3@0*1.4 3.75k.1@1*1.1"]
B_+=[(n,4,BZ,1,NC[i%2],p4,p,g) for i,(n,g,p) in enumerate(SQ)]
B_+=[("C#m",8,Si,-60,"0n.2@2*.01/0n.2@2*.01","0,0,x 4,0,x","1 G#5 1|2 F#5 .5|2.5 E5 .5|3 C#5 2 v","5.5 E5 .5|6 C#5 1.9 v"),
 ("C#m",8,DM,3,nb(0),pas,c1,cal_(4,c1)),("A",8,DM,3,nb(2),pas,c2,"4 E5 1|5 F#5 .5|5.5 E5 .5|6 C#6 1.9 v"),("D",8,DM,3,nb(1),pas5,"0 F#5 1|1 A5 1|2 D6 5.5 v","0 D5 1|1 F#5 1|2 A5 5.5 v"),("C#m",8,"metalFin",3,"0r7*1.2/0n.2@2*.01",lo,"4 G#5 1|5 F#5 .5|5.5 E5 .5|6 C#6 1.9 v","0 G#5 1|1 F#5 .5|1.5 E5 .5|2 C#5 1.9 v")]
if __name__=='__main__':
    s=lire(sys.argv[1]); pa,ca,ta=ecrire4(A_,VA,gA); pb,cb,tb=ecrire4(B_,VB,gB); print('A',ta,round(ta*60/172),'s ; B',tb,round(tb*60/66),'s')
    oa='voix:"guitar", guitare:"electric", nappe:"cordesE", phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%tuple(sys.argv[3].split(','))
    ob='voix:"nylon", nappe:"cordesE", phraseSon:"shakuhachi", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-12, soloDb:%s, phraseDb:%s, nappeDb:%s'%tuple(sys.argv[4].split(','))
    G=tete("maq-a","A",172,"blast","D:5","D",oa,pa,ca)+',\n'+tete("maq-b","B",66,"metalDemi","C#:5","C#",ob,pb,cb)
    i=s.index('{id:"metal-heavy-phrygien"'); s=s[:i]+G+',\n'+s[i:]
    s=rep(s,'\nmetalGalop:{label:','''
metalBlastLeger:{label:"Blast, la grosse caisse seule", hidden:true, kit:"metal", drum:{kick:[[0,.9],[1,.7],[2,.9],[3,.7]],snare:[],hihat:[[.5,.35],[1.5,.35],[2.5,.35],[3.5,.35]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalBlizzard:{label:"Blizzard", hidden:true, kit:"metal", drum:{kick:[[0,1],[.25,.6],[.5,.8],[.75,.6],[1,.9],[1.25,.6],[1.5,.8],[1.75,.6],[2,1],[2.25,.6],[2.5,.8],[2.75,.6],[3,.9],[3.25,.6],[3.5,.8],[3.75,.6]],snare:[[1,1],[3,1],[3.75,.4]],hihat:[[0,.5],[.5,.4],[1,.5],[1.5,.4],[2,.5],[2.5,.4],[3,.5],[3.5,.4]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalGalop:{label:'''); s=rep(s,'metalSilence metalDemi ','metalSilence metalBlastLeger metalBlizzard metalDemi ')
    if 'if(typ==="k"){' not in s: raise SystemExit('moteur k absent')
    open(sys.argv[2],'w',encoding='utf-8').write(s)
