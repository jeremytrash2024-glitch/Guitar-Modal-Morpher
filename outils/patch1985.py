# python3 outils/patch1985.py [base v1984] — v1985 : « Polymétrie en Mi — la roue à trois dents » remplace l'ancienne « Polymétrie syncopée en Mi » (Jérémy, sur les deux maquettes : « Les deux »).
# ♩ 120, Mi éolien, 134 s par tour. Basse, basse, guitare sèche : trois croches qui tournent contre une batterie à quatre temps ; huit tours de roue = trois mesures = un accord. La main garde Fa#–Si–Ré, le pouce bouge.
# 1er tour = la maquette ; 2e : places échangées, le synthé prend les traits rapides ; 3e : synthé et guitare se passent la roue, une dent chacun, puis chantent à deux voix.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from poly import *
def dents(notes):   # une note par tour de roue : synthé, guitare, synthé, guitare…
    o=[[],[]]
    for i,n in enumerate(notes.split()): o[i%2].append('%g %s 1.4'%(1.5*i,n))
    return '|'.join(o[0]),'|'.join(o[1])
def basse3(n,d):
    o=OC.get(n,12); a=[rb(n,d)]; b=[]; c=[]
    for i in range(int(d/1.5)):
        t=1.5*i; b+=['%g,0,.42'%t]+([] if i%4==2 else ['%g,%d,.3'%(t+.5,o if i%4==1 else 0)]); c+=['%g,0,.6'%t if i%4==3 else '%g,0,.42'%t,'%g,%d,.2'%(t+.75,o if i%4==0 and i else 0)]
    if d%1.5: b.append('%g,0,.4'%(d-.5)); c.append('%g,%d,.4'%(d-.5,o))
    return a+[' '.join(b),' '.join(c)]
O3=[[0,1,2,3],[0,3,2,1],[0,2,3,1]]
TX={12:["0,0,3.8 4,0,3.8 8,0,3.8","0,0,5.8 6,0,1.8 8,0,3.8","0,0,2.8 3,0,.9 4,0,3.8 8,0,3.8"],8:["0,0,3.4 4,0,1.9 6,0,1.8","0,0,2.9 3,0,.9 4,0,3.8","0,0,5.8 6,0,1.8"]}
M2={0:("","6 B4 1.4|7.5 D5 1.4|9 F#5 2.8 v"),1:("6 E5 1.4|7.5 F#5 1.4|9 B5 2.8 v",""),2:("","0 B5 2.8 v|3 A5 1.4|4.5 G5 1.4|6 D5 5.6 v"),3:("0 F#5 2.8 v|3 A5 1.4|4.5 B5 1.4|6 D6 5.6 v",""),4:("",""),5:("6 B5 1|7 G5 1|8 E5 3.6 v",""),
 6:("","0 D5 1|1 G5 1|2 B5 3.6 v|6 A5 1|7 B5 1|8 D6 3.6 v"),7:("0 D6 1|1 B5 1|2 F#5 3.6 v|6 A5 1|7 F#5 1|8 B5 3.6 v",""),8:("","0 E6 1|1 D6 1|2 B5 3.6 v|6 D6 1|7 B5 1|8 F#5 3.6 v"),9:("0 F#5 1|1 G5 1|2 B5 3.6 v","6 G5 1|7 B5 1|8 E6 3.6 v"),
 10:("0 G5 3 v|3 E5 1|4 G5 3.6 v",""),11:("0 D6 3 v|3 B5 1|4 D6 3.6 v",""),12:("0 F#6 3 v|3 E6 1|4 D6 3.6 v","0 A5 3 v|3 G5 1|4 F#5 3.6 v"),13:("0 C#6 3 v|3 D6 1|4 E6 3.6 v","0 A5 3 v|3 B5 1|4 C#6 3.6 v"),
 14:(J(u6("Am",0),d6("Am",1),"2 C6 1.9 v|4 B5 1|5 A5 2.8 v"),"4 E5 3.6 v"),15:("",J(t34(0,"A5 C5 F5"),"4 F5 1|5 A5 1|6 C6 1.9 v")),16:(J(t34(0,"E6 G5 C6"),"4 G5 3.6 v"),""),17:("",J(u6("G",0),d6("G",1),u6("G",2),"3 G5 1|4 B5 3.6 v")),
 18:(J(t34(0,"A5 C5 E5"),"4 E6 3.6 v"),"0 C6 7.6 v"),19:("0 A5 7.6 v",J(t3(0,"A5 C5 F5",4),t3(2,"C6 F5 A5",4),"4 F5 3.6 v")),20:(J(u6("B7",0),d6("B7",1),"2 D#6 5.6 v"),"4 A5 3.6 v"),21:("0 D#6 7.6 v",J(u6("B7",0),d6("B7",1),u6("B7",2),"3 A5 1|4 B5 3.6 v")),22:("","2 D#5 1.9 v")}
