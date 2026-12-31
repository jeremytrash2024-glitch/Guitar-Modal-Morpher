# python3 outils/patch1988.py [base v1987] — v1988 : « Djent locrien — le triton qui danse » remplace l'ancienne « Djent locrien » (Jérémy, sur les deux maquettes : « A »).
# ♩ 112, Mi locrien, 109 s par tour. La basse a le thème (Mi, Mi, le saut vers Si♭), un refrain qui se chante (Ré m, Si♭, Fa, Do), les deux ensemble à la fin, et le Mi monte sur Fa.
# 1er tour = la maquette, sauf une fausse note de basse corrigée sous Si♭ (Mi♭ → Mi) et un balayage sur le dernier Do ; 2e : le synthé chante le refrain, le thème de la basse passe à la guitare ; 3e : le synthé prend le thème, puis synthé et guitare se répondent de plus en plus court.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1985 import groove
from patch1978 import *
from locrien import *
GF=["C","D","E","F","G","A","A#"]
def tierceF(t):
    o=[]
    for x in t.split('|'):
        a=x.split(' '); k=GF.index(a[1][:-1])+2; a[1]=GF[k%7]+str(int(a[1][-1])+(k>6)); o.append(' '.join(a))
    return '|'.join(o)
def th3(n,fin=0):   # la première mesure du thème ne change jamais ; la deuxième, à chaque tour
    a,b,c,d,e,f=SI[n]; m1=f"0,0,.4 .75,0,.2 1.5,{a},.4 2,{b},.4 2.5,{c},.6 3.5,0,.4 "
    return [th(n,fin),m1+f"4,0,.4 4.75,0,.2 5.5,{a},.4 6,{b},.4 6.5,{c},.4 7,{d},.9",m1+f"4,0,.9 5.5,0,.4 6,{d},.4 6.5,{e},.4 7,{c},.4 7.5,{fin},.4"]
dr3=[dr(""),"0,0,.4 .75,0,.2 1.5,0,.9 2.5,0,.4 3.5,0,.4 4,0,.4 4.75,0,.2 5.5,0,.4 6.5,0,.9 7.5,0,.4","0,0,.4 .75,0,.2 1.5,0,.4 2.5,0,.4 3,0,.4 3.5,0,.4 4,0,.4 5.5,0,.4 6.5,0,.4 7,0,.4 7.5,0,.4"]
lg3=[lg,"0,0,1.4 1.5,0,1.4 3,0,.9 4,0,1.4 5.5,0,1.4 7,0,.9","0,0,1.9 2,0,1.4 3.5,0,.4 4,0,1.9 6,0,1.4 7.5,0,.4"]
M_=[m for _,m in R1]
def deb(t): return '|'.join(x for x in t.split('|') if float(x.split()[0])<4)
T2={0:("5.5 F5 .5|6 A5 1.9 v",""),1:("","4 D5 1.5 v|5.5 C5 .5|6 A#4 1.9 v"),2:("","0 A4 3 v|3 C5 1|4 F5 3.6 v"),3:("0 E5 3 v|3 G5 1|4 C6 3.6 v",""),4:("",""),5:("3 A#5 .5|3.5 A5 .5|4 G5 2.8 v",""),
 6:("","0 E5 .7|.75 E5 .7|1.5 A#5 1.4 v|4 E5 .7|4.75 E5 .7|5.5 G5 2.4 v"),7:("0 C6 1|1 A#5 .5|1.5 A5 .5|2 C6 5.6 v",""),8:("","0 E5 .7|.75 E5 .7|1.5 D6 1.4 v|3 C6 .5|3.5 A#5 .5|4 A5 1|5 G5 2.8 v"),9:("0 A5 1|1 C6 1|2 F6 1.9 v|4 E6 1|5 D6 1|6 C6 1.9 v",""),
 14:(J(v6("Gm",0),w6("Gm",1),"2 A#5 1.9 v|4 D6 3.6 v"),"4 G5 3.6 v"),15:("0 E6 3.6 v",J(v6("C",0),w6("C",1),"2 G5 1.9 v|4 E5 1|5 G5 1|6 C6 1.8 v")),16:(J(t3(0,"C6 F5 A5",4),"2 C6 1.9 v|4 F6 3.6 v"),"4 A5 3.6 v"),17:("0 F6 3.6 v",J("0 A#5 1|1 A5 .5|1.5 F5 .5|2 D5 1.9 v",v6("Bb",4),w6("Bb",5),v6("Bb",6),"7 A#5 .9 v")),
 18:("4 G5 3.6 v",J(t3(0,"G5 A#4 E5",4),t3(2,"A#5 E5 G5",4),"4 A#5 1.5 v|5.5 A5 .5|6 G5 1.8 v")),19:("2 A#5 1.8 v",""),24:("0 G5 3.6 v|4 E5 3.6 v","0 A#5 1|1 A5 .5|1.5 G5 .5|2 E5 1.9 v|4 G5 1.5 v|5.5 F5 .5|6 A#4 1.9 v"),25:("0 C6 7 v","0 F5 1|1 A5 1|2 F6 5.5 v")}
