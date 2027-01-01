# python3 outils/patch2000.py [base v1999] — v2000 : nouvelle grille « Friedman à Tokyo — le Fa# ne lâche qu'à la fin » (metal-friedman-tokyo ; Jérémy, sur les deux maquettes : « Les deux »).
# ♩ 84, 149 s par tour. Shakuhachi et guitare saturée en notes tirées, koto et taiko écrits dans le riff, gamme hirajoshi (Mi Fa# Sol Si Do). Mêmes quatre accords que Kiko ; le Fa# ne monte au Sol qu'au tout dernier.
# 1er tour = la maquette ; 2e : la guitare ouvre seule sur le koto, le shakuhachi a le thème ; 3e : ils se partagent tout, le Fa# chanté tout en haut dans le pont.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1978 import *
from kiko import *
from controle import controle
s_=lambda x:(x,""); g_=lambda x:("",x); n_=("","")
net=lambda t:'|'.join(' '.join(w for w in x.split() if w not in('t','l')) for x in t.split('|'))
T2=[g_("1 F#5 2.8 v|4 G5 .9 t|5 F#5 2.4 v"),g_("0 C6 .9 t|1 B5 4.5 v"),g_("1 A5 1.9 v|3 G5 .9|4 F#5 3.4 v"),g_("0 D#5 1.9 v|2 F#5 .9|3 B5 4 v")]+[s_(net(x)) for x in TH]
T2+=[g_("0 B5 .9|1 G5 .45|1.5 F#5 .45|2 E5 1.9 v"),g_("0 F#5 1.9 t v"),s_("0 E5 .45|.5 F#5 .45|1 A5 .9|2 C6 1.9 v"),s_("0 B5 .9|1 A5 .9|2 F#5 1.4 v"),g_("0 E6 .9|1 B5 1.9 v"),g_(J(x4(0,"E6 C6 B5 G5 F#5 G5 B5 C6"),"2 B5 1.9 v")),s_("0 C6 .45|.5 E6 .45|1 A5 1.9 v"),s_("0 D#6 .9|1 C6 .45|1.5 B5 1.9 v")]
T2+=[s_(net(g)) for _,_,g in PO[:4]]+[(net(g),p) for _,p,g in PO[4:]]
T2+=[s_("0 E6 1.4 v|1.5 B5 .45|2 C6 .9|3 B5 .9"),g_(J(x4(0,"E5 G5 F#5 B5 G5 C6 B5 E6"),"2 C6 1.9 v")),s_("0 A5 .9|1 C6 1.9 v"),g_(J(x6(0,"B4 D#5 F#5 A5 B5 D#6"),"1 F#6 2.4 v")),g_(J(x4(0,"G5 F#5 E5 B4 E5 F#5 G5 B5 C6 B5 G5 B5"),"3 E6 .9 v")),s_("0 B5 1.9 v|2 F#5 1.4 v"),g_(J(x4(0,"E6 C6 A5 E6 C6 A5 F#6 C6 A5 E6 C6 A5"),"3 C6 .9 v")),s_("0 A5 .9|1 B5 .9|2 D#6 1.9 v")]
T2+=[g_("1 B5 2.4 v|4 C6 .9 t|5 B5 2.4 v")]+[(net(TH[i]),x) for i,x in enumerate(["0 B4 3.7 v","","0 C5 3.7 v","0 D#5 3.4 v","","0 B4 3.7 v","0 E5 3.7 v",""])]+[("0 F#5 1.9 v|2 G5 1.9|4 E5 3.6 v","0 B5 3.7 v|4 B4 3.6 v")]
T3=[s_(IA[0]),g_("1 C6 .9 t|2 B5 .9|3 F#5 3.5 v"),s_("0 C6 1.9|2 B5 .9|3 A5 3.5 v"),g_("0 A5 .9|1 B5 .9|2 D#6 4 v")]+[s_(net(TH[i])) if i//2%2==0 else g_(TH[i]) for i in range(8)]
T3+=[("0 B5 .9|1 E6 .9","2 B5 .45|2.5 G5 .45|3 F#5 .9 v"),("0 C6 .9|1 B5 .9","2 G5 .45 t|2.5 F#5 .45|3 E5 .9 v"),("0 A5 .9|1 C6 .9","2 E6 .45|2.5 C6 .45|3 A5 .9 v"),("0 D#6 1.9 v","2 B5 .45|2.5 A5 .45|3 F#5 .9 v"),("2 E6 1.4 v",J(x4(0,"E5 G5 F#5 G5"),"1 B5 .9 v")),("2 B5 1.4 v",J(x4(0,"G5 B5 C6 B5"),"1 F#5 .9 v")),("0 C6 2.9 v","0 E6 2.9 v"),("0 B5 2.4 v","0 D#6 2.4 v")]
T3+=[(p,g) for _,p,g in PO[4:]]+[("0 D6 3.7 v","0 F#6 3.7 v"),("0 A5 3.7 v","0 F#6 1.9 v|2 D6 1.8 v"),("0 B5 3.7 v","0 F#6 1.9 v|2 E6 1.8 v"),("0 D#6 3.4 v","0 F#6 3.4 v")]
T3+=[g_(J(x4(0,"B5 C6 E6 F#6 E6 C6 B5 G5"),"2 B5 1.9 v")),s_("0 E6 1.9 v"),g_(J(x4(0,"A5 E5 C6 E5 E6 E5 C6 E5"),"2 A5 1.9 v")),s_("0 B5 .9|1 D#6 1.9 v"),("0 G5 1.9 v|2 B5 1.8 v","0 E6 1.9 v|2 F#6 1.8 v"),g_(J(x6(0,"C5 E5 G5 B5 C6 E6"),"1 F#6 1.9 v")),s_("0 C6 .9|1 E6 1.9 v"),g_(J(x4(0,"F#6 D#6 C6 B5 A5 F#5 D#5 F#5 A5 B5 D#6 B5"),"3 F#5 .9 v"))]
C3_=["0 B4 3.7 v","0 E5 1.9 v|2 B4 1.8 v","0 C5 3.7 v","0 D#5 3.4 v","0 G5 3.7 v","0 B4 3.7 v","0 E5 3.7 v","0 F#5 3.4 v"]
T3+=[("1 E6 2.4 v","4 F#5 3.5 v")]+[(C3_[i],TH[i]) if i<4 else (net(TH[i]),C3_[i]) for i in range(8)]+[("0 B5 3.7 v|4 G5 3.6 v","0 F#5 1.9 v|2 G5 1.9 t|4 E6 3.6 v")]
assert len(T2)==len(T3)==len(MA_)==46,(len(T2),len(T3),len(MA_))
LV=[]
for i,(n,d,gr,nap,g,b,p,so) in enumerate(MA_):
    k=lambda r,f=.8:ko(n,f,1,4,r)
    if i<4: G=[g,k(1)+'/'+k(5,.7),k(2)+'/'+k(6,.75)]; B_=[b]*3
    elif i<12: G=[g,X(fk(i+1,.9),tk(0,.8) if i<8 else tk(2,.6)),X(fk(i+2,.9),ko(n,.5,.5,8,i),tk(0,.8) if i<8 else tk(1,.7))]; B_=[b,ba_(n,1),ba_(n,2)]
    elif i<20: G=[g,X(fk(i+2,.9),ko(n,.55,.5,8,i+3)),X(fk(i,.9),tk(0,.5))]; B_=[b,ba_(n,2),ba_(n,0)]
    elif i<28: G=[g,fk(i),fk(i+1)]; B_=[b,dou(ba_(n,(i+1)%2)),dou(ba_(n,2))]
    elif i<36: G=[g,X(fk(i+1,.9),tk(2-i%2)),X(fk(i+2,.9),tk([1,2,2,1][i%4]))]; B_=[b,ba_(n,1),ba_(n,[0,1][i%2])]
    elif i==36: G=[g,k(2,.7)+'/'+k(0,.6),k(5,.7)+'/'+k(3,.6)]; B_=[b]*3
    elif i<45: G=[g,X(fk(i+2),ko(n,.5,.5,8,i+2),tk(0,.7)),X(fk(i),ko(n,.5,.5,8,i+4),tk(1,.8))]; B_=[b,ba_(n,1+(i+1)%2),ba_(n,2-(i//2)%2) if ba_(n,2-(i//2)%2)!=b else ba_(n,0)]
    else: G=[g]*3; B_=[b]*3
    LV.append((n,d,gr,nap,G,B_,((p,so),T2[i],T3[i])))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-friedman-tokyo"; ph,ch,t0=ecrire5(LV,VK,gK); assert t0==208,t0
    OG=texte(ID,"E","E:5","{voicings:2, immobile:2, modal:1}",'voix:"guitar", phraseSon:"shakuhachi", soloGuitare:"electric", rythmeDb:19, basseDb:-6, basseHarmoniques:-8, soloDb:-7.5, phraseDb:0, nappeDb:2, taikoGain:0.95, kotoDb:5.5','v2000 : nouvelle',"Friedman à Tokyo — le Fa# ne lâche qu'à la fin",84,DEM,"Le geste : le Fa# reste corde de Si, case 7, la main glisse autour ; au tout dernier accord il monte d'une case, sur le Sol. Pour improviser : cinq notes seulement, Mi Fa# Sol Si Do (hirajoshi) ; La sur La m13, Ré# sur Si 7. Joue peu. Tire le Si jusqu'au Do et le Fa# jusqu'au Sol, lentement, comme une voix, et laisse le shakuhachi respirer.",ph,ch)
    i=s.index('{id:"metal-megadeth-kiko"'); s=s[:i]+OG+',\n'+s[i:]
    s=nouveaute(s,ID,"v2000 : nouvelle grille, Friedman à Tokyo — guitare en notes tirées, shakuhachi, koto et taiko (Metal)",2000)
    s=rep(s,'>v1999 · 01/01</div>','>v2000 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1])); controle(LV,VK,P); print(OG[:500])
