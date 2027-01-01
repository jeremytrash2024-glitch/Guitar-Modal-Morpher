# python3 outils/patch2003.py [base v2002] — v2003 et v2004 : les deux maquettes « Le Si qui reste » (Jérémy, 01/01 : « je veux bien les deux », avec ses deux doigtés de La add9 : 5-0-7-6-0-0 et x-0-2-4-2-0 « selon dans quoi c'est placé »).
# v2003 « Becker en pleine lumière » (metal-becker-si-reste, réécrite, ♩ 112, 90 s par tour) ; v2004 « Becker, l'hymne » (metal-becker-hymne, nouvelle, ♩ 63 en triolets, 114 s par tour). 1er tour = la maquette ; 2e : les rôles s'échangent, phrases neuves ; 3e : questions et réponses serrées, puis ensemble.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from becker2 import *
from controle import controle
n0=("","")
p_=lambda x:(x,""); g_=lambda x:("",x)
A2=[n0]*4+[g_(x) for x in ("0 B4 .9|1 E5 .9|2 G#5 1.8 v","0 F#5 1.4 v|1.5 G#5 .4|2 F#5 .9|3 D#5 .9","0 E5 1.9 v|2 B4 1.8 v","0 C#5 .45|.5 E5 .45|1 A5 .9|2 B5 1.8 v","0 G#5 1.9 v|2 E5 .9|3 B4 .9","0 A5 1.4 v|1.5 B5 .4|2 C#6 1.8 v","0 B5 .9|1 F#5 .9|2 D#5 1.8 v","0 E5 .9|1 F#5 .9|2 G#5 1.8 v")]
A2+=[p_(J(x6(0,"G#5 E5 B4 G#4 B4 E5"),"1 B5 2.8 v")),g_("0 F#5 1.4 v|1.5 B5 .4|2 D#6 1.8 v"),p_(J("0 E5 .9",x6(1,"C#5 E5 G#5 C#6 E6 C#6"),"2 B5 1.9 v")),p_("0 C#6 .9|1 B5 .9|2 A5 1.8 v"),g_("0 G#5 .9|1 B5 .9|2 E6 1.8 v"),p_(J(x6(0,"C#6 A5 E5 C#5 E5 A5"),"1 B5 2.8 v")),p_(J("0 D#6 .9",x6(1,"F#5 B5 D#6 F#6 D#6 B5"),"2 F#5 1.9 v")),p_(J(x6(0,"B5 G#5 E5 G#5 B5 E6"),"1 B5 2.8 v"))]
A2+=[g_("0 G5 1.4 v|1.5 F#5 .4|2 E5 1.8 v"),p_("0 D5 .9|1 G5 .9|2 B5 1.8 v"),g_("0 A5 1.4 v|1.5 G5 .4|2 E5 1.8 v"),p_("0 F#5 .9|1 G5 .45|1.5 F#5 .45|2 D#5 1.8 v"),p_(J(x6(0,"B5 G5 E5 C5 E5 G5"),"1 B5 2.8 v")),g_("0 B5 1.4 v|1.5 A5 .4|2 G5 1.8 v"),p_(J(x6(0,"C5 E5 A5 C6 E6 C6"),"1 B5 2.8 v")),g_("0 B5 .9|1 C6 .45|1.5 B5 .45|2 A5 1.8 v")]
A2+=[(b,a) for a,b in H1]
A2+=[(J(x6(2,"A4 E5 C#5 A5 E5 C#6"),"3 B5 .9 v"),J(x6(0,"C#6 A5 E5 A5 C#6 E6"),"1 B5 .85 v")),(J(x6(0,"F#6 D#6 B5 F#5 D#5 B4"),"1 F#5 .85 v"),J(x6(2,"B4 F#5 D#5 B5 F#5 D#6"),"3 B5 .9 v")),(J(x6(0,"E6 C#6 A5 C#6 A5 E5"),"1 B5 2.8 v"),J(x6(0,"E5 A5 C#6 A5 C#6 E6"),"1 B4 2.8 v")),p_("0 D#5 .9|1 F#5 .9|2 A5 1.8 v")]
A2+=[(J(x6(0,"B4 E5 G#5 B5 E6 G#5"),"1 B5 5.5 v"),J(x6(0,"E4 G#4 B4 E5 G#5 B5"),"1 E5 5.5 v"))]
A3=[n0]*4+[("2 B5 .45|2.5 G#5 .45|3 E5 .9 v","0 G#5 .45|.5 F#5 .45|1 B4 .85 v"),("2 B5 .45|2.5 F#5 .45|3 D#5 .9 v","0 F#5 .45|.5 E5 .45|1 B4 .85 v"),("2 C#6 .45|2.5 G#5 .45|3 E5 .9 v","0 E5 .45|.5 G#5 .45|1 B5 .85 v"),("2 C#6 .45|2.5 B5 .45|3 A5 .9 v","0 A5 .45|.5 G#5 .45|1 E5 .85 v"),("0 G#5 .45|.5 F#5 .45|1 B4 .85 v","2 E5 .45|2.5 G#5 .45|3 B5 .9 v"),("0 C#5 .45|.5 E5 .45|1 B5 .85 v","2 A5 .45|2.5 C#6 .45|3 E6 .9 v"),("0 B5 .45|.5 A5 .45|1 F#5 .85 v","2 D#6 .45|2.5 C#6 .45|3 B5 .9 v"),("0 B5 .9|1 A5 .9|2 G#5 1.8 v","0 G#5 .9|1 F#5 .9|2 E5 1.8 v")]
A3+=[(J(x6(2,"B4 G#5 E5 B5 G#5 E6"),"3 B5 .9 v"),J(x6(0,"E5 B5 G#5 E6 B5 G#5"),"1 B5 .85 v")),p_("0 D#6 1.4 v|1.5 C#6 .4|2 B5 1.8 v"),g_(J(x6(0,"C#6 G#5 E5 C#5 B4 G#4"),x6(1,"B4 C#5 E5 G#5 B5 C#6"),"2 B5 1.9 v")),p_(J(x6(0,"A5 E5 C#5 E5 A5 C#6"),"1 B5 2.8 v")),g_("0 B5 .9|1 E6 .9|2 G#5 1.8 v"),(J(x6(2,"A5 C#6 E6 C#6 A5 E5"),"3 C#6 .9 v"),J(x6(0,"C#5 A4 C#5 E5 A5 C#6"),"1 E6 .85 v")),p_(J("0 B5 .9",x6(1,"D#5 F#5 B5 D#6 B5 F#5"),"2 B5 1.9 v")),g_(J(x6(0,"E5 F#5 G#5 B5 C#6 E6"),"1 B5 2.8 v"))]
A3+=[("0 E5 3.7 v","0 G5 3.7 v"),p_("1 D5 .9|2 B4 1.8 v"),("0 E5 3.7 v","0 C6 3.7 v"),g_("1 B5 .9|2 F#5 1.8 v"),(J(x6(0,"G4 C5 E5 G5 B5 C6"),"1 E5 2.8 v"),J(x6(0,"C5 E5 G5 B5 C6 E6"),"1 G5 2.8 v")),("0 B5 1.4 v|1.5 A5 .4|2 G5 1.8 v","0 D6 1.4 v|1.5 C6 .4|2 B5 1.8 v"),("0 A5 .9|1 C6 .9|2 E5 1.8 v","0 C6 .9|1 E6 .9|2 B5 1.8 v"),("0 F#5 .9|1 A5 .9|2 B5 1.8 v","0 D#6 3.7 v")]
A3+=[(v,H1[i][1] if g is None else g) for i,(v,g) in enumerate((("0 G#5 1.4 v|1.5 E5 .4|2 B5 1.8 v",None),("0 B5 1.4 v|1.5 G#5 .4|2 F#5 1.8 v",None),("0 G#5 .9|1 C#6 .9|2 E5 1.8 v",None),("0 C#6 1.4 v|1.5 A5 .4|2 E5 1.8 v",None),("0 E5 .9|1 G#5 .9|2 B5 1.8 v",None),("0 A5 1.9 v|2 E5 1.8 v",J("0 C#6 .9",x6(1,"E5 A5 C#6 E6 C#6 A5"),"2 C#6 1.9 v")),("0 B5 .9|1 D#6 .9|2 F#5 1.8 v",None),("0 E5 .9|1 D#5 .9|2 G#5 1.8 v","0 G#5 .9|1 F#5 .9|2 B5 1.8 v")))]
A3+=[(J(x6(0,"E6 A5 C#6 E5 A5 C#5"),"1 B4 2.8 v"),J(x6(0,"A4 E5 A5 E5 C#6 E6"),"1 B5 2.8 v")),(J(x6(0,"B4 F#5 B5 D#6 B5 F#5"),"1 D#6 2.8 v"),J(x6(0,"D#6 F#5 B5 D#5 F#5 B4"),"1 B5 2.8 v")),("0 A5 .9|1 C#6 .9|2 E5 1.8 v","0 C#6 .9|1 E6 .9|2 B5 1.8 v"),("0 B5 3.7 v","0 D#6 3.7 v")]
A3+=[("0 B4 7 v",J(x6(0,"E5 G#5 B5 E6 B5 G#5"),"1 B5 5.5 v"))]
# ---- l'hymne : (violon, guitare)
B2=[n0]*4+[g_(x) for x in ("0 B4 .6|.667 E5 .3|1 G#5 2.8 v","0 F#5 1.6 v|1.667 G#5 .3|2 F#5 1.9 v","0 G#5 .9|1 E5 .9|2 C#5 1.9 v","0 E5 .6|.667 A5 .3|1 B5 2.8 v","0 B5 1.6 v|1.667 G#5 .3|2 E5 1.9 v","0 C#5 .9|1 E5 .9|2 A5 1.9 v","0 B5 1.6 v|1.667 A5 .3|2 F#5 1.9 v","0 E5 1.6 v|1.667 F#5 .3|2 G#5 1.9 v")]
B2+=[p_("0 B5 1.6 v|1.667 G5 .3|2 E5 1.9 v"),p_(J("0 B5 .9",x6(1,"B5 G5 D5 B4 D5 G5"),"2 D5 1.9 v")),p_("0 E5 .9|1 A5 .9|2 C6 1.9 v"),p_(J(x6(0,"D#6 B5 F#5 D#5 F#5 B5"),"1 F#5 .9|2 B5 1.9 v")),g_("0 E5 1.6 v|1.667 G5 .3|2 B5 1.9 v"),g_("0 D6 .9|1 B5 .9|2 G5 1.9 v"),p_(J(x6(0,"A4 C5 E5 A5 C6 E6"),x6(1,"C6 A5 E5 A5 E5 C5"),"2 B5 1.9 v")),p_("0 B5 .9|1 A5 .9|2 F#5 1.9 v")]
B2+=[(x,"0 B4 3.9 v") for x in (J("0 G#5 1.9 v",x6(2,"G#5 B5 E6 B5 G#5 E5"),"3 B5 .9 v"),"0 D#6 1.6 v|1.667 C#6 .3|2 B5 1.9 v",J(x6(0,"C#5 E5 G#5 C#6 G#5 E5"),"1 E6 2.8 v"),"0 C#6 1.6 v|1.667 E6 .3|2 A5 1.9 v",J("0 E6 1.9 v",x6(2,"E6 B5 G#5 E5 G#5 B5"),"3 G#5 .9 v"),"0 A5 .9|1 C#6 1.9 v|3 E6 .9",J("0 D#6 .9",x6(1,"F#6 D#6 B5 F#5 B5 D#6"),"2 F#6 1.9 v"),"0 E6 3.7 v")]
B2+=[("0 E5 1.6 v|1.667 F#5 .3|2 G#5 5 v","0 B4 7 v")]
mt=lambda t,a,b,c:"%g %s 1.27 v|%g %s .3|%g %s .3"%(t,a,round(t+4/3,3),b,round(t+5/3,3),c)
B3=[n0]*4+[(mt(0,"G#5","F#5","E5"),mt(2,"B5","G#5","F#5")),(mt(0,"F#5","E5","D#5"),mt(2,"B5","F#5","D#5")),(mt(0,"E5","D#5","C#5"),mt(2,"G#5","E5","C#5")),("0 C#5 1.9 v","2 E5 .9|3 A5 .9 v"),(mt(2,"E5","G#5","B5"),mt(0,"B5","A5","G#5")),(mt(2,"E5","A5","C#6"),mt(0,"C#6","B5","A5")),("0 D#6 1.9 v|2 F#5 1.9 v","0 B5 1.9 v|2 D#6 1.9 v"),("0 G#5 1.6 v|1.667 F#5 .3|2 E5 1.9 v","0 B5 1.6 v|1.667 A5 .3|2 G#5 1.9 v")]
B3+=[("0 E5 1.6 v|1.667 D5 .3|2 B4 1.9 v","0 G5 1.6 v|1.667 F#5 .3|2 E5 1.9 v"),("0 G5 1.9 v|2 D5 1.9 v",J("0 B5 .9",x6(1,"G5 B5 D6 B5 G5 D5"),"2 B5 1.9 v")),("0 A5 1.6 v|1.667 G5 .3|2 E5 1.9 v","0 C6 1.6 v|1.667 B5 .3|2 A5 1.9 v"),p_("0 F#5 .9|1 D#5 .9|2 B4 1.9 v"),("0 B4 3.9 v",J(x6(0,"E5 C5 G4 C5 E5 G5"),x6(1,"B5 G5 E5 G5 B5 C6"),"2 E6 1.9 v")),(J("0 D5 .9",x6(1,"G4 B4 D5 G5 D5 B4"),"2 G5 1.9 v"),"0 B5 3.7 v"),("0 A5 1.9 v|2 E5 1.9 v","0 C6 .9|1 E6 .9|2 C6 1.9 v"),("0 B5 1.9 v|2 D#6 1.9 v","0 D#6 1.9 v|2 F#6 1.9 v")]
B3+=list(zip(T_[:6]+["0 F#5 .9|1 A5 .9|2 F#5 1.9 v","0 B4 3.9 v"],["0 B5 1.6 v|1.667 C#6 .3|2 E6 1.9 v",J("0 B5 1.9 v",x6(2,"F#5 B5 D#6 F#6 D#6 B5"),"3 D#6 .9 v"),"0 G#5 1.6 v|1.667 B5 .3|2 E6 1.9 v",J(x6(0,"E6 C#6 A5 C#6 E6 C#6"),"1 A5 1.9 v|3 C#6 .9 v"),"0 E6 3.7 v",J("0 C#6 1.9 v",x6(2,"A4 E5 A5 C#6 E6 C#6"),"3 C#6 .9 v"),J("0 D#6 .9",x6(1,"B5 F#5 D#5 B4 D#5 F#5"),"2 B5 1.9 v"),"0 E6 3.7 v"]))
B3+=[("0 B4 7 v",J(x6(0,"E4 G#4 B4 E5 G#5 B5"),"1 B5 6 v"))]
def tours(L,T2,T3,F,O,mid):
    assert len(L)==len(T2)==len(T3),(len(L),len(T2),len(T3)); R=[]
    for i,(n,d,gr,nap,g,b,p,so) in enumerate(L):
        if d==8: R.append((n,d,gr,nap,[g]*3,[b,"0,0,1.9 2,0,1.8 4,0,3",b],((p,so),T2[i],T3[i]))); continue
        m=L[i+1][0]; G=[g]+[ra(n,F(O[(i+1+2*t+(i//4))%4],.9 if i<4 else 1)) for t in (0,1)]
        R.append((n,d,gr,nap,G,[b]+mid(i,n,m),((p,so),T2[i],T3[i])))
    return R
def midA(i,n,m): return [sp(n,m),sm(n,m,1)] if i<4 else [sm(n,m,i),sc(n,m,i)] if i<12 else [sc(n,m,i),sm(n,m,i+1)] if i<28 else [sm(n,m,i+1),sc(n,m,i+1)]
def midB(i,n,m):
    a,b=ls(n,m); X=["0,0,1.9 2,%d,.9 3,%d,.9"%(a,b),"0,0,1.6 1.667,0,.3 2,%d,.9 3,%d,.9"%(a,b),"0,0,.9 1,0,.6 1.667,0,.3 2,%d,.9 3,%d,.9"%(a,b)]
    return [sp(n,m),X[0]] if i<4 else [X[0],X[1]] if i<12 else [X[1],X[2]] if i<20 else [X[2],X[0]]
LVA=tours(S1,A2,A3,lambda o,f:ff(o,4,f),O2,midA); LVB=tours(S2,B2,B3,f3,O3,midB)
def nomme(ch): return [re.sub(r'name:"([^"^]*)\^"',r'name:"\1"',c) for c in ch]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-becker-si-reste"
    ph,ch,t0=ecrire5(LVA,VSI,gSI); assert t0==168,t0; controle(LVA,VSI,P,RB=RS)
    OG=texte(ID,"E","E:0","{voicings:2, immobile:2}",'voix:"guitar", phraseSon:"rudess", rythmeDb:20, basseDb:-4, basseHarmoniques:-8, soloDb:-6, phraseDb:9.5, nappeDb:2','v2003 : réécrite',"Becker en pleine lumière — le Si qui reste",112,DE2,"Le geste : le même Si sonne dans tous les accords, corde de Sol case 4, ou à vide sur la La add9 en case 5. Lui ne bouge pas, mais il change de nom : quinte de Mi, 7e de Do# m, 9e de La. Au milieu, même Si en mineur. Pour improviser : Mi majeur ; au milieu, Mi mineur, avec Ré# sur Si. Termine tes sweeps sur ce Si et écoute-le changer de couleur.",ph,nomme(ch))
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=nouveaute(s,ID,"v2003 : Becker en pleine lumière — un Si qui ne bouge jamais, synthé lead et guitare (Metal)",2003)
    s=hymne(s); ID="metal-becker-hymne"; ph,ch,t0=ecrire5(LVB,VSI,gSI); assert t0==120,t0; controle(LVB,VSI,P,RB=RS)
    OG=texte(ID,"E","E:0","{voicings:2, immobile:2}",'voix:"guitar", phraseSon:"violon", rythmeDb:20, basseDb:-4, basseHarmoniques:-8, soloDb:-7, phraseDb:7, nappeDb:2','v2004 : nouvelle',"Becker, l'hymne — le violon tient le Si",63,"metalCoeur3","Le geste : les accords de « Becker en pleine lumière », lents, en triolets. Le Si reste, corde de Sol case 4, ou à vide sur la La add9 en case 5 ; à la fin, le violon le tient pendant que la guitare chante. Pour improviser : Mi majeur ; au milieu, Mi mineur, avec Ré# sur Si. Peu de notes : tiens-les, et laisse les accords changer dessous.",ph,nomme(ch))
    i=s.index('{id:"metal-becker-si-reste"'); i=fin_grille(s,i); s=s[:i]+(',\n' if s[i-1]!=',' else '\n')+OG.rstrip().rstrip(',')+s[i:]
    s=nouveaute(s,ID,"v2004 : Becker, l'hymne — le violon tient le Si pendant que la guitare chante (Metal)",2004)
    # un trait se reconnaît aux temps écrits ; le petit retard « humain » de la note d'arrivée ne doit pas en faire sortir la dernière note (l'hymne : sweeps à 0,159 s)
    s=rep(s,'E=L.map((e,i)=>L[i+1]?(L[i+1].beat-e.beat)*beatSec+(L[i+1].lag||0)-(e.lag||0):e.dur*beatSec), ok=x=>x>0.02 && x<0.17;','E=L.map((e,i)=>L[i+1]?(L[i+1].beat-e.beat)*beatSec:e.dur*beatSec), R=L.map((e,i)=>L[i+1]?(L[i+1].lag||0)-(e.lag||0):0), ok=x=>x>0.02 && x<0.17;')
    s=rep(s,'L[k].trait=E[k];','L[k].trait=Math.min(0.169, E[k]+R[k]);')
    s=rep(s,'>v2002 · 01/01</div>','>v2004 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',[len(x) for x in re.findall(r'id:"metal-becker-(?:si-reste|hymne)".*?desc:"([^"]*)',s,re.S)])