T3={0:("","5.5 A4 .5|6 D5 1.9 v"),1:("4 D6 1.5 v|5.5 C6 .5|6 A#5 1.9 v","0 F5 3.6 v"),2:("4 F6 1.5 v|5.5 E6 .5|6 C6 1.9 v","0 A5 3.6 v"),3:("4 E6 3.6 v","0 G5 1|1 F5 .5|1.5 E5 .5|2 G5 1.9 v"),4:("",""),
 5:("0 E5 .5|.75 E5 .5|1.5 A#5 .45|2 A5 .45|2.5 G5 .9|4 E5 .5|4.75 E5 .5|5.5 F5 .9|6.5 G5 .45|7 F5 .45|7.5 E5 .4",""),6:("0 G5 .5|.5 A5 .5|1 A#5 .9 v|4 A#5 .5|4.5 C6 .5|5 D6 .9 v","2 G5 .5|2.5 F5 .5|3 E5 .9 v|6 A#5 .5|6.5 A5 .5|7 G5 .9 v"),7:("0 A5 .5|.5 A#5 .5|1 C6 .9 v|4 C6 .5|4.5 D6 .5|5 F6 .9 v","2 A5 .5|2.5 G5 .5|3 F5 .9 v|6 C6 .5|6.5 A#5 .5|7 A5 .9 v"),
 8:("0 E6 .5|.5 D6 .4|2 D6 .5|2.5 C6 .4|4 A#5 3.6 v","1 A#5 .5|1.5 A5 .4|3 A5 .5|3.5 G5 .4|4 G5 3.6 v"),9:("0 F6 .5|.5 E6 .4|2 E6 .5|2.5 C6 .4|4 C6 3.6 v",J("1 C6 .5|1.5 A5 .4|3 A5 .5|3.5 F5 .4",v6("F",4),"5 A5 2.8 v")),
 14:("0 G6 3.6 v",J(v6("Gm",0),w6("Gm",1),v6("Gm",2),"3 G5 1.4 v|4.5 A5 .5|5 A#5 2.8 v")),15:("4 E6 3.6 v",J(t3(0,"C6 E5 G5",4),t3(2,"E6 G5 C6",4),"4 G5 3.6 v")),16:(J(v6("F",0),w6("F",1),"2 C6 1.9 v"),"4 C6 1|5 A5 1|6 F5 1.8 v"),17:("4 A#5 3.6 v",J(v6("Bb",0),w6("Bb",1),v6("Bb",2),"3 D6 4.6 v")),
 18:("0 D6 1.5 v|1.5 C6 .5|2 A#5 5.6 v",J(t3(0,"E5 G4 A#4",4),t3(2,"G5 A#4 E5",4),t3(4,"A#5 E5 G5",4),"6 A#5 1.8 v")),19:("2 E6 1.8 v","2 A#5 1.8 v"),24:("4 A#5 1|5 C6 1|6 D6 1.8 v","0 A#5 1|1 A5 .5|1.5 G5 .5|2 E5 5.6 v"),25:("0 E6 1|1 C6 1|2 F6 5.5 v","0 A5 1|1 G5 1|2 A5 5.5 v")}
for i,n in enumerate(("Dm","Bb","F","C")):
    T2[10+i]=(M_[i],R2[i] if i>1 else ""); T3[10+i]=(M_[i],J(deb(R2[i]),v6(n,6),"7 %s .9 v"%("D6","D6","A5","C6")[i])); T2[20+i]=(R2[i],M_[i]); T3[20+i]=("0 C6 1|1 A5 .5|1.5 A#5 .5|2 C6 1.9 v|4 F6 1.5 v|5.5 D6 .5|6 C6 1.9 v" if i==0 else tierceF(M_[i]) if i==1 else R2[i],M_[i])
