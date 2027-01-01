# python3 outils/patch1999.py [base v1998] — v1999 : « Kiko au soleil — le Fa# suspendu, en baião » (metal-megadeth-kiko, réécrite ; Jérémy, sur les deux maquettes : « Les deux »).
# ♩ 108, 129 s par tour. Baião 3 + 3 + 2, nylon en coups secs, accordéon et guitare saturée. Quatre accords gardés (Fa# corde de Si case 7) ; au milieu il monte au Sol# (Mi 7, La 7).
# 1er tour = la maquette ; 2e : la guitare prend le thème, l'accordéon répond, autre soleil, autres solos ; 3e : thème partagé deux mesures chacun, soleil à deux voix, solos coupés en deux.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from kiko import *
from controle import controle
s_=lambda x:(x,""); g_=lambda x:("",x); n_=("",""); q4=lambda t,a,f:J(x4(t,a),"%g %s .9 v"%(t+1,f))
T2=[n_]*5+[g_("3 F#5 .9"),g_("0 A5 2.4 v"),g_("0 F#5 2.4 v")]+[g_(x) for x in BT]+[s_(x) for x in BU]
T2+=[g_("0 B5 .45|.5 G#5 .45|1 E5 .9|2 F#5 .45|2.5 G#5 .45|3 B5 .9"),s_("0 D6 1.4|1.5 B5 .45|2 G#5 1.4 v"),g_("0 E5 .45|.5 A5 .45|1 C#6 1.4 v|2.5 A5 .45|3 G5 .9"),s_("0 A5 .9|1.5 C#6 1.9 v"),g_(J(x4(0,"G#5 B5 D6 E6 D6 B5 G#5 B5"),"2 E5 1.9 v")),s_("0 G#5 .45|.5 F#5 .45|1 G#5 .45|1.5 B5 1.9 v"),("0 C#6 1.4 v|1.5 E6 .45|2 C#6 1.9 v","0 A5 1.4 v|1.5 C#6 .45|2 A5 1.9 v"),("0 B5 2.9 v","0 D#6 2.9 v")]
T2+=[s_("0 D6 3.7 v"),s_("0 F#5 1.9 v|2 A5 1.8 v"),("0 E5 3.7 v","0 B5 3.7 v"),("0 F#5 2.9 v","0 D#6 2.9 v")]
T2+=[s_(J(x4(0,"B5 G5 E5 G5 B5 D6"),"1.5 E6 1.9 v")),s_("0 C6 .45|.5 B5 .45|1 G5 .45|1.5 F#5 1.9 v"),g_(J(x4(0,"E5 A5 C6 A5 E6 C6"),"1.5 A5 1.9 v")),g_("0 B5 .45|.5 A5 .45|1 F#5 .45|1.5 D#5 1.9 v"),s_(J(x4(0,"E6 D6 B5 G5 D6 B5 G5 E5 F#5 G5"),"2.5 B5 1.3 v")),g_(J(x6(0,"C5 E5 G5 B5 E6 B5 G5 B5 E6"),"1.5 F#6 1.9 v")),s_(J(x4(0,"A5 C6 A5 G5 A5 F#5 E5 F#5 A5 C6 E6 C6"),"3 A5 .9 v")),(x4(0,"F#5 A5 B5 D#6 C6 B5 A5 F#5 D#5 F#5 A5 B5 C6 D#6"),"0 B5 1.4 v|1.5 D#6 1.9 v")]
U2=[(0,12),(.75,12),(1.5,10),(2,7),(2.5,5),(3,3),(3.5,5)]
ub2=' '.join('%g,%d,%g'%(t,o,.42 if t else .65) for t,o in U2); uk2=' '.join('%gn%g@%d*1.1'%(t,.4 if t else .65,52+o) for t,o in U2); us2=lambda b:'|'.join('%g %s %g'%(t,nm(b+o),.42 if t else .65) for t,o in U2)
T2+=[g_(us2(64)),(us2(64),us2(52)),(us2(64),us2(52)),("0 B5 .4","0 D#6 .4")]+[(BC[i],BT[i]) for i in range(8)]+[("0 D6 1.4|1.5 C6 .45|2 B5 5 v","0 B5 1.4|1.5 A5 .45|2 F#5 5 v")]
T3=[n_,n_,s_("0 A5 1.9 v|2 C6 1.4 v"),s_("0 B5 2.4 v"),n_,g_("0 F#5 2.4 v"),n_,g_("0 B5 .45|.5 A5 .45|1 F#5 1.9 v")]
T3+=[(s_,g_)[i//2%2](BT[i]) for i in range(8)]+[(g_,s_)[i//2%2](BU[i]) for i in range(8)]
T3+=[("0 G#5 1.4 v|1.5 B5 .45|2 G#5 .9|3 F#5 .9","0 B5 1.4 v|1.5 D6 .45|2 B5 .9|3 B5 .9"),n_,("0 A5 1.4 v|1.5 C#6 .45|2 A5 .9|3 G5 .9","0 C#6 1.4 v|1.5 E6 .45|2 C#6 .9|3 E6 .9"),n_,g_(J(x4(0,"B5 D6 B5 G#5 F#5 G#5 B5 D6"),"2 E6 1.9 v")),s_(J(x4(0,"G#5 F#5 E5 F#5 G#5 B5 D6 B5"),"2 G#5 1.9 v")),("0 E6 2.9 v","0 C#6 2.9 v"),("0 D#6 1.9 v|2 F#6 1.4 v","0 B5 1.9 v|2 D#6 1.4 v")]
T3+=[("0 B5 3.7 v","0 D6 3.7 v"),("0 A5 1.9 v|2 F#5 1.8 v","0 F#6 1.9 v|2 D6 1.8 v"),("0 B5 3.7 v","0 E6 3.7 v"),("0 F#5 2.9 v","0 B5 2.9 v")]
T3+=[(q4(2,b,y),q4(0,a,x)) for a,x,b,y in (("E5 G5 B5 D6","B5","B5 D6 E6 D6","B5"),("C6 B5 G5 F#5","G5","E5 G5 B5 C6","B5"),("A5 C6 E6 C6","A5","F#5 A5 C6 E6","C6"),("D#6 B5 A5 F#5","D#5","B4 D#5 F#5 A5","F#5"))]
T3+=[g_(J(x4(0,"G5 B5 E6 B5 F#5 B5 D6 B5 E5 B5 C6 B5"),"3 G5 .9 v")),s_(J(x6(0,"E6 B5 G5 E5 G5 B5"),"1 E6 1.9 v")),(J(x4(0,"A5 B5 C6 B5 A5 G5 F#5 E5"),"2 A5 1.9 v"),J(x4(0,"C6 D6 E6 D6 C6 B5 A5 G5"),"2 C6 1.9 v")),("0 D#6 1.4 v|1.5 B5 1.9 v",x4(0,"D#5 F#5 A5 B5 C6 D#6 F#6 D#6 C6 B5 A5 C6 B5 A5"))]
T3+=[(us(64),us(52))]*3+[("0 F#6 .4","0 B5 .4")]+[(BT[i],BC[i]) if i<4 else (BC[i],BT[i]) for i in range(8)]+[("0 F#5 1.4|1.5 G5 .45|2 B5 5 v","0 D6 1.4|1.5 E6 .45|2 F#6 5 v")]
assert len(T2)==len(T3)==len(MB_)==57,(len(T2),len(T3),len(MB_))
LV=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(MB_):
    if 32<=i<36: G=[g,fk(i+1,1.9),fk(i+2,1.9)]; B_=[b,dou(bb(n,2)),dou(bb(n,1))]
    elif 44<=i<47: G=[g,uk2,g]; B_=[b,ub2,b]
    elif i in(47,56): G=[g]*3; B_=[b]*3
    else: k=NY.index(g); G=[g,NY[(k+1)%4],NY[(k+3)%4]]; B_=[b]*3 if i<4 else [b]+[[x for x in (bb(n,1),bb(n,2),bb(n,0)) if x!=b][t] for t in (0,1)]
    LV.append((n,d,gr,nap,G,B_,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-megadeth-kiko"; ph,ch,t0=ecrire5(LV,VK,gK); assert t0==232,t0
    OG=texte(ID,"E","E:5","{voicings:2, immobile:2, modal:1}",'voix:"nylon", phraseSon:"accordeon", rythmeDb:11, basseDb:-6.5, basseHarmoniques:-8, soloDb:-7.5, phraseDb:7.5, nappeDb:2','v1999 : réécrite',"Kiko au soleil — le Fa# suspendu, en baião",108,BF,"Le geste : le Fa# reste corde de Si, case 7, la main glisse autour. Au milieu, il monte de deux cases sur le Sol# (Mi 7) : le soleil sort. Compte 3 + 3 + 2 croches, coups courts. Pour improviser : Mi mineur (Mi Fa# Sol La Si Do Ré) ; Ré# sur Si 7 ; au soleil, Mi mixolydien (Sol# et Do#). Une petite phrase, un trou, et laisse l'accordéon finir.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=moteur_kiko(s); s=nouveaute(s,ID,"v1999 : Kiko au soleil — un Fa# qui ne bouge pas sur un rythme de baião, accordéon et guitare (Metal)",1999)
    s=rep(s,'>v1998 · 01/01</div>','>v1999 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1])); controle(LV,VK,P)
