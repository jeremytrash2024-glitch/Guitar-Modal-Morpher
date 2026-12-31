# python3 outils/patch1989.py [base v1988] — v1989 : « Djent locrien — le triton qui danse », Solo moins fort et bien moins présent (Jérémy : « Solo trop fort, trop présent et vite pompant »).
# Mesuré sur la v1988 : guitare 57 à 67 % du temps, 60 à 126 notes rapides par tour, guitare et synthé ensemble 36 à 45 %, silence 12 à 23 %. Dans « La basse mène la danse » (préférée) : silence 35 à 37 %.
# Maintenant : une voix à la fois, le refrain respire (tenue puis silence), deux passages rapides par tour, à deux seulement à la fin ; Solo −3 dB, synthé −2 dB. Accords, basse, guitare en coups secs et batterie inchangés.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch1988 import *
H=["0 A5 1|1 F5 .5|1.5 G5 .5|2 A5 3.4 v","0 A#5 1|1 F5 .5|1.5 A5 .5|2 A#5 1.9 v|4 D6 1.5 v|5.5 C6 .5|6 A#5 1.4 v","0 C6 1|1 A5 .5|1.5 A#5 .5|2 C6 3.4 v","0 E6 1|1 D6 .5|1.5 C6 .5|2 G5 1.9 v|4 C6 1|5 D6 1|6 E6 1.4 v"]
B2="0 A5 1|1 F5 .5|1.5 G5 .5|2 A5 3.4 v"; B3_="0 G5 1|1 F5 .5|1.5 E5 .5|2 E5 1.9 v|4 E5 1|5 F5 1|6 G5 1.4 v"
s_=lambda x:(x,""); g_=lambda x:("",x)
L1={2:s_("4 C6 1.5 v|5.5 A#5 .5|6 A5 1.9 v"),3:s_("4 C6 1|5 D6 1|6 E6 1.8 v"),7:s_("2 A5 .5|2.5 A#5 .5|3 C6 1.4 v|4.5 A#5 .5|5 A5 1.9 v"),9:g_("4 C6 1|5 A#5 .5|5.5 A5 .5|6 F5 1.6 v"),10:g_(H[0]),11:g_(H[1]),12:g_(H[2]),13:g_(H[3]),
 14:g_("0 D6 1|1 A#5 .5|1.5 C6 .5|2 D6 3.4 v"),15:s_("2 E5 1|3 G5 1|4 C6 2.6 v"),16:g_(J(v6("F",0),w6("F",1),"2 A5 3.4 v")),17:s_("0 D6 3.4 v"),18:g_(J("0 A#5 1.5 v|1.5 A5 .5|2 G5 1.4 v",t3(4,"A#5 E5 G5",4),"6 A#5 1.8 v")),
 20:s_(H[0]),21:s_(H[1]),22:(H[2],B2),23:(H[3],B3_),24:g_("0 A#5 1|1 A5 .5|1.5 G5 .5|2 E5 3.4 v"),25:("0 F5 1|1 A5 1|2 C6 5 v","2 A5 5 v")}
L2={0:s_("5.5 F5 .5|6 A5 1.9 v"),2:g_("4 A5 1.5 v|5.5 G5 .5|6 F5 1.9 v"),5:s_("3 A#5 .5|3.5 A5 .5|4 G5 2.4 v"),6:g_("0 E5 .7|.75 E5 .7|1.5 A#5 2 v"),8:g_("0 E5 .7|.75 E5 .7|1.5 D6 1.4 v|3 C6 .5|3.5 A#5 .5|4 A5 2 v"),9:s_("4 E6 1|5 D6 1|6 C6 1.6 v"),10:s_(H[0]),11:s_(H[1]),12:s_(H[2]),13:s_(H[3]),
 14:s_(J(v6("Gm",0),w6("Gm",1),"2 A#5 3.4 v")),15:g_("2 E5 1|3 G5 1|4 C6 2.6 v"),16:s_("0 A5 1|1 C6 1|2 F6 3.4 v"),17:g_(J("0 A#5 1|1 A5 .5|1.5 F5 .5|2 D5 1.4 v",v6("Bb",4),w6("Bb",5),"6 D5 1.6 v")),18:s_("4 G5 2.6 v"),19:s_("2 A#5 1.8 v"),
 20:g_(H[0]),21:g_(H[1]),22:(B2,H[2]),23:(B3_,H[3]),24:("0 G5 3.4 v","4 G5 1.5 v|5.5 F5 .5|6 E5 1.6 v"),25:("0 C6 6.5 v","0 F5 1|1 A5 1|2 F6 5 v")}
L3={1:s_("4 D6 1.5 v|5.5 C6 .5|6 A#5 1.6 v"),3:g_("4 C5 1|5 D5 1|6 E5 1.6 v"),5:s_("0 E5 .5|.75 E5 .5|1.5 A#5 .45|2 A5 .45|2.5 G5 .9"),6:("0 G5 .5|.5 A5 .5|1 A#5 .9 v","4 G5 .5|4.5 F5 .5|5 E5 .9 v"),7:("0 A5 .5|.5 A#5 .5|1 C6 .9 v","4 A5 .5|4.5 G5 .5|5 F5 .9 v"),8:("0 E6 .5|.5 D6 .4|4 D6 .5|4.5 A#5 .4","2 A#5 .5|2.5 A5 .4|6 A5 .5|6.5 G5 .4"),9:("0 F6 .5|.5 C6 .4|4 C6 2.6 v","1 C6 .5|1.5 F5 .4"),
 10:s_(H[0]),11:g_(H[1]),12:s_(H[2]),13:g_(H[3]),14:g_(J(v6("Gm",0),w6("Gm",1),"2 A#5 3.4 v")),15:s_("4 E6 2.6 v"),16:g_("4 C6 1|5 A5 1|6 F5 1.6 v"),17:s_("0 D6 3.4 v"),18:g_(J(t3(0,"G5 A#4 E5",4),t3(2,"A#5 E5 G5",4),"4 D6 1|5 C6 1|6 A#5 1.6 v")),19:s_("2 E6 1.8 v"),
 20:g_(H[0]),21:s_(H[1]),22:(H[2],B2),23:(H[3],B3_),24:("6 D6 1.6 v","0 A#5 1|1 A5 .5|1.5 G5 .5|2 E5 2.6 v"),25:("0 E6 1|1 C6 1|2 F6 5 v","2 A5 5 v")}
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-djent-locrien"; N_=("","")
    M=[x[:6]+((L1.get(i,N_),L2.get(i,N_),L3.get(i,N_)),) for i,x in enumerate(LT)]; ph,ch,t0=ecrire5(M,VT,gL); assert t0==204
    ch=[re.sub(r'voicing:"[^"]*"','voicing:"%s"'%VT[LT[i][7]],c,count=1) for i,c in enumerate(ch)]
    i=s.index('{id:"%s"'%ID); k=fin_grille(s,i); g=s[i:k]; g=g[:g.index('\nphrase:')]+'\nphrase:%s,\nphrase2:%s,\nphrase3:%s,\nchords:[%s]}'%(j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
    g=rep(g,'soloDb:-7,','soloDb:-10,'); g=rep(g,'phraseDb:9,','phraseDb:7,'); g=rep(g,'/* v1988 : réécrite */','/* v1988 : réécrite ; v1989 : Solo moins fort, une voix à la fois, des silences */'); s=s[:i]+g+s[k:]
    s=rep(s,'>v1988 · 31/12</div>','>v1989 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
