# python3 outils/patch2007.py [base v2006] — v2007 : « La locrien #2 — la maison cachée », basse effacée et réécrite (Jérémy, 01/01, sur la pédale de v2006 : « Non, c'est lourd. J'aurais pas cru que ça donnerai une seule note de basse du début à la fin. Cette fois efface la basse et réecrit là juste »).
# Une ligne qui se chante : sur les temps 1, La Si La Sol | La Si Do Sol, par degrés ou presque, jamais la descente La Sol Fa Mib ; la deuxième note de la mesure est une autre note de l'accord. Do mineur : Do Do Fa Sol, une vraie cadence. Montée : Fa Sol La Si. Des silences, 1,5 dB de moins. Le reste est inchangé.
import sys,importlib; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from patch2005 import *
RE1=[(45,48),(47,43),(45,41),(43,47),(45,48),(47,50),(48,45),(43,47)]
RE2=[(45,43),(43,47),(45,48),(47,43),(45,48),(47,50),(48,41),(43,47)]
MAI=[(48,43),(48,45),(41,45),(43,47),(48,43),(41,45),(43,47),(48,43)]
MON=[(41,45),(43,47),(45,41),(47,43)]
N_=[(45,48),(43,47)]+RE1+RE2+MAI+MON+RE1+[(48,43),(45,45)]; assert len(N_)==40
RY={'x':"0 a x",'L':"0 a 2.8|3 b .8",'D':"0 a 1.8|2 b 1.4",'P':"0 a 1.3|1.5 a .4|2 b 1.4",'R':"0 a .8|1.5 a .4|2 b .4|3 b .8",'E':"0 a .8|1 a .4|1.5 b .4|2 b .8|3 a .4|3.5 b .4",'T':"0 a 3.6",'F':"0 a 3.6|4 a 3"}
#     intro refrain    réponses   la maison  montée refrain    fin
T_=["xL"+"DDDLDDPP"+"PPPRPPPR"+"LDLDLDLD"+"RERE"+"PRPRPRPR"+"T"+"F",
    "TL"+"PRPLPRPR"+"RPRPRPRP"+"DPDPDPDL"+"ERER"+"RPRPREPE"+"T"+"F",
    "TD"+"DPDPDPPR"+"PRRPPRRE"+"LLDDLPDL"+"EERE"+"RERPRERE"+"T"+"F"]
assert all(len(t)==40 for t in T_)
def ligne(i,t):
    a,b=N_[i]; n=LV[i][0]; r=RM3[n]
    return ' '.join("%s,%d,%s"%(x.split()[0],(a if x.split()[1]=='a' else b)-r,x.split()[2]) for x in RY[T_[t][i]].split('|'))
LP=[(n,d,gr,nap,G,[ligne(i,t) for t in range(3)],m) for i,(n,d,gr,nap,G,_,m) in enumerate(LV)]
def frottements():   # une note tenue de la mélodie à une neuvième mineure au-dessus de la basse
    O=[]
    for i,(n,d,gr,nap,G,B_,m) in enumerate(LP):
        for t in range(3):
            bs=[(float(x.split(',')[0]),RM3[n]+int(x.split(',')[1]),x.split(',')[2]) for x in B_[t].split()]
            for w in (0,1):
                for q in P(m[t][w]):
                    if q[2]<.8: continue
                    pc={"C":0,"C#":1,"D":2,"D#":3,"E":4,"F":5,"F#":6,"G":7,"G#":8,"A":9,"A#":10,"B":11}[q[1][:-1]]
                    for o,mm,du in bs:
                        if du!='x' and o<q[0]+q[2]-.05 and o+float(du)>q[0]+.05 and (pc-mm)%12==1: O.append((i,n,t+1,o,mm,q[1]))
    return O
if __name__=='__main__':
    for x in frottements(): print('frotte',x)
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-echmel-locrien-2"; ph,ch,t0=ecrire5(LP,VM3,gM3); assert t0==164,t0; controle(LP,VM3,P,RB=RM3)
    OG=texte(ID,"A","A:melodicMinor:5","{melodique:3, modal:2, voicings:1}",'voix:"guitar", phraseSon:"clarinette", rythmeDb:20, basseDb:-8.1, basseNette:true, basseGrave:-2, basseOct:6, basseCreux:-9, soloDb:-7, phraseDb:2, nappeDb:2','v2007 : la basse réécrite',"La locrien #2 — la maison cachée",72,DE2,"Le geste : la main descend, La, Sol, Fa, Mib, et la basse chante à côté, La, Si, La, Sol. Au milieu, Do mineur : un doigt descend (Si, puis La), et la même forme glisse. Do m6 a les mêmes notes que La m7b5 : seule la basse décide où est la maison. Pour improviser : une seule gamme, La Si Do Ré Mib Fa Sol. Appuie le Si sur La m7b5, et pose-toi sur Do quand la basse y est.",ph,ch)
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]
    s=rep(s,"v2006 : La locrien #2, la maison cachée — clarinette et guitare, la basse reste sur La (Metal)","v2007 : La locrien #2, la maison cachée — clarinette et guitare, la basse chante (Metal)")
    s=rep(s,'>v2006 · 01/01</div>','>v2007 · 01/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok',len(re.search(r'desc:"([^"]*)',OG)[1]))
