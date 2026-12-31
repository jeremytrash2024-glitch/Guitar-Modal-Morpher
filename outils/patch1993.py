# python3 outils/patch1993.py [base v1992] — v1993 : « Ballade à l'orgue — la basse descend, le La reste (Malmsteen) » réécrite (Jérémy, sur la maquette : « J'aime beaucoup comme ça »).
# ♩ 72, 103 s par tour. Orgue d'église (calculé) et guitare saturée ; folk en arpèges. Accords gardés, un milieu en majeur et un dernier La majeur en plus.
# 1er tour = la maquette ; 2e : la guitare ouvre à l'octave grave, l'orgue prend le solo en doubles croches, c'est elle qui tient le La ; 3e : ils se répondent accord par accord, chantent à deux dans le milieu, et les deux thèmes se jouent ensemble sous le La de l'orgue.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from lamento import *
s_=lambda x:(x,""); g_=lambda x:("",x); n_=("",""); OC=[n for n,_ in CY]
bas=lambda t:re.sub(r'([A-G]#?)(\d)',lambda m:m[1]+str(int(m[2])-1),t)
M2={"C":"0 E5 1.4 v|1.5 F5 .5|2 G5 1.8 v","G/B":"0 B5 1.9 v|2 G5 1.8 v","Am^":"0 A5 1.4 v|1.5 B5 .5|2 C6 1.8 v","Em/G":"0 B5 2.6 v|3 G5 .9","F":"0 C6 2.4 v|2.5 D6 .5|3 C6 .9","C/E":"0 E6 2.6 v","Dm":"0 A5 .9|1 B5 .9|2 D6 1.8 v","E7":"0 B5 1.9 v|2 G#5 1.8 v"}
MO=[n for n,_ in CM]
T2=[g_(bas(TH1[n])) for n in OC]+[s_(TH2["Am"]),s_("0 G5 1.9 v|2 F5 .9|3 E5 .9"),s_("0 F#5 1.9 v|2 A5 1.8 v"),s_("0 C6 2.6 v"),s_("0 B5 1.6 v"),n_]
T2+=[g_(M2[n]) if i<4 else s_(M2[n]) for i,n in enumerate(MO)]
T2+=[s_(J(x4(0,"A5 E5 C5 E5 A5 B5 C6 E5"),"2 A5 1.8 v")),g_(J(x8(0,"C6 B5 A5 G5 A5 G5 F5 E5"),"1 C5 2.6 v")),s_(J(x4(0,"A5 D5 F#5 A5 D6 C6 A5 F#5"),"2 D5 1.4 v")),g_(J("0 A5 1.9 v",x6(2,"F4 A4 C5 E5 F5 A5"),"3 C6 .9 v")),s_(x4(0,"B5 A5 E5 A5 B5 E6 B5 A5")),g_(x8(0,"G#5 B5 D6 B5 G#5 F5 E5 D5 E5 F5 G#5 B5 D6 E6 D6 B5")),g_("0 D6 2.8 v")]
T2+=[(TH1[n],"0 A5 %g v"%(d-.15) if n!="E7" else "0 G#5 1.85 v") for n,d in CY]+[("0 C#5 3.6 v|4 E5 3.4 v","0 E6 3.6 v|4 A5 3.4 v")]
T3=[s_(TH1["Am"]),("0 D5 1.9 v","2 E5 .9|3 C5 .9"),("0 D5 1.9 v","2 A5 1.8 v"),s_("0 C5 2.4 v"),s_("0 A4 1.8 v"),g_(TH1["E7"]),
 g_(TH2["Am"]),s_("0 G5 2.6 v"),g_("0 A5 1.4 v|1.5 G5 .5|2 F#5 1.8 v"),s_("0 E5 .9|1 F5 .9|2 A5 1.4 v"),g_("0 B5 1.6 v"),n_,
 s_(MAJ["C"]),g_("0 D6 2.6 v"),s_(MAJ["Am^"]),g_("0 B5 2.6 v"),("0 F5 2.4 v|2.5 G5 .5|3 A5 .9",MAJ["F"]),("0 E5 1.9 v|2 C5 1.8 v",MAJ["C/E"]),("0 A5 .9|1 G5 .9|2 F5 1.8 v",MAJ["Dm"]),("0 B5 1.9 v|2 D6 1.8 v",MAJ["E7"]),
 g_(J("0 E6 1.9 v",x8(2,"D6 C6 B5 A5 B5 A5 G5 E5"),"3 A5 .9 v")),s_(J(x4(0,"G5 C6 E6 C6 G5 E5 G5 C6"),"2 E6 1.8 v")),g_(J(x6(0,"F#4 A4 D5 F#5 A5 D6"),"1 F#6 2.6 v")),s_(J("0 C6 1.9 v",x4(2,"A5 C6 F6 E6"),"3 C6 .9 v")),g_(J(x8(0,"B5 A5 B5 E6 B5 A5 B5 D6"),"1 B5 .9 v")),g_(x8(0,"B5 G#5 E5 G#5 B5 D6 B5 G#5 B5 D6 E6 D6 E6 F6 E6 F6")),(J(x4(1,"B5 A5 G#5 F5 E5 D5 B4 G#4"),"3 B4 .9 v"),"0 G#6 2.8 v")]
