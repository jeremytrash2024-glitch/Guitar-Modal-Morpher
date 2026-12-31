# python3 outils/patch1990.py [base v1989] — v1990 : « Grieg en galop — le roi de la montagne » réécrite (Jérémy, sur la maquette : « Très bien » ; violon choisi par lui).
# Accords et doigtés gardés. 91 s par tour, ♩ 84 → 179, un cran à chaque accord. 1er tour = la maquette ; 2e : le violon commence seul dans le grave, la basse prend le thème ensuite, puis la guitare ; 3e : le thème se promène d'un instrument à l'autre dès le début, revient fort à la basse au milieu, et les échanges durent deux temps.
# Moteur : 4e valeur d'une note de basse = sa force.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from grieg import *
n_=("",""); s_=lambda x:(x,""); g_=lambda x:("",x); F4="0 F#4 3.8 v"; F5_="0 F#5 3.8 v"
def bouts(N,t0,o=0): return '|'.join('%g %s .44'%(t0+i*.5,nt(x,o)) for i,x in enumerate(N.split()))
T2=[s_(J(a1(-1),a2(-1),a3(-1))),s_(dd(-1)),s_(gg(0)),s_(ee(-1)),s_(J(f1(-1),f2(-1))),
 n_,n_,g_(F4),g_(F4),g_("0 G4 7.6 v"),
 g_(J(a1(0),a2(0),a3(0))),g_(dd(0)),s_(F5_),s_(F5_),g_(J(f1(-1),f2(-1))),
 (a2(0),J(a1(0),a3(0))),s_(dd(0)),g_(gg(0)),s_(J(v6("Em",0),w6("Em",1),"2 B5 1.8 v")),("4 G5 3.6 v",J(t3(0,"F#5 A#4 C#5",4),"2 F#5 1.9 v")),
 (J(a1(0),a2(0)),J(a1(1),a2(1),a3(0))),g_(dd(0)),s_(J(v6("G",0),w6("G",1),"2 F#5 1.8 v")),g_("0 F#6 3.8 v"),(J("0 F#5 3.6 v",v6("F#",4),w6("F#",5),"6 A#5 1.8 v"),J(f1(0),"4 G5 3.6 v")),
 ("0 B5 .4","0 D5 .4"),("0 B5 .4","0 D5 .4"),s_(a1(-1).rsplit('|',1)[0]),("0 A#5 .4","0 C#5 .4"),("0 D6 6.5 v","0 B5 6.5 v")]
T3=[s_(a3(-1)),g_(dd(-1)),n_,s_(ee(-1)),n_,
 (J(a1(0),a3(0)),a2(-1)),g_(dd(-1)),s_(F5_),n_,g_(f1(-1)),
 s_("8 F#5 3.6 v"),n_,s_(F5_),g_(F5_),s_("0 G5 3.6 v|4 C#6 3.6 v"),
 (J(bouts("B4 C#5 D5 E5",0),tri("F5 C#5 F5",4),bouts("B4 C#5 D5 E5",8)),J("2 F#5 .44|2.5 D5 .44|3 F#5 .9 v",tri("E5 C5 E5",6),bouts("F#5 D5 F#5 B5",10))),(bouts("A5 F#5 D5 F#5",0),"2 A5 1.8 v"),s_(gg(1)),g_(J(t3(0,"G5 B4 E5",4),"2 B5 1.8 v")),("0 A#5 3.6 v",J(v6("F#",4),w6("F#",5),"6 A#5 1.8 v")),
 (J(a1(1),a2(1),a3(0)),J(a1(0),a2(0),a3(-1))),(dd(0),dd(-1)),("0 B5 3.8 v",J(t3(0,"D5 G4 B4",4),"2 D6 1.8 v")),s_(ee(0)),(J(f1(0),"4 G6 3.6 v"),J("0 C#5 3.6 v",t3(4,"A#5 C#5 F#5",4),"6 A#5 1.8 v")),
 ("0 D6 .4","0 B5 .4"),("0 D6 .4","0 B5 .4"),n_,("0 C#6 .4","0 A#5 .4"),("0 B5 1|1 D6 1|2 F#6 4.5 v","0 B4 1|1 F#5 1|2 B5 4.5 v")]
gal3="0,0,.3 .75,0,.2 1,0,.4 2,0,.3 2.75,0,.2 3,0,.2 3.5,0,.2"; gal4="0,0,.4 .5,0,.2 .75,0,.2 1.5,0,.4 2.5,0,.2 2.75,0,.2 3,0,.4"; b3b="0,0,.4 2,0,.3 2.5,0,.4 3.5,0,.3"; b3c="0,0,.3 .5,0,.4 2,0,.4 3.5,0,.3"; b2b="0,0,.4 2,0,.3 3,0,.3"
def vide(d): return ' '.join('%d,0,x'%t for t in range(0,d,4))
PQ=["1k.2@1*1 3k.2@1*1","1k.2@1*1 3k.4@0*1.1","1k.2@0*1.1 3.5k.17@1*.9"]
LG_=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(MG):
    k,q_=divmod(i,5); x=MG[i]
    if k==0:
        G3=[g]*3; ln=B1[q_]; B3=[b,rep4("0,0,.4,.12 2,0,.4,.1",d),{0:' '.join(y for y in force(ln,.09).split() if float(y.split(',')[0])<8)+' 8,0,x',2:force(ln,.15),4:force(ln,.28)}.get(q_,vide(d))]
    elif k==1: G3=[g,gt(PQ,d,q_),gt(PQ,d,q_+1)]; B3=[b,force(B1[q_],.5),rep4(b2b,d)]
    elif k==2: G3=[g,gt(P2,d,q_+1),gt(PQ,d,q_)]; B3=[b,rep4(b3b,d),force(B1[q_],1.1)]
    elif k in (3,4): PP=P3 if k==3 else P4_; G3=[g,gt(PP,d,q_+1),gt(PP[::-1]+PP[:1],d,q_)]; B3=[b,rep4(gal3,d),rep4(gal4,d)]
    else: G3=[g]*3; B3=[b,b,force(B1[0],.3).split(' 4,')[0] if q_==2 else b]
    LG_.append((n,d,gr,nap,G3,B3,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-grieg-roi"; ph,ch,t0=ecrire5(LG_,VG,gG); assert t0==184,t0; ch=avec(ch)
    OG=texte(ID,"B","B:5","{basses:2, metrique:1}",'voix:"guitar", guitare:"electric", phraseSon:"violon", rythmeDb:13, basseDb:-1.5, basseHarmoniques:-8, soloDb:-9, phraseDb:10, nappeDb:3','v1990 : réécrite',"Grieg en galop — le roi de la montagne",112,"metalGalop","Le geste : le Fa# reste en haut, Mi aiguë case 2, et ne monte au Sol que sur Fa# 7♭9. Le thème de Grieg part de la basse seule, tout bas, passe de main en main et accélère à chaque accord. Pour improviser : Si mineur (Si Do# Ré Mi Fa# Sol La), La# sur Fa# 7♭9. Le Fa et le Do du thème sont hors gamme, c'est son air sournois : passe dessus, ne t'y pose pas. Commence tout petit, garde de la place pour la fin.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]; s,k=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); print('volumes auto retirés :',k); s=re.sub(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s); s=moteur(s)
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=nouveaute(s,ID,"v1990 : Grieg en galop réécrit — le thème part de la basse seule et accélère jusqu'au bout, violon et guitare (Metal)",1990)
    s=rep(s,'>v1989 · 31/12</div>','>v1990 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
