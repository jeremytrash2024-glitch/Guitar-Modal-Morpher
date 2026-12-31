# python3 outils/maquettes/baroque.py <base> <sortie> <opts> — maquette « Malmsteen — le diminué qui grimpe sur le Mi » (31/12 ; Jérémy : violon et clavecin, « Baroque and roll »). Mélodies à nous, pas de citation.
# Le clavecin tient l'accompagnement, violon et guitare saturée se partagent deux thèmes ; à la fin les deux thèmes se jouent ensemble. Le geste gardé : une seule forme de diminué, cases 3, 6, 9, 12, sur le Mi à vide. Ajout : un cercle de quintes au milieu.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from grieg import *
VB_={"Am":"x-0-7-5-5-5","Dm/F":"x-8-7-7-6-x","E7":"0-x-6-7-5-x","Fdim7/E":"0-x-3-4-3-4","G#dim7/E":"0-x-6-7-6-7","Bdim7/E":"0-x-9-10-9-10","Ddim7/E":"0-x-12-13-12-13","Dm":"x-5-7-7-6-x","G":"3-x-5-4-3-x","C":"x-3-5-5-5-x","F":"x-8-7-5-6-x","Bm7b5":"7-x-7-7-6-x","Am^":"5-x-7-5-5-x"}
KA="A:harmonicMinor:0"; gB_=lambda n: "E:harmonicMinor:4" if n=="E7" or "dim" in n else "A:5" if n.rstrip('^') in("G","C","F","Bm7b5") else KA
def cv(o,pas=.5,d=None,f=1): return ' '.join('%gv%g@%d*%g'%(i*pas,d or pas*1.6,x,f*(1.15 if i%int(1/pas)==0 else .9)) for i,x in enumerate(o))
K1=cv([0,2,3,2,1,2,3,2],d=1.1); K2=cv([0,3,2,3,1,3,2,3],d=1.1); K3=cv([0,1,2,3,2,1,2,3,0,1,2,3,2,1,2,1],.25,.4,.9); K4=cv([0,2,1,3,2,3,1,2,0,2,1,3,2,3,1,2],.25,.4,.8)
def DD(a,t): return serie(t,a,6)
def coup(t,d=.25,f=1): return ' '.join('%gv%g@%d*%g'%(t,d,x,f) for x in range(4))
KR=".5v.3@2*.9 .5v.3@3*.9 1.5v.3@1*.9 1.5v.3@2*.9 2.5v.3@2*.9 2.5v.3@3*.9 3.5v.3@1*.9 3.5v.3@2*.9"
MB="metalBaroque"
def tri_(a,b): return ' '.join(sorted((a+' '+b).split(),key=lambda x:float(re.match(r'[\d.]+',x)[0])))
# Le rythme (Jérémy, sur les coups secs : « c'est quoi ? Du funk ? C'est vraiment bizarre ») : guitare folk en arpèges réguliers, comme il l'avait demandé pour Malmsteen, basse continue en croches, batterie droite.
def fo(o,f=1): return ' '.join('%gf%g@%d*%g'%(i*.5,1.6 if i%4==0 else 1.1,x,round(f*(1.15 if i%4==0 else .9),2)) for i,x in enumerate(o))
FO=[fo([0,2,1,3,2,3,1,2]),fo([0,1,2,3,2,1,2,3]),fo([0,3,2,3,1,3,2,3])]; FD=[fo([0,2,1,3,2,3,1,2],.7),fo([0,1,2,3,2,1,2,3],.7)]
def coupf(t=0,d=.5,f=1.3): return ' '.join('%gf%g@%d*%g'%(t+x*.01,d,x,f) for x in range(4))
LEAD={"Am":[(-1,-5),(3,2)],"Am^":[(-1,-5),(3,2)],"Dm/F":[(4,0),(9,4)],"E7":[(4,7),(7,4)],"Dm":[(-2,-3)]*2,"G":[(2,4)]*2,"C":[(-3,-5)]*2,"F":[(2,4)]*2,"Bm7b5":[(-4,-6)]*2}
def ba(n,k=0): a,b=LEAD[n][k%2]; return ' '.join('%g,0,.42'%(i*.5) for i in range(6))+' 3,%d,.42 3.5,%d,.42'%(a,b)   # croches sur la fondamentale, puis deux pas vers l'accord suivant
def noires(n,k=0): a,b=LEAD[n][k%2]; return "0,0,.9 1,0,.9 2,%d,.9 3,%d,.9"%(a,b)
def plus4(x): return ' '.join('%g,%s'%(float(y.split(',')[0])+4,y.split(',',1)[1]) for y in x.split())
I1={"Am":"0 E5 1.4 v|1.5 F5 .5|2 E5 .9|3 C5 .9","Dm/F":"0 D5 1.4 v|1.5 E5 .5|2 F5 1.8 v","E7":"0 D5 1.4 v|1.5 C5 .5|2 B4 .9|3 G#4 .9","fin":"0 C5 .9|1 B4 .9|2 A4 1.8 v"}
I2={"Am":"0 A5 1.4 v|1.5 B5 .5|2 C6 .9|3 A5 .9","Dm/F":"0 D6 1.4 v|1.5 C6 .5|2 A5 1.8 v","E7":"0 B5 1.4 v|1.5 A5 .5|2 G#5 .9|3 E5 .9","fin":"0 A5 .9|1 G#5 .9|2 A5 1.8 v"}
QU=[("Am","Am"),("Dm/F","Dm/F"),("E7","E7"),("Am","fin")]
x6=lambda t,a: serie(t,a,6)    # douze notes par seconde
x4=lambda t,a: serie(t,a,4)    # doubles croches
# chaque trait a sa figure (Jérémy : « Sweeps trop répétitifs »)
RUN="A5 G#5 F5 E5 F5 E5 D5 C5 D5 C5 B4 A4"; RUN2="E6 D6 C6 B5 C6 B5 A5 G#5 A5 G#5 F5 E5"
BQ=[("Am",8,S_,-60,K1+'/'+K2,"0,0,x 4,0,x","",""),("Dm/F",8,S_,-60,K1+'/'+K2,"0,0,3.8 4,0,3.6","4 F5 3.6 v",""),("E7",8,S_,-4,K1+'/'+K2,"0,0,3.8 4,0,3.6","0 D5 3 v|3 C5 1|4 B4 1.9|6 G#4 1.8 v",""),("Am",8,S_,-2,K1+'/'+K2,"0,0,3.8 4,0,3.6","0 C5 1.9|2 B4 1.9|4 A4 3.6 v","")]
PE=lambda f:' '.join('%g,0,.35,%g'%(i*.5,f) for i in range(8))
BQ+=[(n,4,g,-2+i,K3,PE((.15,.25,.4,.65)[i]),"0 %s 3.8 v"%h,x6(2,"D4 F4 G#4 B4 D5 F5 G#5 B5 D6 B5 G#5 F5") if i==3 else "") for i,(n,h,g) in enumerate((("Fdim7/E","F5",S_),("G#dim7/E","G#5",S_),("Bdim7/E","B5",TI),("Ddim7/E","D6",MB)))]
BQ+=[(n,4,MB,1,FO[i%3],ba(n,i),"",I1[k]) for i,(n,k) in enumerate(QU)]
BQ+=[("Am^",4,MB,1,FO[1],ba("Am^",0),"",""),("Am^",4,MB,1,FO[2],ba("Am^",1),"",J("0 E6 .9 v",x6(1,RUN2),"3 E5 .9 v"))]
BQ+=[(n,4,MB,1,FO[(i+1)%3],ba(n,i+1),I2[k],"") for i,(n,k) in enumerate(QU)]
CE=[("Dm","",J("0 F5 1|1 E5 .5|1.5 D5 .5",x6(2,"F4 A4 D5 F5 A5 D6"),"3 A5 .9 v")),("G","0 B5 1|1 A5 .5|1.5 G5 .5|2 D6 1.8 v",""),("C","","0 E5 1|1 D5 .5|1.5 C5 .5|2 G5 .24|2.25 F5 .24|2.5 E5 .24|2.75 D5 .24|3 E5 .9 v"),("F","0 A5 1|1 G5 .5|1.5 F5 .5|2 C6 1.8 v",""),("Bm7b5","","0 D5 1|1 C5 .5|1.5 B4 .5|2 F5 1.8 v"),("E7","0 G#5 1|1 F5 .5|1.5 E5 .5|2 B5 1.8 v","")]
BQ+=[(n,4,DE2,3,K4,noires(n),p,g) for n,p,g in CE]+[("Am^",8,DE2,3,K4+'/'+K1,noires("Am^")+' '+plus4(noires("Am^",1)),"4 A5 1|5 B5 1|6 C6 1.8 v","0 C6 1|1 B5 .5|1.5 A5 .5|2 E5 1.9 v")]
DU_=[("Dm","",J("0 D6 1.4 v",x6(1.5,"D6 A5 F5 D5 A4 F4"),"2.5 D5 1.4 v")),                    # un balayage qui tombe, parti en l'air
 ("G",J(x4(0,"D5 G5 D5 A5 D5 B5 D5 C6"),"2 D6 1.8 v"),""),                                       # bariolage : une note fixe, l'autre monte
 ("C","",J(x4(0,"E6 G5 D6 G5 C6 G5 B5 G5"),x6(2,"E4 G4 C5 E5 G5 C6"),"3 E6 .9 v")),              # note pédale à la Bach, puis un balayage
 ("F",J(x4(0,"F5 G5 A5 B5 C6 D6 E6 F6"),"2 F6 1.8 v"),""),                                       # une gamme d'un trait
 ("Bm7b5","",J(x6(0,"B4 D5 F5 D5 F5 A5 F5 A5 B5 A5 B5 D6"),"2 D6 1.8 v")),                       # en spirale : trois notes, un cran plus haut
 ("E7","0 G#5 .9|1 B5 .9|2 D6 1.8 v",x6(3,"E4 G#4 B4 D5 E5 G#5"))]                               # le violon respire, la guitare relance