T3+=[(TH1[n],{"E7sus4":"","E7":"0 E5 .9|1 D5 .9"}.get(n,TH2[n])) for n in OC]+[("0 E5 3.6 v|4 C#5 3.4 v",J(x6(0,"A4 C#5 E5 A5 C#6 E6"),"1 A6 2.8 v|4 E6 3.4 v"))]
assert len(T2)==len(T3)==len(LM)==34,(len(T2),len(T3),len(LM))
QB={"Am":7,"Am/G":5,"D/F#":3,"Fmaj7":7,"E7sus4":7,"E7":7,"C":-5,"G/B":3,"Am^":7,"Em/G":4,"F":7,"C/E":3,"Dm":-5,"A":7}
RB={"Am":33,"Am/G":31,"D/F#":30,"Fmaj7":29,"E7sus4":28,"E7":28,"C":36,"G/B":35,"Am^":33,"Em/G":31,"F":29,"C/E":28,"Dm":38,"A":33}
def b2(n,d): q=QB[n]; return "0,0,1.4 1.5,0,.4 2,%d,1.4 3.5,0,.4"%q if d==4 else "0,0,1.4 1.5,%d,.4"%q
def b3(n,d): q=QB[n]; return "0,0,1.4 1.5,%d,.4 2,0,.9 3,%d,.9"%(q,q) if d==4 else "0,0,.9 1,%d,.9"%q
LV=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(LM):
    o=lambda k,f=1: f8(OR[k%3],d,f)
    if i<6: G3=[g,o(i,.85),o(i+1,.6)+' '+org(n,d,.55)+' '+ped(n,d,1.1)]; B3=[b,"0,0,%g"%(d-.3),"0,0,x"]
    elif i<12: G3=[g,o(i+1),o(i+2)+' '+org(n,d,.4)]; B3=[b,b2(n,d) if i>8 else b,b3(n,d) if i>7 else b]
    elif i<20: G3=[g,o(i+1,.9),o(i+2,.95)+' '+org(n,d,.4,'q')]; B3=[b,b2(n,d),b3(n,d)]
    elif i<26: G3=[g,o(i+2)+' '+org(n,d,.45,'q'),o(i,1.05)+' '+org(n,d,.6,'q')]; B3=[b,b3(n,d),b2(n,d)]
    elif i==26: G3=[g,org(n,d,1.1),org(n,d,.7,'q')+' '+ped(n,d)]; B3=[b]*3
    elif i<33: G3=[g,o(i+1)+' '+org(n,d,.4),o(i+2,1.05)+' '+org(n,d,.5,'q')+' 0q%g@%d*.75'%(d-.05,80 if n=="E7" else 81)]; B3=[b,b2(n,d),b3(n,d)]
    else: G3=[g,g.replace('q7.5','o7.5'),g.replace(' .5f7@0*1.2',' .25f7@0*1.2')]; B3=[b,"0,0,3.8 4,7,3.6","0,0,1.9 2,7,1.9 4,0,3.6"]
    LV.append((n,d,gr,nap,G3,B3,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-malmsteen-bach"; ph,ch,t0=ecrire5(LV,VL_,gL_); assert t0==124,t0
    ch=[c.replace('name:"Am^"','name:"Am"') for c in ch]
    OG=texte(ID,"A","A:5","{cadences:2, basses:1, voicings:1}",'voix:"guitar", phraseSon:"orgue", soloGuitare:"electric", rythmeDb:17, basseDb:-3, basseHarmoniques:-8, soloDb:-8, phraseDb:6, nappeDb:2, orgueGain:0.75','v1993 : réécrite',"Ballade à l'orgue — la basse descend, le La reste (Malmsteen)",72,"metalDemi","Le geste : le petit doigt garde le La, Mi aiguë case 5, pendant que la basse descend La, Sol, Fa#, Fa, Mi. Seul Mi 7 le lâche, pour le Sol#. Au milieu, la même descente en majeur, depuis Do. Pour improviser : La mineur (La Si Do Ré Mi Fa Sol) ; Fa# sur Ré/Fa#, Sol# sur Mi 7. Joue long, laisse l'orgue finir ses phrases, et garde la vitesse pour un ou deux traits.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=orgue(s); s=nouveaute(s,ID,"v1993 : Ballade à l'orgue — orgue d'église et guitare saturée, la basse descend sous un La tenu (Metal)",1993)
    s=rep(s,'>v1992 · 31/12</div>','>v1993 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1])); print(OG[:900]); print(s.count(ID))
    N={n:i for i,n in enumerate(["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"])}; O=[40,45,50,55,59,64]; mi=lambda x:N[x[:-1]]+12*int(x[-1])+12
    for i,x in enumerate(LV):
        pcs={(O[k]+int(y))%12 for k,y in enumerate(VL_[x[0]].split('-')) if y!='x'}
        for t in range(3):
            p,q=P(x[6][t][0]),P(x[6][t][1])
            for w,z in [('p',z) for z in p]+[('g',z) for z in q]:
                if z[2]>=1.4 and mi(z[1])%12 not in pcs: print(i,x[0],'tour',t+1,w,z,'FROTTE' if any((mi(z[1])-c)%12 in(1,11) for c in pcs) else 'couleur')
            for A in (p,q):
                for a,b in zip(A,A[1:]):
                    if b[0]<a[0]+a[2]-3e-3: print('chevauche',i,t,a,b)
            for z in p:
                for w in q:
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,x[0],'tour',t+1,z,w)
