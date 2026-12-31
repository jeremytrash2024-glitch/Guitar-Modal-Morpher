# python3 outils/patch1977.py [base v1976] — v1977 : « Blast glacial — le Ré gelé » (Jérémy, sur les deux maquettes : « Moi aussi je préfère la B mais on garde les deux »).
# ♩ 172, Ré mineur, 109 s par tour. Un doigt reste gelé, le Ré de la corde de Sol (case 7), sous cinq accords, puis il craque d'une case (Do#). 1er tour = la maquette ; 2e : le synthé prend le trémolo en notes liées, la guitare chante le dégel ; 3e : balayages et tapping à la place du trémolo, qui ne revient qu'à la fin, sur le Ré gelé, tout en haut.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from blast import *
def ecrire5(L,V,gam):
    """n, temps, rythme, nappe, 3 guitares, 3 basses, 3 × (synthé ou flûte, guitare)"""
    ph=[[],[],[]]; ch=[]; t0=0
    for n,d,gr,nap,g3,b3,T in L:
        r=[[mes(y) for y in x.split('/')] for x in g3]; bb=[B(x) for x in b3]; so=[P(x[1]) for x in T]
        for t in range(3):
            v=P(T[t][0]); ph[t]+=[[z[1],round(t0+z[0],3),z[2]]+z[3:] for z in v]
            for q in v+so[t]: assert q[0]+q[2]<=d+1e-3,(n,t,q)
        t0+=d
        ch.append('{name:"%s",beats:%g,voicing:"%s",scale:"%s",groove:"%s",%s%snappeDb:%d,%s}'%(n,d,V[n],gam(n),gr,''.join('riff%s:%s,'%(['','2','3'][t],j(r[t])) for t in range(3)),''.join('basseLigne%s:%s,'%(['','2','3'][t],j(bb[t])) for t in range(3)),nap,','.join('soloEcrit%s:%s'%(['','2','3'][t],j(so[t])) for t in range(3))))
    return ph,ch,t0
SA.update({"F":"C4 F4 A4 C5 F5 A5 C6 A5","C":"G3 C4 G4 C5 E5 G5 C6 G5"})
CAL2="0n7@0*1.6 2n5@2*1.3/0n4@3*1.3 2n5@2*1.3/0n7@1*1.4 2n5@2*1.3/0n4@3*1.2 2n5@2*1.2"; CAL3="0n7@0*1.6 2n5@2*1.4/2n5@2*1.4/0n7@1*1.4 2n5@2*1.4/2n5@2*1.4"
def bv(n):
    q=12 if RA[n]+12<=48 else -5
    return [bs(n),f"0,0,.9 1.5,0,.4 2.5,0,.9 3.5,0,.4 4,0,.9 5,0,.4 6,0,.9 7,{q},.9",f"0,0,.4 1,0,.4 1.5,0,.4 2.5,0,.9 4,0,.4 5,0,.4 5.5,0,.4 6.5,{q},.9 7.5,0,.4"]
