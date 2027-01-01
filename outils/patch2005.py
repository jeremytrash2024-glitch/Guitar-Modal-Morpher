# python3 outils/patch2005.py [base v2004] — v2005 : « La locrien #2 — la maison cachée », metal-echmel-locrien-2 réécrite, la dernière de « Refaites » (Jérémy, 01/01, sur la 2e maquette : « Oui »). ♩ 72, 137 s par tour.
# La m7b5 = Do m6 avec La en basse : la grille va se poser en Do mineur, puis la basse retombe sur La. 1er tour = la maquette (refrain à la clarinette) ; 2e : la guitare prend le refrain, les rôles s'échangent ; 3e : en écho, puis ensemble, et la guitare finit seule.
# Moteur : basseNette (par grille) — les harmoniques de la basse à un demi-ton d'une note de l'accord sont creusées (« la basse est fausse »).
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from maison2 import *
from controle import controle
p_=lambda x:(x,""); g_=lambda x:("",x); n0=("","")
T2=[n0]*2+[g_(x) for x in ("0 D#5 1.9 v|2 C5 .9|3 A4 .9","0 B4 .9|1 D5 .9|2 F5 1.9 v","0 D#5 .9|1 F5 .45|1.5 D#5 .45|2 C5 1.9 v","0 B4 .45|.5 D#5 .45|1 G5 2.8 v","0 A5 .9|1 G5 .45|1.5 A5 .45|2 D#5 1.9 v","0 F5 1.9 v|2 D5 .9|3 B4 .9","0 C5 .9|1 D#5 .9|2 A5 1.9 v","0 G5 .9|1 A5 .45|1.5 G5 .45|2 B5 1.9 v")]
T2+=[p_(J("0 G5 1.9 v",x6(2,"C6 A5 G5 D#5 C5 A4"),"3 C5 .9 v")),g_("0 D5 .9|1 F5 .45|1.5 D5 .45|2 B4 1.9 v"),p_(J(x6(0,"A4 C5 D#5 F5 A5 C6"),"1 D#6 2.8 v")),g_("0 B5 .9|1 D#6 .9|2 G5 1.9 v"),p_("0 A5 .9|1 C6 .45|1.5 A5 .45|2 G5 1.9 v"),p_(J("0 F5 .9",x6(1,"D5 F5 G5 B5 D6 B5"),"2 G5 1.9 v")),g_("0 D#6 .9|1 C6 .45|1.5 A5 .45|2 F5 1.9 v"),p_(J(x6(0,"B5 G5 D5 F5 G5 B5"),"1 D6 .9|2 B5 1.9 v"))]
T2+=[p_("0 G5 .9|1 C6 .9|2 B5 1.9 v"),p_("0 C6 .9|1 A5 .9|2 G5 1.9 v"),p_("0 A5 1.4 v|1.5 G5 .4|2 D#5 1.9 v"),p_("0 F5 .9|1 A5 .9|2 B5 1.9 v"),g_("0 G5 1.4 v|1.5 F5 .4|2 D#5 1.9 v"),g_(J("0 A5 .9",x6(1,"F4 A4 C5 D#5 G5 A5"),"2 C6 1.9 v")),p_("0 D5 .9|1 F5 .9|2 A5 1.9 v"),("0 C6 3.7 v","0 G5 3.7 v")]
T2+=[(J(x6(0,"D#6 C6 A5 G5 D#5 C5"),"1 F5 .85 v"),"2 C6 .45|2.5 A5 .45|3 D#6 .9 v"),(J(x6(0,"D6 B5 A5 F5 D5 B4"),"1 G5 .85 v"),"2 D6 .45|2.5 B5 .45|3 F6 .9 v"),p_(J(x6(0,"A4 D#5 C5 G5 D#5 A5"),x6(1,"F5 C6 A5 D#6 C6 F6"),"2 D#6 1.9 v")),("0 B4 .9|1 D5 .9|2 G5 1.9 v",J("0 D6 .9",x6(1,"B5 F5 A5 D5 F5 B4"),"2 B5 1.9 v"))]
T2+=[(b,a) for a,b in RF]; T2[35]=("0 B5 1.9 v|2 G5 .9|3 D6 .9",J("0 D5 1.9 v",x6(2,"G4 B4 D5 F5 G5 B5"),"3 B5 .9 v"))
T2+=[("0 D#5 3.7 v","0 C5 3.7 v"),("0 D#5 .9|1 C5 .9|2 B4 5 v","2 G5 5 v")]
T3=[n0]*2+[("0 D#5 .9|1 F5 .45|1.5 D#5 .45","2 D#5 .9|3 C5 .9 v"),("0 B4 1.9 v","2 B4 .9|3 D5 .9 v"),("0 A4 .45|.5 C5 .45|1 D#5 .9 v","2 C5 .45|2.5 D#5 .45|3 A5 .9 v"),("0 D5 .9|1 B4 .9","2 G5 1.9 v"),("2 G5 .9|3 A5 .9 v","0 D#5 .9|1 F5 .45|1.5 D#5 .45"),("2 F5 .9|3 B5 .9 v","0 D5 1.9 v"),("0 C6 .9|1 B5 .45|1.5 A5 .45|2 A5 1.9 v","0 A5 .9|1 G5 .45|1.5 F5 .45|2 D#5 1.9 v"),("0 D5 .9|1 F5 .9|2 B5 1.9 v","0 B4 .9|1 D5 .9|2 G5 1.9 v")]
T3+=[g_(J(x6(0,"A3 C4 D#4 G4 A4 C5"),x6(1,"D#5 C5 D#5 G5 A5 C6"),"2 D#6 1.9 v")),p_("0 D6 .9|1 B5 .9|2 G5 1.9 v"),g_(J("0 A5 .9",x6(1,"C6 A5 F5 A5 F5 D#5"),"2 C5 1.9 v")),p_(J(x6(0,"G5 B5 D#6 B5 G5 D#5"),"1 B5 2.8 v")),("2 D#5 .45|2.5 G5 .45|3 C6 .9 v","0 C6 1.9 v"),(J(x6(2,"B4 D5 G5 B5 D6 B5"),"3 G5 .9 v"),J(x6(0,"F5 D5 B4 G4 B4 D5"),"1 F5 .85 v")),(J(x6(2,"A5 F5 C5 D#5 F5 A5"),"3 C6 .9 v"),J(x6(0,"D#5 A5 F5 C6 A5 D#6"),"1 C6 .85 v")),("0 G5 .9|1 B5 .9|2 D6 1.9 v","0 B5 .9|1 D6 .9|2 F6 1.9 v")]
T3+=[("0 G5 3.7 v","0 D#6 3.7 v"),("0 D#5 3.7 v","0 C6 1.9 v|2 A5 1.9 v"),("0 F5 1.4 v|1.5 D#5 .4|2 A5 1.9 v","0 A5 1.4 v|1.5 G5 .4|2 C6 1.9 v"),p_("0 B5 .9|1 A5 .9|2 F5 1.9 v"),g_("0 G5 .9|1 C6 .9|2 D#6 1.9 v"),p_("0 C6 .9|1 D#6 .9|2 A5 1.9 v"),("0 D5 .9|1 F5 .9|2 B5 1.9 v","0 B5 .9|1 D6 .9|2 F6 1.9 v"),("0 G5 3.7 v","0 D#6 3.7 v")]
T3+=[(J(x6(0,"C6 G5 A5 D#5 G5 C5"),"1 F5 2.8 v"),J(x6(0,"F4 C5 A4 D#5 C5 G5"),"1 A5 2.8 v")),(J(x6(0,"G5 B5 D6 F6 D6 B5"),"1 G5 2.8 v"),J(x6(0,"A5 F5 D5 B4 D5 F5"),"1 B5 2.8 v")),("0 A5 1.9 v|2 C6 1.9 v",J(x6(0,"D#5 F5 G5 A5 C6 D#6"),x6(1,"F6 D#6 C6 A5 C6 D#6"),"2 F6 1.9 v")),("0 D5 3.7 v","0 B5 3.7 v")]
T3+=[("0 C6 .9|1 D6 .45|1.5 C6 .45|2 A5 .9|3 G5 .9",RF[0][1]),("0 B5 2.8 v|3 D6 .9","0 D6 2.8 v|3 F6 .9"),("0 A5 .45|.5 C6 .45|1 A5 2.8 v","0 C6 .45|.5 D#6 .45|1 F6 2.8 v"),("0 B5 .9|1 G5 .9|2 D#5 1.9 v","0 D#6 .9|1 B5 .9|2 G5 1.9 v"),("0 G5 1.9 v|2 A5 1.9 v",J("0 D#6 1.9 v",x6(2,"D#6 A5 C6 G5 A5 D#5"),"3 C6 .9 v")),("0 G5 .9|1 B5 .45|1.5 G5 .45|2 D5 1.9 v","0 B5 .9|1 D6 .45|1.5 B5 .45|2 F5 1.9 v"),("0 C5 .9|1 A4 .9|2 C5 1.9 v","0 A5 .9|1 F5 .9|2 D#5 1.9 v"),("0 F5 .9|1 D5 .9|2 B4 1.9 v","0 D5 .9|1 B4 .9|2 G4 1.9 v"),("0 D#5 3.7 v","0 C5 3.7 v"),g_("0 D#5 .9|1 F5 .45|1.5 D#5 .45|2 B4 5 v")]
assert len(T2)==len(T3)==len(L3)==40,(len(T2),len(T3),len(L3))
FIXE={1:["0,12,2.9 3,12,.9"]*2,9:["0,12,1.4 1.5,12,.4 2,12,.9 3,7,.9","0,12,.9 1,12,.42 1.5,12,.42 2,12,.9 3,7,.9"],25:["0,0,1.4 1.5,0,.4 2,3,.9 3,0,.9","0,0,1.9 2,3,1.9"],38:["0,12,1.4 1.5,12,.4 2,12,1.9","0,12,3.8"]}
LV=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(L3):
    if i==39: LV.append((n,d,gr,nap,[g]*3,[b,"0,12,1.9 2,12,1.8 4,12,3",b],((p,so),T2[i],T3[i]))); continue
    m=L3[i+1][0]; r=(i*3)%4; G=[g]+[ff(OB[(OB.index(next(o for o in OB if ff(o,4,.9 if i<2 else 1)==g))+t)%4],4,.9 if i<2 else 1) for t in (1,2)]
    if i in FIXE: B_=[b]+FIXE[i]
    elif i==0: B_=[b,"0,12,2.9 3,10,.9","0,12,1.9 2,12,.9 3,10,.9"]
    else: B_=[b]+([b2(n,m),b2(n,m).replace("0,%d,1.4 1.5"%l3(n,m)[0],"0,%d,.9 1,%d,.42 1.5"%((l3(n,m)[0],)*2))] if i<10 else [b3(n,m),b2(n,m).replace("0,%d,1.4 1.5"%l3(n,m)[0],"0,%d,.9 1,%d,.42 1.5"%((l3(n,m)[0],)*2))] if i<18 else [b1(n,m),b3(n,m)] if i<26 else [b2(n,m),b3(n,m)] if i<30 else [b3(n,m),b2(n,m)])
    LV.append((n,d,gr,nap,G,B_,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-echmel-locrien-2"; ph,ch,t0=ecrire5(LV,VM3,gM3); assert t0==164,t0; controle(LV,VM3,P,RB=RM3)
    OG=texte(ID,"A","A:melodicMinor:5","{melodique:3, modal:2, voicings:1}",'voix:"guitar", phraseSon:"clarinette", rythmeDb:20, basseDb:-2, basseNette:true, soloDb:-7, phraseDb:2, nappeDb:2','v2005 : réécrite',"La locrien #2 — la maison cachée",72,DE2,"Le geste : la basse descend d'une marche à chaque accord, La, Sol, Fa, Mib. Au milieu, Do mineur : un doigt descend (Si, puis La), et la même forme glisse. Do m6 a les mêmes notes que La m7b5 : seule la basse décide où est la maison. Pour improviser : une seule gamme, La Si Do Ré Mib Fa Sol. Appuie le Si sur La m7b5, et pose-toi sur Do quand la basse y est.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=basse_nette(s); s=nouveaute(s,ID,"v2005 : La locrien #2, la maison cachée — clarinette et guitare, la basse décide où est la maison (Metal)",2005)
    s=rep(s,'>v2004 · 01/01</div>','>v2005 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
