# python3 outils/patch1986.py [base v1985] — v1986 : nouvelle grille Metal lente « L'horloge et le cœur » (l'autre maquette de la Polymétrie ; Jérémy : « Les deux »).
# ♩ 84, Mi mineur, 117 s par tour. Le Mi de la corde de Si (case 5) fait tic toutes les trois doubles croches ; basse et grosse caisse battent comme un cœur, à quatre temps. Sur Si 7 l'horloge glisse sur Ré# ; l'orage ; le cœur seul ; à la fin les deux battent ensemble, en Mi majeur.
# 1er tour = la maquette, le violon parle ; 2e : la guitare mène, le violon répond ; 3e : ils se passent les tics, et dans la dispute l'horloge se dérègle (cinq doubles croches au lieu de trois).
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1985 import *
H2={0:("","6 E5 5.6 v"),1:("6 G5 5.6 v",""),2:("","3 C5 1|4 E5 1|5 A5 2.6 v|8 C6 1|9 B5 2.8 v"),3:("1 D6 1|2 B5 1|3 G5 2.6 v|7 A5 1|8 D6 3.6 v",""),4:("4 C6 .5|4.5 A5 .5|5 F5 2.6 v","0 A5 1|1 C6 .5|1.5 E6 2 v"),5:("0 E6 1|1 D6 .5|1.5 C6 1.4 v|6 G5 .5|6.5 E6 1.4 v","3 E5 .5|3.5 G5 .5|4 C6 1.4 v"),
 6:("2 D6 .5|2.5 C6 1.4 v|6 B5 .5|6.5 A5 1.4 v","0 E6 .5|.5 C6 1.4 v|4 A5 .5|4.5 E5 1.4 v"),7:("4 F#5 1|5 A5 1|6 D#6 1.8 v","0 D#6 1|1 B5 1|2 A5 1|3 F#5 4.6 v"),
 8:("0 G5 3.6 v",J(t9(0,"B5 E5 G5",6),"2 B5 1.9 v")),9:("0 E6 1|1 D6 1|2 C6 1.8 v",J(t9(0,"G5 C5 E5",6),"2 G5 1.9 v")),10:("",J(uh("Am",0),dh("Am",1),uh("Am",2),"3 A5 .9 v")),11:("0 F#6 3.6 v",J(t9(0,"D#6 F#5 B5",6),"2 B5 1.9 v")),
 12:("0 C6 3.6 v",J(uh("Am",0),"1 E5 1|2 A5 1.9 v")),13:("0 C6 1|1 E6 1|2 F6 1.8 v",J(t9(0,"C6 F5 A5",6),"2 C6 1.9 v")),14:("0 G6 3.6 v",J(uh("C#o",0),dh("C#o",1),"2 E5 1.9 v")),15:("0 D#6 3.6 v",J(t9(0,"F#5 B4 D#5",3),t9(1,"B5 D#5 F#5",3),uh("B7",2),"3 F#5 .9 v")),
 16:("","4 B4 3.6 v"),17:("0 B5 3 v|3 A5 1|4 G#5 3.6 v","0 G#5 3 v|3 F#5 1|4 E5 3.6 v"),18:("0 A5 3 v|3 G#5 1|4 E5 3.6 v","0 C#6 3 v|3 B5 1|4 A5 3.6 v"),19:("0 G5 3 v|3 A5 1|4 C6 3.6 v","0 E5 3 v|3 F#5 1|4 E6 3.6 v"),20:("0 F#6 3 v|3 E6 1|4 D6 3.6 v","0 D6 3 v|3 B5 1|4 A5 3.6 v"),21:("0 G#5 1|1 B5 1|2 E6 6 v","0 E5 1|1 G#5 1|2 B5 6 v")}
H3={0:("5.25 E5 .7|6 F#5 .7|6.75 G5 .7|7.5 B5 4 v",""),1:("","5.25 E5 .7|6 G5 .7|6.75 C6 .7|7.5 B5 4 v"),2:("3 A5 .7|4.5 C6 .7|6 E6 5.6 v","3.75 B5 .7|5.25 D6 .7|6 C6 5.6 v"),3:("3 D6 .7|4.5 B5 .7|6 G5 5.6 v","3.75 C6 .7|5.25 A5 .7|6 B4 5.6 v"),
 4:("0 C6 1.2|2.5 E6 1.2|5 A5 2.6 v","1.25 A5 1.2|3.75 C6 1.2|6.25 F5 1.6"),5:("0 G5 1.2|2.5 E6 1.2|5 C6 2.6 v","1.25 C6 1.2|3.75 G5 1.2|6.25 E5 1.6"),6:("0 E6 1.2|2.5 A5 1.2|5 C6 2.6 v","1.25 C6 1.2|3.75 B5 1.2|6.25 A5 1.6"),7:("0 B5 1.2|2.5 F#5 1.2|5 D#6 2.6 v","1.25 A5 1.2|3.75 D#5 1.2|6.25 B5 1.6"),
 8:("0 E6 3.6 v",J(uh("Em",0),dh("Em",1),uh("Em",2),"3 G5 .9 v")),9:("0 G5 3.6 v",J(t9(0,"E6 G5 C6",3),t9(1,"G5 C5 E5",3),"2 C6 1.9 v")),10:("0 A5 1|1 C6 1|2 E6 1.8 v",J(t9(0,"C6 E5 A5",6),"2 C6 1.9 v")),11:("0 B5 3.6 v",J(uh("B7",0),"1 D#6 2.8 v")),
 12:("0 A5 3.6 v",J(t9(0,"E5 A4 C5",3),t9(1,"A5 C5 E5",3),t9(2,"C6 E5 A5",3),"3 E6 .9 v")),13:("0 C6 3.6 v",J(uh("F",0),dh("F",1),uh("F",2),"3 C6 .9 v")),14:("0 B5 1|1 C#6 1|2 E6 1.8 v",J(t9(0,"G5 C#5 E5",9),"3 G5 .9 v")),15:("0 F#6 1.8 v|2 D#6 1.8 v",J(uh("B7",0),dh("B7",1),"2 B5 1.9 v")),
 16:("4 E5 3.6 v","4 B4 3.6 v"),17:("0 E6 3 v|3 D#6 1|4 B5 3.6 v","0 G#5 3 v|3 B5 1|4 G#5 3.6 v"),18:("0 C#6 3 v|3 D#6 1|4 E6 3.6 v","0 A5 3 v|3 B5 1|4 C#6 3.6 v"),19:("0 E6 3 v|3 F#6 1|4 G6 3.6 v","0 C6 3 v|3 D6 1|4 E6 3.6 v"),20:("0 F#6 7.6 v","0 D6 3 v|3 B5 1|4 A5 3.6 v"),21:("0 G#6 8 v","0 B5 1|1 C#6 1|2 E6 6 v")}
