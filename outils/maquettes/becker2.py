# python3 outils/maquettes/becker2.py <base> <sortie> <optsA> <optsB> — deux maquettes « Becker — le Si qui reste » (01/01). Mélodies à nous, pas de citation.
# Le geste : le Si, corde de Sol case 4, ne bouge JAMAIS, sous onze accords ; il change de nom (quinte de Mi, fondamentale de Si, 7e de Do# m, 9e de La…). Au milieu, les accords de Mi mineur : le même Si, la lumière s'éteint puis revient.
# A (♩ 112) : en pleine lumière — synthé lead et guitare, des sweeps qui tombent tous sur un Si. B (♩ 63, en triolets) : l'hymne — violon et guitare ; à la fin le violon tient le Si pendant que la guitare chante.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from becker import *
VSI={"E":"x-7-6-4-5-x","B/D#":"x-6-4-4-4-x","C#m7":"x-4-6-4-5-x","Aadd9":"x-0-2-4-2-0","Aadd9^":"5-0-7-6-0-0","E/G#":"4-x-6-4-5-x","B":"7-x-4-4-4-x","Cmaj7":"x-3-5-4-5-x","G":"3-x-5-4-3-x","Am(add9)":"5-3-x-4-5-x"}
gSI=lambda n:{"Cmaj7":"E:5","G":"E:5","Am(add9)":"E:5"}.get(n,"E:0")
RS={"E":28,"B/D#":39,"C#m7":37,"Aadd9":33,"E/G#":32,"B":35,"Aadd9^":33,"Cmaj7":36,"G":31,"Am(add9)":33}
V8=["E","B/D#","C#m7","Aadd9","E/G#","Aadd9^","B","E"]; W8=["Cmaj7","G","Am(add9)","B"]*2
O2=[[0,2,3,2,1,2,3,2],[0,2,1,2,3,2,1,2],[0,1,2,3,2,1,2,3],[0,2,3,2,1,2,0,2]]   # le Si (rang 2) revient toutes les deux notes
LS={("Aadd9","E"):(37,35),("E","E"):(35,32),("E","B/D#"):(35,40),("B/D#","C#m7"):(35,39),("C#m7","Aadd9"):(40,35),("Aadd9","E/G#"):(37,33),("E/G#","Aadd9"):(40,35),("Aadd9","B"):(37,33),("B","E"):(39,30),("E","Cmaj7"):(40,35),("Cmaj7","G"):(40,35),("G","Am(add9)"):(38,31),("Am(add9)","B"):(40,33),("B","Cmaj7"):(39,35),("E","Aadd9"):(35,32),("B","Aadd9"):(39,35),("B","B"):(39,35)}
RG={'Aadd9':[0,1,2,3],'Aadd9^':[0,2,3,4]}   # 5-0-7-6-0-0 : La La La Si Do# Mi
def ra(n,r): return re.sub(r'@(\d)',lambda z:'@%d'%RG.get(n,[0,1,2,3])[int(z[1])],r)
def ls(n,m): a,b=LS[n.rstrip("^"),m.rstrip("^")]; return a-RS[n],b-RS[n]
def sp(n,m): return "0,0,2.9 3,%d,.9"%ls(n,m)[1]
def sm(n,m,k=0): a,b=ls(n,m); return ("0,0,1.4 1.5,0,.4 2,%d,.9 3,%d,.9"%(a,b),"0,0,.9 1,0,.4 1.5,0,.4 2,%d,.9 3,%d,.9"%(a,b))[k%2]
def sc(n,m,k=0): a,b=ls(n,m); return ' '.join('%g,%d,.42'%(i*.5,x) for i,x in enumerate(((0,0,0,0,a,a,b,b),(0,0,a,0,a,a,b,b))[k%2]))
# --- A
T1=["0 G#5 1.4 v|1.5 F#5 .4|2 B4 1.8 v","0 F#5 1.4 v|1.5 E5 .4|2 B4 1.8 v","0 E5 .9|1 G#5 .9|2 B5 1.8 v","0 A5 1.4 v|1.5 G#5 .4|2 E5 1.8 v","0 G#5 1.4 v|1.5 F#5 .4|2 B4 1.8 v","0 C#5 .9|1 E5 .9|2 B5 1.8 v","0 B5 .9|1 A5 .9|2 F#5 1.8 v","0 G#5 .9|1 F#5 .9|2 E5 1.8 v"]
R1=[("",J(x6(0,"B3 E4 G#4 B4 E5 G#5"),"1 B5 2.8 v")),("0 D#5 .9|1 F#5 .9|2 B5 1.8 v",""),("",J("0 C#6 .9",x6(1,"G#5 E5 C#5 B4 C#5 E5"),"2 B4 1.9 v")),("","0 A5 1.4 v|1.5 C#6 .4|2 B5 1.8 v"),("0 B5 1.4 v|1.5 G#5 .4|2 E5 1.8 v",""),("",J(x6(0,"E5 A5 C#6 E6 C#6 A5"),"1 B5 2.8 v")),("",J("0 F#5 .9",x6(1,"D#6 B5 F#5 D#5 F#5 B5"),"2 D#6 1.9 v")),("",J(x6(0,"E6 C#6 B5 G#5 F#5 E5"),"1 B4 2.8 v"))]
M1=[("0 E5 1.4 v|1.5 D5 .4|2 B4 1.8 v",""),("","0 D5 1.4 v|1.5 C5 .4|2 B4 1.8 v"),("0 C5 .9|1 E5 .9|2 B5 1.8 v",""),("","0 A5 .9|1 G5 .45|1.5 F#5 .45|2 D#5 1.8 v"),("",J(x6(0,"C5 E5 G5 B5 G5 E5"),"1 B5 2.8 v")),("0 D6 1.4 v|1.5 C6 .4|2 B5 1.8 v",""),("",J(x6(0,"A4 C5 E5 A5 C6 E6"),"1 B5 2.8 v")),("0 F#5 .9|1 A5 .9|2 D#6 1.8 v","")]
H1=[("0 G#5 3.7 v","0 B5 1.4 v|1.5 G#5 .4|2 E6 1.8 v"),("0 F#5 3.7 v","0 D#6 1.4 v|1.5 C#6 .4|2 B5 1.8 v"),("0 E5 3.7 v","0 C#6 .9|1 E6 .9|2 B5 1.8 v"),("0 C#5 3.7 v","0 E6 1.4 v|1.5 C#6 .4|2 A5 1.8 v"),("0 B4 3.7 v","0 G#5 .9|1 B5 .9|2 E6 1.8 v"),("0 E5 3.7 v",J("0 C#6 .9",x6(1,"A4 C#5 E5 A5 C#6 E6"),"2 C#6 1.9 v")),("0 D#5 3.7 v","0 D#6 .9|1 F#6 .9|2 B5 1.8 v"),("0 B4 3.7 v","0 G#5 .9|1 F#5 .9|2 E5 1.8 v")]
K1=[(J(x6(0,"A4 C#5 E5 A5 C#6 E6"),"1 B5 .85 v"),J(x6(2,"E6 C#6 A5 E5 C#5 A4"),"3 B4 .9 v")),(J(x6(2,"D#6 B5 F#5 D#5 B4 D#5"),"3 B5 .9 v"),J(x6(0,"B4 D#5 F#5 B5 D#6 F#6"),"1 B5 .85 v")),(J(x6(0,"E5 C#5 A4 C#5 E5 A5"),"1 B5 2.8 v"),J(x6(0,"C#5 E5 A5 C#6 E6 C#6"),"1 B4 2.8 v")),("","0 D#5 .9|1 F#5 .9|2 A5 1.8 v")]
S1=[]
def aj(L,n,gr,nap,r,b,x): L.append((n,4,gr,nap,ra(n,r),b,x[0],x[1]))
for i,n in enumerate(V8[:4]): aj(S1,n,S_,-60 if i<2 else -6,ff(O2[i],4,.9),"0,0,x" if i<2 else "0,0,3.6",("",""))
for i,n in enumerate(V8): aj(S1,n,TI,-3,ff(O2[i%4],4),sp(n,V8[(i+1)%8]) if i<7 else sp("E","B/D#"),(T1[i],""))
for i,n in enumerate(V8): aj(S1,n,PA3 if i<4 else DE2,0,ff(O2[(i+1)%4],4),sm(n,V8[i+1] if i<7 else "Cmaj7",i),R1[i])
for i,n in enumerate(W8): aj(S1,n,DE2,2,ff(O2[(i+2)%4],4),sm(n,W8[i+1] if i<7 else "E",i+1),M1[i])
for i,n in enumerate(V8): aj(S1,n,MB,3,ff(O2[i%4],4),sc(n,V8[i+1] if i<7 else "Aadd9^",i),H1[i])
for i,n in enumerate(["Aadd9^","B"]*2): aj(S1,n,MB,3,ff(O2[(i+1)%4],4),sc(n,"B" if i%2==0 else "Aadd9^" if i==1 else "E",i),K1[i])
S1.append(("E",8,FN,3,roule([0,1,2,3]),"0,0,3.8 4,0,3",J(x6(0,"E4 G#4 B4 E5 G#5 B5"),"1 G#5 5.5 v"),J(x6(0,"B4 E5 G#5 B5 E6 G#5"),"1 B5 5.5 v")))
# --- B : triolets
def f3(o,f=1): return ' '.join('%gf%g@%d*%g'%(round(i/3,3),min(1.6,3.98-i/3),x,round(f*(1.15 if i%3==0 else .82),2)) for i,x in enumerate(o))
O3=[[0,2,3,1,2,3,0,2,3,1,2,3],[0,2,1,3,2,1,0,2,1,3,2,1],[0,1,2,3,2,1,0,2,3,2,3,2],[0,2,3,2,1,2,0,2,3,2,1,2]]
T_=["0 G#5 1.6 v|1.667 F#5 .3|2 B4 1.9 v","0 F#5 1.6 v|1.667 E5 .3|2 D#5 .9|3 B4 .9","0 E5 1.6 v|1.667 D#5 .3|2 C#5 .9|3 B4 .9","0 C#5 1.6 v|1.667 E5 .3|2 A5 1.9 v","0 G#5 .9|1 B5 1.9 v|3 G#5 .9","0 A5 1.6 v|1.667 G#5 .3|2 E5 1.9 v","0 F#5 .9|1 A5 .9|2 B5 1.9 v","0 G#5 1.6 v|1.667 F#5 .3|2 E5 1.9 v"]
M_=[("","0 E5 1.6 v|1.667 D5 .3|2 B4 1.9 v"),("",J("0 D5 .9",x6(1,"D4 G4 B4 D5 G5 B5"),"2 G5 1.9 v")),("","0 C5 .9|1 E5 .9|2 B5 1.9 v"),("",J(x6(0,"B4 D#5 F#5 B5 F#5 D#5"),"1 A5 .9|2 F#5 1.9 v")),("0 G5 1.6 v|1.667 F#5 .3|2 E5 1.9 v",""),("0 D5 .9|1 G5 .9|2 B5 1.9 v",""),("",J(x6(0,"E6 C6 A5 E5 C5 A4"),x6(1,"C5 E5 A5 C6 E6 C6"),"2 B5 1.9 v")),("","0 A5 .9|1 B5 .9|2 D#6 1.9 v")]
H_=["0 B5 1.6 v|1.667 C#6 .3|2 E6 1.9 v",J("0 D#6 1.9 v",x6(2,"D#6 B5 F#5 D#5 F#5 B5"),"3 F#5 .9 v"),"0 E6 1.6 v|1.667 D#6 .3|2 B5 1.9 v",J(x6(0,"A4 C#5 E5 A5 C#6 E6"),"1 C#6 1.9 v|3 A5 .9 v"),"0 B5 .9|1 E6 1.9 v|3 B5 .9",J("0 C#6 1.9 v",x6(2,"E6 C#6 A5 E5 A5 C#6"),"3 A5 .9 v"),J("0 B5 .9",x6(1,"B4 D#5 F#5 B5 D#6 F#6"),"2 D#6 1.9 v"),"0 E6 3.7 v"]
S2=[]
for i,n in enumerate(V8[:4]): aj(S2,n,S_,-60 if i<1 else -6,f3(O3[i],.9),"0,0,x" if i<2 else "0,0,3.6",("",""))
for i,n in enumerate(V8): aj(S2,n,S_ if i<4 else "metalCoeur3",-2,f3(O3[i%4]),sp(n,V8[i+1] if i<7 else "Cmaj7"),(T_[i],""))
for i,n in enumerate(W8): aj(S2,n,"metalCoeur3",1,f3(O3[(i+1)%4]),"0,0,1.9 2,%d,.9 3,%d,.9"%ls(n,W8[i+1] if i<7 else "E"),M_[i])
for i,n in enumerate(V8): aj(S2,n,"metalCoeur3",3,f3(O3[(i+2)%4]),"0,0,1.6 1.667,0,.3 2,%d,.9 3,%d,.9"%ls(n,V8[i+1] if i<7 else "B/D#"),("0 B4 3.9 v",H_[i]))
S2.append(("E",8,FN,3,roule([0,1,2,3]),"0,0,3.8 4,0,3","0 B4 7 v","0 G#5 1.6 v|1.667 F#5 .3|2 E5 5 v"))
G3='\nmetalCoeur3:{label:"🤘 Hymne (triolets)", hidden:true, kit:"metal", drum:{kick:[[0,1],[1.667,.6],[2,.9]],snare:[[1,.9],[3,1]],hihat:[[0,.45],[.667,.3],[1,.45],[1.667,.3],[2,.45],[2.667,.3],[3,.45],[3.667,.3]]}, guitar:{mode:"strum",hits:[[0,.9]]}},'
def hymne(s): s=rep(s,'\nmetalGalop:{label:',G3+'\nmetalGalop:{label:'); s=rep(s,'metalSilence metalBaroque ','metalSilence metalCoeur3 metalBaroque '); return rep(s,'metalBoite:"guitar", ','metalBoite:"guitar", metalCoeur3:"guitar", ')
if __name__=='__main__':
    from controle import controle
    s=hymne(lire(sys.argv[1])); i=s.index('{id:"metal-heavy-phrygien"'); T=''
    for ID,L,bpm,son,a in (("maq-a",S1,112,"rudess",sys.argv[3]),("maq-b",S2,63,"violon",sys.argv[4])):
        p_,c_,t_=ecrire4(L,VSI,gSI); print(ID,t_,'temps',round(t_*60/bpm,1),'s')
        controle([(n,d,g,z,[r]*3,[b]*3,((p,q),)*3) for n,d,g,z,r,b,p,q in L],VSI,P,RB=RS)
        o='voix:"guitar", nappe:"cordesE", phraseSon:"%s", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%((son,)+tuple(a.split(',')))
        T+=tete(ID,ID[-1].upper(),bpm,DE2 if ID[-1]=='a' else "metalCoeur3","E:0","E",o,p_,c_)+',\n'
    open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+T+s[i:])