def swap(i): return (AA[i][7],AA[i][6])
M2.update({i:swap(i) for i in (23,24,25,26)}); M2[25]=("0 C#6 1.4|1.5 A5 1.4|3 E5 2.8 v|6 G5 1.4|7.5 A5 1.4|9 E6 2.8 v","0 E6 1.4|1.5 C#6 1.4|3 A5 2.8 v|6 B5 1.4|7.5 C#6 1.4|9 A5 2.8 v")
M3={0:("6 B5 1.4|9 D6 1.4","7.5 F#5 1.4|10.5 B5 1.4"),1:dents("E5 G5 B5 D6 B5 G5 F#5 E5"),2:dents("D5 G5 B5 D6 B5 A5 G5 D5"),3:dents("F#5 B5 D6 F#6 D6 B5 A5 F#5"),4:("",""),5:("8 B5 3.6 v","6 E5 1|7 G5 .9"),
 6:("0 D5 1|1 G5 1|2 B5 3.6 v","6 A5 1|7 B5 1|8 D6 3.6 v"),7:("6 A5 1|7 F#5 1|8 D5 3.6 v","0 D6 1|1 B5 1|2 F#5 3.6 v"),8:("0 E6 1|1 D6 1|2 B5 3.6 v","6 F#5 1|7 G5 1|8 B5 3.6 v"),9:dents("E6 B5 G5 E5 F#5 G5 B5 E6"),
 10:("0 G5 3 v|3 B5 1|4 E6 3.6 v","0 E5 3 v|3 G5 1|4 C6 3.6 v"),11:("0 D6 3 v|3 C6 1|4 B5 3.6 v","0 B5 3 v|3 A5 1|4 G5 3.6 v"),12:("0 D6 3 v|3 E6 1|4 F#6 3.6 v","0 F#5 3 v|3 B5 1|4 D6 3.6 v"),13:("0 E6 3 v|3 D6 1|4 C#6 3.6 v","0 C#6 3 v|3 B5 1|4 A5 3.6 v"),
 14:("4 C6 3.6 v",J(t34(0,"E5 A4 C5"),"4 E5 3.6 v")),15:(J("0 A5 3.8 v",t34(4,"C6 F5 A5")),"4 A5 3.6 v"),16:("0 C6 3.6 v",J(u6("C",4),d6("C",5),"6 E5 1.9 v")),17:(J(u6("G",0),d6("G",1),"2 B5 1.9 v"),"4 D6 1|5 B5 1|6 G5 1.9 v"),
 18:("0 E6 7.6 v",J(t3(0,"E5 A4 C5",4),t3(2,"A5 C5 E5",4),"4 C6 3.6 v")),19:("0 F6 7.6 v",J(u6("F",0),d6("F",1),u6("F",2),"3 A5 1|4 C6 3.6 v")),20:(J(t34(0,"D#6 F#5 B5"),"4 D#6 3.6 v"),J("0 B4 3.6 v",t34(4,"B5 D#5 F#5"))),21:("0 F#6 7.6 v",J(t3(0,"F#5 A4 D#5",4),t3(2,"B5 D#5 F#5",4),"4 D#6 3.6 v")),
 22:("2 D#6 1.9 v","2 B5 1.9 v"),23:("0 E6 1.4|3 B5 2.8 v|7.5 A5 1.4","1.5 D6 1.4|6 G5 1.4|9 B5 2.8 v"),24:("0 G6 1.4|1.5 F#6 1.4|3 D6 2.8 v|6 E6 1.4|7.5 D6 1.4|9 B5 2.8 v","0 B5 1.4|1.5 A5 1.4|3 F#5 2.8 v|6 G5 1.4|7.5 F#5 1.4|9 D5 2.8 v"),
 25:("0 E6 1.4|1.5 C#6 1.4|3 E6 2.8 v|6 F#6 1.4|7.5 E6 1.4|9 C#6 2.8 v","0 C#6 1.4|1.5 A5 1.4|3 C#6 2.8 v|6 D6 1.4|7.5 C#6 1.4|9 A5 2.8 v"),26:("0 B5 1.4|1.5 E6 1.4|3 G#6 8 v","0 G#5 1.4|1.5 B5 1.4|3 E6 8 v")}