BQ+=[(n,4,MB,0,FD[i%2],ba(n,i),p,g) for i,(n,p,g) in enumerate(DU_)]+[("Am^",8,MB,0,FD[0]+'/'+FD[1],ba("Am^",0)+' '+plus4(ba("Am^",1)),J(x4(4,"E6 C6 E6 B5 E6 A5 E6 G#5"),"6 A5 1.8 v"),J("0 A5 .9 v",x6(1,RUN),"3 A4 2.8 v"))]
BD_=' '.join('%g,0,.42'%(i*.5) for i in range(8)); KD=fo([0,3,2,3,1,3,2,3],.75)
EC=[("Fdim7/E","",J(x6(0,"F4 G#4 B4 D5 F5 G#5"),"1 B5 2.8 v")),("G#dim7/E",J(x4(0,"G#5 B5 D6 B5 G#5 B5 D6 F6"),"2 D6 1.8 v"),""),("Bdim7/E","",J(x6(0,"B4 D5 F5 D5 F5 G#5 F5 G#5 B5 G#5 B5 D6"),"2 F6 1.8 v")),("Ddim7/E","2 G#6 1.8 v",J(x6(0,"D4 F4 G#4 B4 D5 F5 G#5 B5 D6 B5 D6 F6"),"2 F6 1.8 v"))]
BQ+=[(n,4,MB,i//2,KD,BD_,p,g) for i,(n,p,g) in enumerate(EC)]
BQ+=[("E7",4,CO,-60,tri_(coup(0),coupf()),"0,0,.3","0 E6 .4","0 G#5 .4"),("E7",4,S_,-60,cv([0,1,2,3],1,2.5,1.1),"0,0,x","","")]
K34=lambda i:tri_((K3,K4)[i%2],FO[i%3])
BQ+=[(n,4,MB,3,K34(i),ba(n,i),I2[k],I1[k]) for i,(n,k) in enumerate(QU)]
BQ+=[(n,4,MB,4,K34(i+1),ba(n,i+1),I1[k],{1:J("0 D6 1.4 v|1.5 C6 .4",x6(2,"A5 F5 D5 F5 A5 D6"),"3 A5 .9 v"),3:J(x4(0,"E6 A5 D6 A5 C6 A5 B5 A5"),"2 A5 1.8 v")}.get(i,I2[k])) for i,(n,k) in enumerate(QU)]
BQ+=[("E7",4,CO,-60,tri_(coup(0),coupf()),"0,0,.3","0 B5 .4","0 E5 .4"),("Am",8,FN,3,' '.join('%gv5@%d'%(i*.12,i) for i in range(4))+' '+coupf(.4,7,1.4)+'/0n.1@0*.01',"0,0,3.8 4,0,3","0 C6 1|1 B5 1|2 A5 5 v","0 E5 1|1 D5 1|2 C5 5 v")]
MBQ='\nmetalBaroque:{label:"🤘 Baroque and roll", hidden:true, kit:"metal", drum:{kick:[[0,1],[.5,.55],[1.5,.55],[2,1],[2.5,.55],[3.5,.55]],snare:[[1,1],[3,1]],hihat:[[0,.5],[1,.45],[2,.5],[3,.45]]}, guitar:{mode:"strum",hits:[[0,.9]]}},'
def clav(s):   # moteur : « v », une note de clavecin dans un riff (idx = rang dans l'accord, ou note MIDI ; 5e valeur = force)
    s=rep(s,'    if(typ==="k"){   /* v1976','    if(typ==="v"){   /* clavecin : une note, idx = rang dans l\'accord ou note MIDI */\n      if(_horsFenetre(t0)) return; const m=(idx|0)>=20 ? (idx|0) : _asc[Math.min(_asc.length-1, idx|0)]; _clavecinForce=fo*(typeof _rythmeVol==="number"?_rythmeVol:1)*(typeof _activeGrid.clavecinGain==="number"?_activeGrid.clavecinGain:1); try{ playClavecinNote(m, audioCtx.currentTime+Math.max(0.08,t0), Math.max(0.12,(dur||0.5)*beatSec)); } finally{ _clavecinForce=1; } return; }\n    if(typ==="k"){   /* v1976')
    s=rep(s,'amp.gain.linearRampToValueAtTime(0.20,now+0.002);\namp.gain.setTargetAtTime(0,now+0.002,tau);\namp.gain.setTargetAtTime(0,fin,0.015);\nconst oscs=[];\n[0,+4]','amp.gain.linearRampToValueAtTime(0.20*_clavecinForce,now+0.002);\namp.gain.setTargetAtTime(0,now+0.002,tau);\namp.gain.setTargetAtTime(0,fin,0.015);\nconst oscs=[];\n[0,+4]')
    s=rep(s,'let _clavecinOnde=null,','let _clavecinForce=1, _clavecinOnde=null,'); s=rep(s,'\nmetalGalop:{label:',MBQ+'\nmetalGalop:{label:'); s=rep(s,'metalSilence metalBoite ','metalSilence metalBaroque metalBoite '); return rep(s,'metalBoite:"guitar", ','metalBoite:"guitar", metalBaroque:"guitar", ')
if __name__=='__main__':
    s=clav(lire(sys.argv[1])); p_,c_,t_=ecrire4(BQ,{k:v for k,v in VB_.items()},gB_); print(t_,'temps',round(t_*60/120,1),'s')
    a=sys.argv[3].split(','); o='voix:"guitar", guitare:"electric", nappe:"cordesE", phraseSon:"violon", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s, clavecinGain:%s'%tuple(a)
    G=tete("maq-a","A",120,MB,KA,"A",o,p_,c_); i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+G+',\n'+s[i:])
    N={n:i for i,n in enumerate(["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"])}; O=[40,45,50,55,59,64]; mi=lambda x:N[x[:-1]]+12*int(x[-1])+12
    for i,(n,d,gr,nap,r,b,p,q) in enumerate(BQ):
        pcs={(O[k]+int(x))%12 for k,x in enumerate(VB_[n].split('-')) if x!='x'}
        for w,z in [('p',z) for z in P(p)]+[('g',z) for z in P(q)]:
            if z[2]>=1.2 and mi(z[1])%12 not in pcs and any((mi(z[1])-c)%12 in(1,11) for c in pcs): print(i,n,w,z,'frotte')
        for z in P(p):
            for w in P(q):
                if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(i,n,z,w)
