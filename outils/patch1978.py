# python3 outils/patch1978.py [base v1977] — v1978 : nouvelle grille Metal lente « L'écho », Do# mineur, ♩ 66, 131 s par tour (la préférée des deux maquettes, pour lui comme pour moi).
# 1er tour = la maquette : la guitare appelle, le shakuhachi répète, change une note, revient trop tôt ; tempête, silence, il parle en premier. 2e : c'est lui qui appelle, et la guitare devient l'écho. 3e : ils se partagent la même phrase, puis chantent ensemble ; à la fin la guitare appelle, et personne ne répond.
import sys; sys.path.insert(0,'outils')
from patch1977 import *
m2=[  # 2e tour, accords 1 à 8 : (flûte, guitare)
 ("0 C#5 1|1 E5 .5|1.5 G#5 .5|2 F#5 1.9 v","4 C#5 1|5 E5 .5|5.5 G#5 .5|6 F#5 1.9 v"),("0 A5 1|1 G#5 .5|1.5 E5 .5|2 C#5 1.9 v","4 A5 1|5 G#5 .5|5.5 E5 .5|6 C#5 1.9 v"),("0 B5 1|1 G#5 .5|1.5 F#5 .5|2 G#5 1.9 v","4 B5 1|5 G#5 .5|5.5 F#5 .5|6 E5 1.9 v"),("0 B5 1|1 A5 .5|1.5 G#5 .5|2 D#5 1.9 v","4 B5 1|5 A5 .5|5.5 G#5 .5|6 G#5 1.9 v"),
 ("0 F#5 1|1 A5 .5|1.5 C#6 .5|2 B5 1.4 v","3.5 F#5 1|4.5 A5 .5|5 C#6 .5|5.5 A5 2.3 v"),("0 D6 1|1 C#6 .5|1.5 A5 .5|2 F#5 .9 v","3 D6 1|4 C#6 .5|4.5 A5 .5|5 D5 2.8 v")]
m3=[("1 F#5 .5|2 C#5 1.9 v|5 F#5 .5|6 E5 1.9 v","0 G#5 1|1.5 E5 .5|4 G#5 1|5.5 E5 .5|6 C#5 1.9 v"),("1 F#5 .5|2 A5 1.9 v|5 F#5 .5|6 A5 1.9 v","0 E5 1|1.5 E5 .5|4 E5 1|5.5 E5 .5|6 C#5 1.9 v"),("1 B5 .5|2 E5 1.9 v|5 B5 .5|6 E6 1.9 v","0 G#5 1|1.5 G#5 .5|4 G#5 1|5.5 G#5 .5|6 B5 1.9 v"),("1 E5 .5|2 B5 1.9 v|5 E5 .5|6 G#5 1.9 v","0 D#5 1|1.5 D#5 .5|4 D#5 1|5.5 D#5 .5|6 B4 1.9 v"),
 ("0 C#6 1|1 B5 .5|1.5 A5 .5|2 E6 1.4 v|4 C#6 3.6 v","0 A5 1|1 G#5 .5|1.5 F#5 .5|2 C#6 1.4 v|4 A5 3.6 v"),("0 A5 1|1 G#5 .5|1.5 F#5 .5|2 D6 1.9 v|5 F#5 2.8 v","0 F#5 1|1 E5 .5|1.5 D5 .5|2 A5 1.9 v|5 D5 2.8 v"),("2 G#5 .9 v|5 B5 .9 v","0 E5 .5|.5 G#5 .5|1 C#6 .9 v|3 C#6 .5|3.5 B5 .5|4 G#5 .9 v|6 E5 .5|6.5 G#5 .5|7 C#6 .9 v"),("0 C6 .5|.5 D#6 .4|1 C6 .5|1.5 D#6 .4|2 D#6 .4|3 D#6 .4|4 G#5 3.6 v","0 G#5 .5|.5 C6 .4|1 G#5 .5|1.5 C6 .4|2 C6 .4|3 C6 .4|4 D#6 3.6 v")]