blv=lambda n:[bl(n),"0,0,2.9 3,0,.9 4,0,3.8","0,0,3.4 4,0,3.8"]
x4=lambda f:[f(0),f(1),f(2)]
def lisse(t): return t.replace(' z',' v')
ca={0:(("",""),("8 A5 7.5 v",""),("","8 D5 7.5 v")),1:(("",""),("8 F5 7.5 v",""),("","8 D5 7.5 v")),2:(("",""),("8 D5 4 v|12 G5 3.5 v",""),("","8 D5 7.5 v")),3:(("8 D6 7.5 v",""),("8 D6 7.5 v",""),("","8 D5 7.5 v"))}
LA_=[(n,16,Si,2,[CAL,CAL2,CAL3],[nu if i<2 else te]*3,ca[i]) for i,(n,*_) in enumerate(A_[:4])]
g1={i:x[1] for i,x in enumerate(P1)}
b2={0:(lisse(g1[0]),""),1:("",g1[1]),2:(lisse(g1[2]),""),3:("",g1[3]),4:("0 D6 4 v|4 C6 2 v|6 A5 1.9 v",up("Dm",6)),5:("0 D6 7.6 v",g1[5]),6:("0 E6 4 v|4 D6 3.9 v",""),7:("0 E6 3.8 v",J(up("A",0),dn("A",2),"4 C#5 3.5 v"))}
b3_={0:("",J(up("Dm",0),"2 D6 5.8 v")),1:("",J(up("Bb",0),"2 A#5 5.8 v")),2:("",J(up("Gm",0),"2 G5 5.8 v")),3:("",J(up("Ebmaj7",0),"2 D6 5.8 v")),4:("0 A5 7.6 v",J(tp(0,"F5 A4 D5",4),"3 F5 4.8 v")),5:("0 F6 7.6 v",J(tp(0,"F5 A#4 D5",4),"3 F5 4.8 v")),6:("0 D6 7.6 v",J(tp(0,"E5 A4 D5",4),"3 D5 4.8 v")),7:("0 C#6 7.4 v",J(tp(0,"E5 A4 C#5",4),"3 C#5 4.5 v"))}
LA_+=[(n,8,BD if i<4 else BL,-3 if i<4 else -1,x4(lambda t:fk(i+t)),bv(n),((p,g),b2[i],b3_[i])) for i,(n,g,p) in enumerate(P1)]
d3={0:lambda p,g:(p,""),1:lambda p,g:("",p),2:lambda p,g:(p,""),3:lambda p,g:("",p),4:lambda p,g:(p,J("0 F5 3 v|3 A5 1|4 C6 1.9 v",up("F",6))),5:lambda p,g:(p,J("0 C6 3 v|3 A#5 1|4 G5 1.9 v",up("C",6))),6:lambda p,g:(p,J("0 G5 3 v|3 A#5 1|4 D6 1.9 v",up("Ebmaj7",6))),7:lambda p,g:(p,J(tp(0,"E5 A4 D5",8),"6 D5 1.9 v"))}
LA_+=[(n,8,Lg,1 if i<4 else 2,x4(lambda t:lb(i+t)),blv(n),((p,g),(g,p),d3[i](p,g))) for i,(n,p,g) in enumerate(DE_)]
s2={0:(J(up("Dm",0),dn("Dm",2),"4 F5 3.6 v"),""),1:("",J(up("Bb",0),dn("Bb",2),"4 F5 3.6 v")),2:(J(up("Gm",0),dn("Gm",2),"4 A#5 3.6 v"),""),3:("",J(up("Ebmaj7",0),dn("Ebmaj7",2),"4 G5 3.6 v")),4:("0 D6 3 v|3 C6 1|4 A5 3.6 v",J(up("Dm",4),"6 D6 1.9 v")),5:("4 D6 3.6 v",J(tp(0,"F5 A#4 D5",4),"3 A5 1|4 F5 3.6 v")),6:("",J(tp(0,"A5 D5 E5",8),"6 A5 1.9 v")),7:("0 E6 7.6 v",J(tp(0,"A5 C#5 E5",8),"6 C#6 1.9 v"))}
s3={0:("",J(tp(0,"F5 A4 D5",4),tp(3,"A5 D5 F5",4),"6 D6 1.9 v")),1:("",J(up("Bb",0),"2 A#5 1.9 v",dn("Bb",4),"6 D5 1.9 v")),2:("",J(tp(0,"D5 G4 A#4",4),tp(3,"A#5 D5 G5",4),"6 A#5 1.9 v")),3:("0 G5 7.6 v",J(up("Ebmaj7",0),dn("Ebmaj7",2),up("Ebmaj7",4),"6 D6 1.9 v")),4:(J(up("Dm",0),dn("Dm",2),up("Dm",4),"6 F6 1.9 v"),"0 D5 7.6 v"),5:("0 D6 3 v|3 F6 1|4 D6 3.6 v","0 A#5 3 v|3 D6 1|4 A#5 3.6 v"),6:("",J(tp(0,"E5 A4 D5",4),tp(3,"A5 D5 E5",4),"6 D6 1.9 v")),7:("0 E6 7.6 v",J(up("A",0),dn("A",2),up("A",4),"6 C#6 1.9 v"))}
LA_+=[(n,8,BL,-1,x4(lambda t:fk(i+2+t)),bv(n),((p,g),s2[i],s3[i])) for i,(n,g,p) in enumerate(SO)]
LA_+=[("Asus4",4,"metalCoup",-60,["0p.3*1.2 2n1.9@62*1.7"]*3,["0,0,.3"]*3,(("",""),("2 D5 1.9 v",""),("","2 D6 1.9 v"))),("A",4,Si,-60,["0n3.6@61*1.8"]*3,["0,0,x"]*3,(("",""),("0 C#5 3.6 v",""),("","0 C#6 3.6 v")))]
LA_+=[(n,8,BL,3,x4(lambda t:fk(i+t)),bv(n),((p,g),(lisse(g),p),(p,"0 D6 7.9 z"))) for i,(n,p,g) in enumerate(FI)]
z="0p12*1.2/0n.2@2*.01/0n.2@2*.01/0n.2@2*.01"; LA_+=[("Dm",16,"metalFin",3,[z]*3,["0,0,3.8 4,0,3.8 8,0,3.8 12,0,3"]*3,(("0 F6 1|1 E6 1|2 D6 12 v","0 F5 2 z|2 D5 12 v"),("0 F5 2 v|2 D5 12 v","0 F6 1|1 E6 1|2 D6 12 v"),("0 F6 1|1 E6 1|2 D6 12 v","0 D6 2 z|2 A5 12 v")))]
def texte(ID,rac,K,lec,opts,v,nom,tempo,gr,desc,ph,ch): return '''{id:"%s", lecons:%s, root:"%s", scale:"%s", fondamentale:"nom", feel:"droit", echo:true, nappeAccord:true, nappe:"cordesE", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s, jeuVivant:true,   /* %s */
name:"%s", tempo:%d, groove:"%s",
desc:"%s",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,lec,rac,K,opts,v,nom,tempo,gr,desc,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-black-blast"; ph,ch,t0=ecrire5(LA_,VA,gA); assert t0==312,t0
    OG=texte(ID,"D","D:5","{modal:2, immobile:3, cadences:2}",'voix:"guitar", guitare:"electric", phraseSon:"rudess", rythmeDb:9, basseDb:-3, basseHarmoniques:-8, soloDb:-8.5, phraseDb:9, nappeDb:3','v1977 : réécrite',"Blast glacial — le Ré gelé",172,"blast","Le geste : un doigt reste gelé, le Ré de la corde de Sol, case 7, sous Ré m, Si♭, Sol m, Mi♭ maj7 et La sus4. Sur La, il craque et tombe d'une case, sur Do#. Au milieu, le dégel : Fa et Do. Pour improviser : Ré mineur (Ré Mi Fa Sol La Si♭ Do), Mi♭ sur Mi♭ maj7, Do# sur La. Reviens toujours te poser sur le Ré.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s=rep(s,'\n"%s":7,'%ID,'')
    s=rep(s,'\nmetalGalop:{label:','''
metalBlastLeger:{label:"🤘 Blast, la grosse caisse seule", hidden:true, kit:"metal", drum:{kick:[[0,.9],[1,.7],[2,.9],[3,.7]],snare:[],hihat:[[.5,.35],[1.5,.35],[2.5,.35],[3.5,.35]]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1977
metalGalop:{label:'''); s=rep(s,'metalSilence metalDemi ','metalSilence metalBlastLeger metalDemi '); s=rep(s,'metalGalop:"guitar", ','metalGalop:"guitar", metalBlastLeger:"guitar", ')
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=nouveaute(s,ID,"v1977 : Blast glacial réécrit, le Ré gelé — un doigt qui ne bouge pas, puis qui craque (Metal)",1977)
    s=rep(s,'>v1976 · 31/12</div>','>v1977 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