def tic2(d,n,pas=.75,o=(0,1),f=1.15):   # le corps de l'accord : une note sur le 1, l'autre sur le 3
    k=2 if n=="Em" else 3; ev=[]
    for b in range(0,d,4): ev+=[(b+0.0,'n%g@%d*1.1'%(3.6,o[0])),(b+2.0,'n%g@%d*.9'%(1.8,o[1]))]
    t=0
    while t<d-1e-6: ev.append((t,'n.42@%d*%g'%(k,f))); t=round(t+pas,3)
    return grille((d,sorted(ev)))
def coeurs(d,o):
    v=coeur(d,o); w=' '.join('%g,0,.38 %g,0,.9 %g,%s,.9'%(b,b+.5,b+2.5,o if b==d-4 else 0) for b in range(0,d,4)); x=' '.join('%g,0,.38 %g,0,.9 %g,0,.38 %g,0,.4 %g,%s,.4'%(b,b+.5,b+2,b+2.5,b+3.5,o if b==d-4 else 0) for b in range(0,d,4))
    return [v,w,x]
LH=[]; L_="0,0,3.8 4,0,3.8 8,0,3.8"
for i,(n,d,gr,nap,g,b,p,so) in enumerate(BB_):
    o=-5 if n=="Dsus2" else 7
    if i==0: G3=[g,g.replace('*1.3','*1.2'),tic(12,"Em",corps=0,f=1.35)]; B3=[b]*3
    elif i==1: G3=[g,tic2(12,n),tic2(12,n,o=(1,2))]; B3=[L_,"0,0,5.8 6,0,1.8 8,0,3.8","0,0,3.8 4,0,1.8 6,0,1.8 8,0,3.8"]
    elif i in (2,3): G3=[g,tic2(d,n),tic2(d,n,o=(1,2))]; B3=coeurs(d,o)
    elif i<8: G3=[g,tic2(d,n),tic2(d,n,pas=1.25,f=1.3)]; B3=coeurs(d,o)   # 3e tour : l'horloge se dérègle
    elif i<16: G3=[N3[(i+t)%2 if t==0 else (i+t)%3] for t in range(3)]; B3=P4
    elif i==16: G3=[g]*3; B3=[coeur(8),"0,0,.38 .5,0,.9 4,0,.38 4.5,0,.9",coeur(8)]
    elif i<21: G3=[g,tic2(d,n,pas=1),tic2(d,n,pas=1,o=(1,2))]; B3=coeurs(d,o)
    else: G3=[g]*3; B3=[b]*3
    LH.append((n,d,gr,nap,G3,B3,((p,so),H2[i],H3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-horloge-coeur"; assert '"%s"'%ID not in s; ph,ch,t0=ecrire5(LH,VH,gH); assert t0==164,t0
    OG=texte(ID,"E","E:5","{metrique:3, immobile:3, voicings:1}",'voix:"guitar", guitare:"electric", phraseSon:"violon", rythmeDb:11.5, basseDb:-3.5, basseHarmoniques:-8, soloDb:-7.5, phraseDb:8, nappeDb:3','v1986',"L'horloge et le cœur — polymétrie en Mi",84,"metalDemi","Le geste : le même Mi, corde de Si case 5, fait tic-tac toutes les trois doubles croches ; tes doigts changent d'accord autour de lui. Sur Si 7, l'horloge glisse d'une case, sur Ré#. La basse, elle, bat comme un cœur, à quatre temps. Pour improviser : Mi mineur (Mi Fa# Sol La Si Do Ré), Ré# sur Si 7, Mi majeur à la fin. Joue avec le cœur, ou avec l'horloge : choisis, puis change.",ph,ch)
    i=s.index('{id:"metal-djent-poly"'); k=fin_grille(s,i); assert s[k] in ',\n]',s[k:k+5]; s=s[:k]+',\n'+OG+s[k:]
    s=groove(s,'metalCoeur',MC,'metalRoue'); s=nouveaute(s,ID,"v1986 : nouvelle grille, L'horloge et le cœur — un Mi qui fait tic-tac sur un battement de cœur (Metal lent, violon)",1986)
    s=rep(s,'>v1985 · 31/12</div>','>v1986 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