PAS=lambda q:[f"0,0,.9 1.5,0,.4 2.5,0,.9 4,0,.9 5.5,0,.4 6.5,0,.4 7,{q},.8",f"0,0,.9 1.5,0,.4 2,0,.9 4,0,.9 5.5,0,.4 6,{q},.9 7,0,.8",f"0,0,.4 .75,0,.2 1.5,0,.9 3.5,0,.4 4,0,.9 5.5,0,.9 6.5,{q},.4 7,0,.8"]
LO=[lo,"0,0,2.8 3,0,.8 4,0,3.6","0,0,1.8 2,0,1.8 4,0,3.6"]; MU=["0,0,x 4,0,x"]*3; P4=[p4,"0,0,.4 .75,0,.2 1.5,0,.4 2,0,.4 2.5,0,.4 3.5,0,.4","0,0,.4 .5,0,.4 1.25,0,.2 1.5,0,.4 2.5,0,.4 3,0,.4 3.5,0,.4"]
LB_=[("C#m",8,Si,0,["0r3.6*1.1/0r3.6*1","0r3.6*1.1/0r1.8*.9 2r1.8*.8","0r3.6*1.1/0p3.6*.9"],MU,(("",""),("","4 G#4 3.6 v"),("4 C#5 3.6 v","")))]
def r3(k): return [nb(k),nb(k+1),nb(k+2)]
QN={1:MU,2:LO,3:LO,4:LO,5:PAS(7),6:PAS(-5),7:PAS(7),8:PAS(7)}
for i in range(1,9):
    n,d,gr,nap,g,b,p,so=B_[i]; k=[NB.index(g.split('/')[0])][0]
    LB_.append((n,d,gr,nap,r3(k),QN[i],((p,so),m2[i-1] if i<7 else (so,p),m3[i-1])))
S2=[("0 C#6 1|1 B5 1|2 A5 1.9 v",J(t9(0,"E5 A4 C#5",6),"2 E5 1.9 v")),("0 D#6 1|1 C#6 1|2 B5 1.9 v",J(t9(0,"F#5 B4 D#5",6),"2 F#5 1.9 v")),("0 E6 3.6 v",J(u8("C#m",0),d8("C#m",1),u8("C#m",2),"3 E5 .9 v")),("0 G#5 1|1 B5 1|2 C#6 1.9 v",J(t9(0,"E5 G#4 C#5",3),t9(1,"G#5 C#5 E5",3),t9(2,"C#6 E5 G#5",3),"3 C#6 .9 v")),
 ("0 A5 1|1 B5 1|2 C#6 1.9 v",J(u8("F#m",0),d8("F#m",1),"2 A5 1.9 v")),("0 B5 1|1 C#6 1|2 D#6 1.9 v",J(t9(0,"B5 D#5 F#5",9),"3 B5 .9 v")),("0 D6 3.6 v",J(u8("D",0),d8("D",1),u8("D",2),"3 D6 .9 v")),("0 C6 1|1 D#6 1|2 C6 1.9 v",J(t9(0,"G#5 C5 D#5",6),u8("G#",2),"3 D#5 .9 v"))]
S3=[("0 E6 3.6 v",J(u8("A",0),d8("A",1),u8("A",2),"3 A5 .9 v")),("0 D#6 1.9 v|2 B5 1.8 v",J(t9(0,"D#6 F#5 B5",6),"2 B5 1.9 v")),("0 C#6 3.6 v",J(t9(0,"E5 G#4 C#5",9),"3 E5 .9 v")),("0 E6 3.6 v",J(u8("C#m",0),d8("C#m",1),"2 G#5 1.9 v")),
 ("0 C#6 3.6 v",J(t9(0,"A5 C#5 F#5",9),"3 A5 .9 v")),("0 F#5 1.9 v|2 D#6 1.8 v",J(u8("B",0),"1 D#6 2.8 v")),("0 A5 3.6 v",J(t9(0,"F#5 A4 D5",3),t9(1,"A5 D5 F#5",3),"2 A5 1.9 v")),("0 G#5 3.6 v",J(t9(0,"D#5 G#4 C5",3),t9(1,"G#5 C5 D#5",3),t9(2,"C6 D#5 G#5",3),"3 C6 .9 v"))]