LA=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(AA):
    if gr==LG: G3=[arp(i-10+t) for t in range(3)]; B3=TX[8]
    elif gr==CO: G3=[g]*3; B3=[b]*3
    elif i in (0,1,2,3,25,26): G3=[g]+[roue_calme(d,O3[(i+t)%3]) for t in (1,2)]; B3=[b]*3 if i in (0,26) else [b,"0,0,1.4 1.5,0,1.4 3,0,2.8 6,0,2.8 9,0,2.8","0,0,2.8 3,0,2.8 6,0,1.4 7.5,0,1.4 9,0,2.8"] if i==25 else TX[12]
    else: k={5:0,6:1,7:2,8:0,9:1,23:0,24:1}.get(i,i-14); G3=[g]+[roue_nette(d,k+t) for t in (1,2)]; B3=basse3(n,d)
    LA.append((n,d,gr,nap,G3,B3,((p,so),M2[i],M3[i])))
MR=MOTEUR.split('\n')[1].replace('label:"La roue','label:"🤘 La roue')+'   // v1985'; MC=MOTEUR.split('\n')[2].replace('label:"Le','label:"🤘 Le')+'   // v1986'
def groove(s,nom,ligne,avant='metalBlizzard'):
    s=rep(s,'\nmetalGalop:{label:','\n'+ligne+'\nmetalGalop:{label:'); s=rep(s,'metalSilence %s '%avant,'metalSilence %s %s '%(nom,avant)); return rep(s,'%s:"guitar", '%avant,'%s:"guitar", %s:"guitar", '%(avant,nom))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-djent-poly"; ph,ch,t0=ecrire5(LA,VR,gR); assert t0==268,t0
    OG=texte(ID,"E","E:5","{metrique:3, basses:2, modal:1}",'voix:"guitar", guitare:"electric", phraseSon:"rudess", rythmeDb:9, basseDb:-3, basseHarmoniques:-8, soloDb:-7, phraseDb:9, nappeDb:3','v1985 : réécrite',"Polymétrie en Mi — la roue à trois dents",120,"metalDemi","Le geste : la main garde Fa#, Si et Ré, seul le pouce bouge : Mi, Do, Sol, Fa#. La roue compte trois croches (basse, basse, guitare sèche), la batterie quatre temps. Tape du pied à quatre : ils se retrouvent au changement d'accord. Pour improviser : Mi mineur (Mi Fa# Sol La Si Do Ré), Do# sur La, Fa sur Fa, Ré# sur Si 7. Essaie des groupes de trois notes, puis pose-toi sur une longue.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s=rep(s,'\n"%s":6.5,'%ID,''); s=groove(s,'metalRoue',MR)
    s=re.sub(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=nouveaute(s,ID,"v1985 : Polymétrie en Mi réécrite, la roue à trois dents — trois croches contre quatre temps (Metal)",1985)
    s=rep(s,'>v1984 · 31/12</div>','>v1985 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
