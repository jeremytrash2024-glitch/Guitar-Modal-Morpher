# python3 outils/maquettes/becker.py <base> <sortie> <optsA> <optsB> — deux maquettes « Becker — le sweep qui garde la main » (01/01). Mélodies à nous, pas de citation.
# A (♩ 80) : le souffle et le feu — le shakuhachi chante, la guitare répond par un balayage qui monte se poser sur une note tenue ; un milieu en majeur.
# B (♩ 96) : le canon — la guitare 1 dit une phrase, la guitare 2 la reprend pendant que la 1re continue. Trois phrases faites pour se superposer : longues, en croches, en balayages.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from baroque import *
VBK={"Am":"5-7-7-5-x-x","Dm7":"x-5-7-5-6-x","G#dim7":"4-x-3-4-3-x","E":"0-2-2-1-x-x","G":"3-5-5-4-x-x","F":"x-8-7-5-6-x","C":"x-3-5-5-5-x","Am^":"5-x-7-5-5-x"}
gBK=lambda n:{"G#dim7":"E:harmonicMinor:4","E":"E:harmonicMinor:4","Am":"A:harmonicMinor:0"}.get(n,"A:5")
RB={"Am":33,"Am^":33,"Dm7":38,"G#dim7":32,"E":28,"G":31,"F":29,"C":36}
x8=lambda t,a: serie(t,a,8)
def ff(o,d,f=1): return '/'.join(' '.join('%gf%g@%d*%g'%(i*.5,min(1.9,3.98-i*.5),x,round(f*(1.15 if i%4==0 else .88),2)) for i,x in enumerate(o)) for m in range(d//4))
OB=[[0,1,2,3,2,1,2,3],[0,2,1,3,2,3,1,2],[0,1,3,2,3,1,2,1],[0,2,3,1,3,2,1,2]]
# La basse, écrite à la main en vraies notes (MIDI) : fondamentale, note du milieu, note qui mène à l'accord suivant — toutes dans l'accord.
# 01/01, Jérémy : « la basse est fausse » — l'ancienne jouait la quinte juste sous Sol# dim7 (Ré# contre Ré) et des approches chromatiques (Do# sous La m, Fa# sous Ré m7).
LI={("Am","Dm7"):(36,40),("Dm7","G#dim7"):(36,33),("G#dim7","E"):(35,29),("E","Am"):(35,32),("Am","G"):(36,33),("G","F"):(35,31),("F","E"):(33,29),("F","G"):(36,33),("G","C"):(38,35),("C","Am^"):(31,36),("Am^","Dm7"):(36,40),("Dm7","F"):(36,33),("F","G#dim7"):(36,33),("E","F"):(35,32),("E","Am^"):(35,32)}
def li(n,m): a,b=LI[n,m]; return a-RB[n],b-RB[n]
def b_pose(n,m): return "0,0,2.9 3,%d,.9"%li(n,m)[1]
def b_marche(n,m,k=0): a,b=li(n,m); return ("0,0,1.4 1.5,0,.4 2,%d,.9 3,%d,.9"%(a,b),"0,0,1.9 2,%d,.9 3,%d,.9"%(a,b))[k%2]
def b_cont(n,m,k=0): a,b=li(n,m); return ' '.join('%g,%d,.42'%(i*.5,x) for i,x in enumerate(((0,0,0,0,a,a,b,b),(0,0,a,0,a,a,b,b))[k%2]))
T8=["Am","Dm7","G#dim7","E","Am","G","F","E"]; suiv=lambda L,i:L[(i+1)%len(L)]
# --- A
TH=["0 E5 1.9 v|2 C5 .9|3 A4 .8","0 D5 2.4 v|2.5 E5 .4|3 F5 .9","0 D5 1.4|1.5 B4 .4|2 G#4 1.8 v","0 B4 1.4|1.5 G#4 .4|2 E4 1.8 v","0 A4 .9|1 C5 .9|2 E5 1.8 v","0 D5 1.9 v|2 B4 1.8 v","0 C5 1.4|1.5 A4 .4|2 F4 1.8 v","0 G#4 .9|1 B4 .9|2 G#4 1.8 v"]
GA=[J(x6(0,"A3 C4 E4 A4 C5 E5"),"1 E5 2.8 v"),
    J("0 D5 1.9 v",x6(2,"C5 A4 F4 D4 F4 A4"),"3 C5 .9 v"),
    J(x6(0,"B4 G#4 F4 D4 F4 G#4"),"1 B4 1.4 v|2.5 D5 .45|3 F5 .9 v"),
    J("0 E5 1.4 v|1.5 D5 .4",x6(2,"B3 E4 G#4 B4 G#4 B4"),"3 E5 .9 v"),
    "",J("0 D5 .9",x6(1,"D4 G4 B4 D5 G5 B5"),"2 G5 1.9 v"),"",
    J(x8(0,"E3 B3 E4 G#4 B4 E5 G#5 B5"),"1 B5 1.9 v|3 G#5 .9 v")]
SA=["","","","",TH[4],"",TH[6],""]
MI=["F","G","C","Am^","Dm7","F","G#dim7","E"]
SM=["0 A5 2.4 v|2.5 G5 .4|3 F5 .9","0 G5 1.9 v|2 D5 1.8 v","","0 E5 1.4|1.5 D5 .4|2 C5 1.8 v","0 D5 .9|1 F5 .9|2 A5 1.8 v","","0 B5 1.9 v|2 G#5 1.8 v",""]
GM=["","",J(x6(0,"E4 G4 C5 E5 G5 C6"),"1 G5 1.9 v|3 E5 .9 v"),"","",J("0 C6 1.9 v",x8(2,"C6 A5 F5 C5 F5 A5 C6 D6"),"3 C6 .9 v"),"",J("0 G#5 .9",x6(1,"E4 G#4 B4 E5 G#5 B5"),"2 E6 1.9 v")]
GF=["0 E6 1.9 v|2 C6 .9|3 A5 .8",J("0 D6 1.9 v",x6(2,"D6 A5 F5 D5 F5 A5"),"3 F6 .9 v"),J("0 D6 1.4 v|1.5 B5 .4",x6(2,"G#5 F5 D5 B4 D5 F5"),"3 G#5 .9 v"),"0 B5 1.4|1.5 G#5 .4|2 E5 1.8 v",
    J(x8(0,"A3 C4 E4 A4 C5 E5 A5 C6"),"1 E6 2.8 v"),J("0 D6 1.9 v",x8(2,"D6 C6 B5 A5 G5 F5 E5 D5"),"3 B5 .9 v"),J("0 C6 1.4|1.5 A5 .4",x6(2,"F4 A4 C5 F5 A5 C6"),"3 A5 .9 v"),J(x6(0,"E6 B5 G#5 E5 G#5 B5"),"1 E6 1.9 v|3 G#5 .9 v")]
SF=["","","","","0 C5 3.7 v","0 B4 3.7 v","0 A4 3.7 v","0 B4 3.7 v"]
LA=[]
for i,n in enumerate(T8[:4]): LA.append((n,4,S_,-60 if i<2 else -6,ff(OB[i],4,.9),"0,0,x" if i<2 else "0,0,3.6","",""))
for i,n in enumerate(T8): LA.append((n,4,S_ if i<4 else TI,-3,ff(OB[i%4],4),b_pose(n,suiv(T8,i)),TH[i],""))
for i,n in enumerate(T8): LA.append((n,4,PA3,0,ff(OB[(i+1)%4],4),b_marche(n,suiv(T8,i),i),SA[i],GA[i]))
for i,n in enumerate(MI): LA.append((n,4,DE2,3,ff(OB[(i+2)%4],4),b_marche(n,suiv(MI,i) if i<7 else "Am",i),SM[i],GM[i]))
for i,n in enumerate(T8): LA.append((n,4,DE2,2,ff(OB[i%4],4),b_marche(n,suiv(T8,i),i+1),SF[i],GF[i]))
roule=lambda o,f=1.2:' '.join('%gf7@%d*%g'%(i*.12,x,f) for i,x in enumerate(o))+'/0n.1@0*.01'
LA.append(("Am^",8,FN,2,roule([0,1,2,3]),"0,0,3.8 4,0,3","4 E5 3 v","0 A5 3.7 v"))
# --- B
P1=["0 E5 2.9 v|3 C5 .9","0 D5 2.9 v|3 F5 .9","0 F5 1.9 v|2 D5 1.8 v","0 E5 3.7 v","0 A5 2.9 v|3 E5 .9","0 D5 2.9 v|3 G5 .9","0 F5 1.9 v|2 C5 1.8 v","0 B4 3.7 v"]
P2=["1 A4 .45|1.5 B4 .45|2 C5 .9|3 E5 .9","1 F4 .9|2 G4 .45|2.5 A4 .45|3 D5 .9","1 B4 .45|1.5 A4 .45|2 G#4 .9|3 B4 .9","1 B4 1.4 v|2.5 A4 .45|3 G#4 .9","1 C5 .45|1.5 D5 .45|2 E5 .9|3 C5 .9","1 D5 .9|2 B4 .45|2.5 A4 .45|3 B4 .9","1 A4 .45|1.5 G4 .45|2 F4 .9|3 A4 .9","1 E4 .45|1.5 F4 .45|2 G#4 1.9 v"]
P3=[J(x6(0,"A4 C5 E5 A5 C6 E6"),"1 C6 2.8 v"),J(x6(0,"D6 A5 F5 D5 F5 A5"),"1 D6 2.8 v"),J(x6(0,"B4 D5 F5 G#5 B5 D6"),"1 B5 2.8 v"),J(x6(0,"B5 G#5 E5 B4 E5 G#5"),"1 B5 1.9 v|3 G#5 .9 v"),J(x6(0,"E5 A5 C6 E6 C6 A5"),"1 E6 2.8 v"),J(x6(0,"G4 B4 D5 G5 B5 D6"),"1 D6 2.8 v"),J(x6(0,"C6 A5 F5 C5 F5 A5"),"1 C6 1.9 v|3 A5 .9 v"),J(x6(0,"E6 B5 G#5 E5 B4 E5"),"1 G#5 2.8 v")]
P4=["0 E6 2.9 v|3 C6 .9","0 D6 2.9 v|3 F6 .9","0 F6 1.9 v|2 D6 1.8 v","0 E6 3.7 v","0 C6 2.9 v|3 E6 .9","0 D6 2.9 v|3 B5 .9","0 C6 1.9 v|2 A5 1.8 v","0 G#5 3.7 v"]
bas=lambda x:re.sub(r'([A-G]#?)(\d)',lambda z:z[1]+str(int(z[2])-1),x)
LB=[]
for i,n in enumerate(T8[:4]): LB.append((n,4,S_,-60 if i<2 else -4,ff(OB[i],4,.9),"0,0,x" if i<2 else b_pose(n,suiv(T8,i)),"",""))
for k,(g1,g2,gr,nap) in enumerate(((P1,[""]*8,TI,-2),(P2,P1,MB,0),(P3,P2,MB,1),(P4,[bas(x) for x in P3],MB,3))):
    for i,n in enumerate(T8): LB.append((n,4,gr,nap,ff(OB[(i+k)%4],4),b_pose(n,suiv(T8,i)) if k==0 else b_cont(n,suiv(T8,i),i+k),g2[i],g1[i]))
LB.append(("Am^",8,FN,2,roule([0,1,2,3]),"0,0,3.8 4,0,3","0 C5 3.7 v|4 C#5 3 v" if 0 else "0 E5 5 v","0 A5 5 v"))
if __name__=='__main__':
    from controle import controle
    s=lire(sys.argv[1]); i=s.index('{id:"metal-heavy-phrygien"'); T=''
    for ID,L,bpm,son,a in (("maq-a",LA,80,"shakuhachi",sys.argv[3]),("maq-b",LB,96,"guitare",sys.argv[4])):
        p_,c_,t_=ecrire4(L,VBK,gBK); print(ID,t_,'temps',round(t_*60/bpm,1),'s')
        controle([(n,d,g,z,[r]*3,[b]*3,((p,q),)*3) for n,d,g,z,r,b,p,q in L],VBK,P,RB=RB)
        o='voix:"guitar", nappe:"cordesE", phraseSon:"%s", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%((son,)+tuple(a.split(',')))
        T+=tete(ID,ID[-1].upper(),bpm,DE2 if ID[-1]=='a' else MB,"A:harmonicMinor:0","A",o,p_,c_)+',\n'
    open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+T+s[i:])