N3=NC+["0k.12@0*1.4 .75k.1@1*1.1 1.5k.12@0*1.3 2.25k.1@1*1.1 2.75k.3@0*1.4 3.75k.1@1*1.1"]
LB_+=[(n,4,BZ,1,[N3[(i+t)%3] for t in range(3)] if i else [NC[0],N3[1],N3[2]],P4,((p,g),S2[i],S3[i])) for i,(n,g,p) in enumerate(SQ)]
W=["0n.2@2*.01/0n.2@2*.01"]*3; F_=B_[17:]
LB_+=[("C#m",8,Si,-60,W,MU,((F_[0][6],F_[0][7]),("5.5 G#5 .5|6 F#5 1.9 v","1 C#5 1|2 E5 .5|2.5 G#5 .5|3 F#5 2 v"),("1 G#5 1|2 F#5 .5|2.5 E5 .5|3 C#5 1 v","4 G#5 1|5 F#5 .5|5.5 E5 .5|6 D#5 1.9 v"))),
 ("C#m",8,DM,3,r3(0),PAS(7),((F_[1][6],F_[1][7]),(m2[0][1],m2[0][0]),("0 B5 1|1 A5 .5|1.5 G#5 .5|2 E5 1.9 v|4 G#5 3.6 v",c1+"|4 E5 1|5 F#5 .5|5.5 E5 .5|6 C#5 1.9 v"))),
 ("A",8,DM,3,r3(2),PAS(7),((F_[2][6],F_[2][7]),("4 A5 1|5 G#5 .5|5.5 E5 .5|6 E5 1.9 v",m2[1][0]),("0 C#6 1|1 D#6 .5|1.5 C#6 .5|2 E6 1.9 v|4 E6 3.6 v",c2+"|4 C#6 3.6 v"))),
 ("D",8,DM,3,r3(1),PAS(-5),((F_[3][6],F_[3][7]),(F_[3][7],F_[3][6]),("0 D6 1|1 A5 1|2 F#5 5.5 v","0 A5 1|1 F#5 1|2 D5 5.5 v"))),
 ("C#m",8,"metalFin",3,["0r7*1.2/0n.2@2*.01"]*3,LO[:1]*3,((F_[4][6],F_[4][7]),(c1,cal_(4,c1)),("",c1)))]
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-echo-neige"; assert '"%s"'%ID not in s; ph,ch,t0=ecrire5(LB_,VB,gB); assert t0==144,t0
    OG=texte(ID,"C#","C#:5","{modal:2, voicings:2}",'voix:"nylon", phraseSon:"shakuhachi", rythmeDb:12, basseDb:-4, basseHarmoniques:-12, soloDb:-6.5, phraseDb:0, nappeDb:3','v1978',"L'écho — Do# mineur sous la neige",66,"metalDemi","Le geste : des accords posés, une relance, puis plus rien : laisse la place. La guitare appelle, l'écho répond de l'autre côté de la vallée. Il répète, puis il change une note, puis il revient trop tôt. Pour improviser : Do# mineur (Do# Ré# Mi Fa# Sol# La Si), Ré sur l'accord de Ré, Do sur Sol#. Joue une phrase courte, puis tais-toi : l'écho la redit. Réponds-lui en changeant la fin.",ph,ch)
    i=s.index('{id:"metal-black-blast"'); k=fin_grille(s,i); assert s[k] in ',\n]',s[k:k+5]; s=s[:i]+OG+',\n'+s[i:]
    s=rep(s,'\nmetalBlastLeger:{label:','''
metalBlizzard:{label:"🤘 Blizzard", hidden:true, kit:"metal", drum:{kick:[[0,1],[.25,.6],[.5,.8],[.75,.6],[1,.9],[1.25,.6],[1.5,.8],[1.75,.6],[2,1],[2.25,.6],[2.5,.8],[2.75,.6],[3,.9],[3.25,.6],[3.5,.8],[3.75,.6]],snare:[[1,1],[3,1],[3.75,.4]],hihat:[[0,.5],[.5,.4],[1,.5],[1.5,.4],[2,.5],[2.5,.4],[3,.5],[3.5,.4]]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1978
metalBlastLeger:{label:'''); s=rep(s,'metalSilence metalBlastLeger ','metalSilence metalBlizzard metalBlastLeger '); s=rep(s,'metalBlastLeger:"guitar", ','metalBlastLeger:"guitar", metalBlizzard:"guitar", ')
    s=nouveaute(s,ID,"v1978 : nouvelle grille, L'écho — Do# mineur sous la neige, guitare et shakuhachi qui se répondent (Metal lent)",1978)
    s=rep(s,'>v1977 · 31/12</div>','>v1978 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