BAL=J(deb(R2[3]),"4 E5 1|5 F5 .9",v6("C",6),"7 C6 .9 v"); T2[13]=(M_[3],BAL); AL[23]=AL[23][:7]+(BAL,)
LT=[]; cl=lambda k:LB[k%3]+'/'+LB[(k+1)%3]; tn=["0,0,3.8 4,0,3.6","0,0,5.8 6,0,1.8","0,0,2.9 3,0,.9 4,0,3.8"]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(AL):
    if i<4: k=[g.split('/')[0]==x for x in LB].index(True); G3=[cl(k),cl(k+1),cl(k+2)]; B3=[b]*3 if i==0 else tn
    elif i==4: G3=[g]*3; B3=th3(n)
    elif i==5: G3=[g,"0n.1@0*.01/1k.2@0*1.2 3k.45@0*1.3","3k.2@0*1.2/1k.2@0*1.2 3k.45@0*1.3"]; B3=th3(n)
    elif i in (6,7,8,9): G3=[pk(i+t) for t in range(3)]; B3=th3(n,{6:1,7:-1,8:1}.get(i,0))
    elif 10<=i<14: G3=[cl(i-10+t) for t in range(3)]; B3=lg3
    elif 14<=i<19: G3=[pk(i-13+t) for t in range(3)]; B3=dr3
    elif i==19: G3=[g]*3; B3=[b]*3
    elif i<24: G3=[pk(i-20+t) for t in range(3)]; B3=th3(n)
    elif i==24: G3=[cl(0),cl(1),cl(2)]; B3=lg3
    else: G3=[g]*3; B3=[b]*3
    if i==6: G3[0]=pk(0); G3[1]=pk(1); G3[2]=pk(2)
    LT.append((n.rstrip('^'),d,gr,nap,G3,B3,((p,so),T2[i],T3[i]),n))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-djent-locrien"
    ph,ch,t0=ecrire5([x[:7] for x in LT],{k:v for k,v in VT.items()},gL); assert t0==204,t0
    ch=[re.sub(r'voicing:"[^"]*"','voicing:"%s"'%VT[LT[i][7]],c,count=1) for i,c in enumerate(ch)]
    OG=texte(ID,"E","E:6","{modal:3, basses:3}",'voix:"guitar", guitare:"electric", phraseSon:"rudess", rythmeDb:10.5, basseDb:-1.5, basseHarmoniques:-8, soloDb:-7, phraseDb:9, nappeDb:3','v1988 : réécrite',"Djent locrien — le triton qui danse",112,"metalDemi","Le geste : la basse a le thème, Mi, Mi, puis le saut vers Si♭ ; toi, tu réponds en coups secs sur Mi m7♭5, case 7. Au refrain, la main reste cases 5 à 8 : Ré m, Si♭, Fa, puis Do. À la fin, le refrain se chante sur la phrase de basse. Pour improviser : Mi locrien partout (Mi Fa Sol La Si♭ Do Ré), les notes de Fa majeur. Le Mi attend le Fa : fais-le attendre, puis monte d'une case.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s)
    s=groove(s,'metalBoite',BOITE.strip('\n')+'   // v1988','metalCoeur')
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w),w)
    s=nouveaute(s,ID,"v1988 : Djent locrien réécrit, le triton qui danse — la basse a le thème, et un refrain à chanter (Metal)",1988)
    s=rep(s,'>v1987 · 31/12</div>','>v1988 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
    N={n:i for i,n in enumerate(["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"])}; O=[40,45,50,55,59,64]; mi=lambda x:N[x[:-1]]+12*int(x[-1])+12
    for i,x in enumerate(LT):
        pcs={(O[k]+int(y))%12 for k,y in enumerate(VT[x[7]].split('-')) if y!='x'}
        for t in range(3):
            p,q=P(x[6][t][0]),P(x[6][t][1])
            for w,z in [('p',z) for z in p]+[('g',z) for z in q]:
                if z[2]>=1.4 and mi(z[1])%12 not in pcs and any((mi(z[1])-c)%12 in(1,11) for c in pcs): print(i,x[7],'tour',t+1,w,z,'frotte')
            for z in p:
                for w in q:
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.8 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,x[7],'tour',t+1,z,w)
