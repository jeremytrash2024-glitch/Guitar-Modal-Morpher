# python3 outils/maquettes/kiko.py <base> <sortie> <opts A> <opts B> — deux maquettes pour « Megadeth — Kiko et Friedman, le Fa# suspendu » (01/01). Même geste : le Fa# reste corde de Si case 7, la main glisse dessous. Mélodies à nous.
# A « Tokyo » (Friedman) ♩ 84 : shakuhachi et guitare saturée, koto, taiko, gamme hirajoshi (Mi Fa# Sol Si Do), demi-tons tirés. B « Baião » (Kiko) ♩ 108 : rythme du Nordeste brésilien 3 + 3 + 2, nylon en coups secs, accordéon et guitare saturée ; au milieu le Fa# monte enfin au Sol#.
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from baroque import *
VK={"Em9":"x-7-5-7-7-x","Cmaj7#11":"8-x-9-9-7-x","Am13":"5-x-5-5-7-x","B7":"7-x-7-8-7-x","Gmaj7":"x-10-9-7-7-x","D":"x-5-7-7-7-x","E7":"x-7-9-7-9-x","A7":"5-x-5-6-5-x","Em":"x-7-9-9-8-x"}
gK=lambda n:{"Am13":"A:1","B7":"B:harmonicMinor:4","E7":"E:4","A7":"A:4"}.get(n,"E:5")
RK={"Em9":28,"Cmaj7#11":36,"Am13":33,"B7":35,"Gmaj7":31,"D":38,"E7":28,"A7":33,"Em":28}
QK=lambda n:7 if RK[n]+7<=45 else -5
dou=lambda b:" ".join(x+",.7" for x in b.split())
QU=["Em9","Cmaj7#11","Am13","B7"]
SI,DEM="metalSilence","metalDemi"
# ---------- A
KO={"Em9":[64,71,72,71,67,66,67,71],"Cmaj7#11":[60,67,71,72,71,67,66,64],"Am13":[57,64,66,69,72,69,66,64],"B7":[59,66,69,71,72,71,69,66],"Gmaj7":[55,62,66,71,74,71,66,62],"D":[62,66,69,74,78,74,69,66],"Em":[52,59,64,67,71,67,64,59]}
def ko(n,f=1,pas=.5,m=8,rot=0): L=KO[n]; return ' '.join('%gj1@%d*%g'%(i*pas,L[(i+rot)%8],round(f*(1.15 if i%4==0 else .8),2)) for i in range(m))
def tk(k,f=1): return ' '.join('%gz.3@%d*%g'%(t,i,round(v*f,2)) for t,i,v in [[(0,0,1),(1.5,1,.5),(2,0,.7),(3,1,.5),(3.5,2,.5)],[(0,0,1),(.5,2,.4),(1,1,.5),(2,0,.8),(2.5,1,.5),(3,0,.6),(3.5,1,.6)],[(0,0,1),(.75,1,.5),(1.5,0,.7),(2,2,.5),(2.5,0,.8),(3,1,.6),(3.25,1,.5),(3.5,1,.7)]][k])
OK_=[[0,2,1,3,2,3,1,2],[0,1,2,3,2,1,2,3],[0,3,2,3,1,3,2,3]]
def fk(i,f=1): return ' '.join('%gf%g@%d*%g'%(j*.5,min(2,3.95-j*.5),x,round(f*(1.15 if j%4==0 else .85),2)) for j,x in enumerate(OK_[i%3]))
def ba_(n,k=0): q=QK(n); return ["0,0,2.4 2.5,%d,1.4"%q,"0,0,1.4 1.5,0,.4 2,%d,.9 3,0,.9"%q,"0,0,.9 1,0,.4 1.5,%d,.4 2,0,.9 3,%d,.9"%(q,q)][k]
X=lambda *a:' '.join(x for x in a if x)
IA=["1 B5 2.8 v|4 C6 .9|5 B5 2.8 v","0 G5 .9|1 F#5 4.5 v","1 E5 1.9|3 F#5 .9|4 A5 3.6 v","0 B5 1.9|2 A5 .9|3 F#5 4.5 v"]
TH=["0 F#5 1.4 v|1.5 G5 .45 t|2 B5 1.9 v","0 C6 1.4 t v|1.5 B5 .45|2 F#5 1.9 v","0 E5 .9|1 F#5 .9|2 A5 1.9 t v","0 C6 .45 t|.5 B5 .45|1 A5 .9|2 F#5 1.4 v","0 B5 .9|1 C6 .45 t|1.5 B5 .45 l|2 E6 1.9 v","0 E6 .9|1 C6 .45 t|1.5 B5 .45|2 E5 1.9 v","0 A5 .45|.5 C6 .45 t|1 E6 1.4 v|2.5 C6 .45|3 A5 .9","0 B5 1.4 v|1.5 A5 .45|2 D#5 1.4 v"]
MA_=[(n,8,SI,-60 if i==0 else -4,ko(n,.8,1,8)+'/'+ko(n,.7,1,4,4),"0,0,x 4,0,x" if i<2 else "0,0,3.8 4,0,3.6",IA[i],"") for i,n in enumerate(QU)]
MA_+=[(QU[i%4],4,SI if i<4 else DEM,0,X(fk(i,.9),tk(0,.8) if i<4 else tk(1,.7)),ba_(QU[i%4],0),"",TH[i]) for i in range(8)]
DI=[("0 E5 .9|1 F#5 .45|1.5 G5 .45|2 B5 1.9 v",""),("0 C6 1.9 v",""),("","0 C6 .45 t|.5 A5 .45|1 F#5 .9|2 E5 1.4 v"),("","0 D#5 .9|1 F#5 .9|2 A5 1.9 v"),("0 G5 .45|.5 B5 .45|1 E6 1.9 v",""),("0 C6 .9|1 B5 .9|2 F#5 1.9 v",""),("",J(x4(0,"E5 F#5 A5 C6 E6 C6 A5 F#5"),"2 A5 1.9 v")),("","0 B5 .45|.5 C6 .45 t|1 D#6 1.9 v")]
MA_+=[(QU[i%4],4,DEM,0,X(fk(i+1,.9),ko(QU[i%4],.55,.5,8,i)),ba_(QU[i%4],1),*DI[i]) for i in range(8)]
PO=[("Gmaj7","","0 B5 2.4 v|2.5 A5 .45|3 B5 .9"),("D","","0 A5 2.4 v|2.5 F#5 .45|3 A5 .9"),("Cmaj7#11","","0 E5 2.4 v|2.5 F#5 .45|3 G5 .9 t"),("B7","","0 D#5 1.9 v|2 F#5 1.8 v"),("Gmaj7","0 B5 2.4 v|2.5 A5 .45|3 B5 .9","0 D6 2.4 v|2.5 C6 .45|3 D6 .9"),("D","0 D6 2.4 v|2.5 C6 .45|3 D6 .9","0 F#6 2.4 v|2.5 E6 .45|3 F#6 .9"),("Cmaj7#11","0 C6 2.4 v|2.5 B5 .45|3 G5 .9","0 E6 2.4 v|2.5 D6 .45|3 B5 .9"),("B7","0 B5 3.7 v","0 D#6 3.7 v")]
MA_+=[(n,4,DEM,4,fk(i+2),dou(ba_(n,i%2)),p,g) for i,(n,p,g) in enumerate(PO)]
OR_=[("",J(x4(0,"E5 F#5 G5 B5 C6 B5 G5 F#5"),"2 E5 1.9 v")),("0 C6 .9|1 B5 .9|2 E5 1.4 v",""),("",J(x6(0,"A4 C5 E5 F#5 A5 C6"),"1 E6 2.9 v")),("0 D#6 1.9 v|2 B5 1.8 v",""),("",J(x4(0,"B5 E6 B5 G5 B5 E6 C6 G5"),"2 B5 1.9 v")),("",J(x4(0,"C6 B5 G5 F#5 G5 B5 C6 E6 F#6 E6 C6 B5"),"3 G5 .9 v")),("0 E6 1.9 v",""),("",J(x4(0,"B4 D#5 F#5 A5 C6 B5 A5 F#5 A5 B5 C6 D#6"),"3 F#6 .9 v"))]
MA_+=[(QU[i%4],4,DEM,-4,X(fk(i,.9),tk(1+i%2)),ba_(QU[i%4],2),*OR_[i]) for i in range(8)]
MA_+=[("Em9",8,SI,-4,ko("Em9",.7,1,4)+'/'+ko("Em9",.6,1,4,2),"0,0,x 4,0,x","1 B5 2.4 v|4 F#5 3.5 v","")]
CT=["","0 E5 1.9 v|2 B4 1.8 v","","0 D#5 3.4 v","0 G5 3.7 v","0 B4 3.7 v","0 E5 3.7 v","0 F#5 3.4 v"]
MA_+=[(QU[i%4],4,DEM,3,X(fk(i+1),ko(QU[i%4],.5,.5,8,i),tk(0,.7)),ba_(QU[i%4],1+i%2),CT[i],TH[i]) for i in range(8)]
MA_+=[("Em",8,FN,2,ko("Em",.8,.5,8)+'/0n.1@0*.01',"0,0,3.8 4,0,3","0 B5 3.7 v|4 B4 3.6 v","0 F#5 1.9 v|2 G5 1.9|4 E5 3.6 v")]
# ---------- B
BL,BF="metalBaiaoLeger","metalBaiao"
NY=["0k.5@0*1.1 .75k.12@1 1.5k.9@0*1.1 2.5k.12@1 3k.12@0 3.5k.12@1","0k.12@0*1.1 .5k.12@1 1.5k.5@0 2k.12@1 2.75k.12@1 3k.7@0*1.05","0k.5@0 1k.12@1 1.5k.12@0 2.25k.12@1 2.5k.12@0 3k.5@0 3.75k.12@1","0k.12@0*1.1 .75k.12@1 1.5k.12@0 2k.6@0 3k.12@1 3.5k.12@1"]
def bb(n,k=0): q=QK(n); return ["0,0,1.3 1.5,%d,1.3 3,0,.9"%q,"0,0,1.3 1.5,0,.9 2.5,%d,.4 3,0,.4 3.5,%d,.4"%(q,q),"0,0,.9 1,%d,.4 1.5,0,1.3 3,%d,.9"%(q,q)][k]
BT=["0 E5 .45|.5 G5 .45|1 A5 .45|1.5 B5 1.4 v|3 A5 .45|3.5 G5 .45","0 F#5 2.9 v|3 G5 .45|3.5 F#5 .45","0 E5 .45|.5 F#5 .45|1 A5 .45|1.5 C6 1.4 v|3 B5 .45|3.5 A5 .45","0 F#5 2.4 v|3 D#5 .9","0 B5 .45|.5 D6 .45|1 B5 .45|1.5 E6 1.4 v|3 D6 .45|3.5 B5 .45","0 F#5 .9|1 B5 .45|1.5 E6 2.4 v","0 C6 .45|.5 E6 .45|1 C6 .45|1.5 F#5 1.4 v|3 A5 .45|3.5 C6 .45","0 B5 2.9 v"]
BU=["0 B5 .45|.5 D6 .45|1 B5 .45|1.5 A5 .9|2.5 G5 .45|3 F#5 .9","0 E5 2.9 v","0 A5 .45|.5 C6 .45|1 A5 .45|1.5 G5 .9|2.5 F#5 .45|3 E5 .9","0 D#5 .9|1.5 F#5 .9|3 A5 .9","0 G5 .45|.5 B5 .45|1 D6 .45|1.5 F#6 1.4 v|3 E6 .45|3.5 D6 .45","0 B5 2.9 v","0 E6 .45|.5 C6 .45|1 A5 .45|1.5 F#5 .9|2.5 E5 .45|3 C5 .9","0 B4 .45|.5 D#5 .45|1 F#5 .45|1.5 B5 1.9 v"]
MB_=[(QU[i%4],4,SI,-60,NY[i%4],"0,0,x" if i<4 else bb(QU[i%4],0),"","") for i in range(4)]+[(QU[i],4,BL,-60,NY[(i+1)%4],bb(QU[i],0),"","") for i in range(4)]
MB_+=[(QU[i%4],4,BL if i<4 else BF,-4,NY[(i+2)%4],bb(QU[i%4],i%2),BT[i],"") for i in range(8)]
MB_+=[(QU[i%4],4,BF,-2,NY[(i+3)%4],bb(QU[i%4],1+i%2),"",BU[i]) for i in range(8)]
SL=[("E7","0 G#5 .45|.5 B5 .45|1 D6 .9|2 B5 .45|2.5 G#5 .45|3 E5 .9",""),("E7","","0 B5 .9|1 G#5 .45|1.5 B5 1.9 v"),("A7","0 C#6 1.4 v|1.5 A5 .45|2 G5 .9|3 E5 .9",""),("A7","","0 A5 .45|.5 C#6 .45|1 E6 2.4 v"),("E7","0 D6 .45|.5 B5 .45|1 G#5 .45|1.5 F#5 .45|2 G#5 1.9 v",""),("E7","",J(x4(0,"E5 F#5 G#5 B5 D6 B5 G#5 F#5"),"2 G#5 1.9 v")),("A7","0 E6 1.4 v|1.5 C#6 .45|2 A5 1.9 v","0 C#6 1.4 v|1.5 A5 .45|2 E5 1.9 v"),("B7","0 D#6 2.9 v","0 B5 2.9 v")]
MB_+=[(n,4,BF,4,NY[i%4],bb(n,i%3),p,g) for i,(n,p,g) in enumerate(SL)]
PB=[("Gmaj7","","0 B5 3.7 v"),("D","","0 A5 1.9 v|2 D6 1.8 v"),("Cmaj7#11","0 F#5 1.9 v|2 B5 1.8 v","0 E6 3.7 v"),("B7","0 A5 2.9 v","0 F#6 2.9 v")]
MB_+=[(n,4,DEM,5,fk(i,1.9),dou(bb(n,0)),p,g) for i,(n,p,g) in enumerate(PB)]
SO=[("",J(x4(0,"E5 G5 B5 D6 B5 G5"),"1.5 F#5 1.9 v")),("","0 G5 .45|.5 B5 .45|1 E6 .45|1.5 B5 1.9 v"),(J(x4(0,"A5 B5 C6 E6 C6 A5"),"1.5 F#5 1.9 v"),""),("0 A5 .45|.5 F#5 .45|1 D#5 .45|1.5 B4 1.9 v",""),("",J(x6(0,"E5 G5 B5 E6 B5 G5 E5 B4 E5"),"1.5 G5 1.9 v")),(J(x4(0,"C6 G5 B5 E5 F#5 G5 B5 C6 E6 B5"),"2.5 C6 1.3 v"),""),("",J(x4(0,"C6 A5 F#5 E5 F#5 A5 C6 E6 F#6 E6 C6 A5"),"3 F#5 .9 v")),("0 D#6 1.4 v|1.5 B5 1.9 v",x4(0,"B4 D#5 F#5 A5 B5 C6 D#6 C6 B5 A5 F#5 A5 B5 C6"))]
MB_+=[(QU[i%4],4,BF,0,NY[(i+1)%4],bb(QU[i%4],1+i%2),*SO[i]) for i in range(8)]
UU=[(0,0),(.75,0),(1.5,7),(2,10),(2.5,12),(3,10),(3.5,7)]; NO=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]; nm=lambda m:NO[m%12]+str(m//12-1)
ub=' '.join('%g,%d,%g'%(t,o,.42 if t else .65) for t,o in UU); uk=' '.join('%gn%g@%d*1.1'%(t,.4 if t else .65,52+o) for t,o in UU); us=lambda b:'|'.join('%g %s %g'%(t,nm(b+o),.42 if t else .65) for t,o in UU)
MB_+=[("Em9",4,BL,-60,uk,ub,"",""),("Em9",4,BL,-60,uk,ub,us(64),""),("Em9",4,BF,-60,uk,ub,us(64),us(52)),("B7",4,CO,-60,"0k.3@0*1","0,0,.3","0 D#6 .4","0 B5 .4")]
BC=["0 B5 .45|.5 B5 .45|1 D6 .45|1.5 E6 1.4 v|3 D6 .45|3.5 B5 .45","0 B5 2.9 v|3 B5 .45|3.5 B5 .45","0 C6 .45|.5 C6 .45|1 E6 .45|1.5 E6 1.4 v|3 D6 .45|3.5 C6 .45","0 A5 2.4 v|3 F#5 .9","0 G5 .45|.5 B5 .45|1 G5 .45|1.5 B5 1.4 v|3 B5 .45|3.5 G5 .45","0 B5 .9|1 G5 .45|1.5 B5 2.4 v","0 A5 .45|.5 C6 .45|1 A5 .45|1.5 C6 1.4 v|3 C6 .45|3.5 E6 .45","0 D#6 2.9 v"]
MB_+=[(QU[i%4],4,BF,3,NY[(i+2)%4],bb(QU[i%4],1+i%2),BT[i],BC[i]) for i in range(8)]
MB_+=[("Em9",8,FN,3,' '.join('%gn6@%d*1.2'%(i*.1,i) for i in range(4))+'/0n.1@0*.01',"0,0,3.8 4,0,3","0 B5 1.4|1.5 A5 .45|2 F#5 5 v","0 D6 1.4|1.5 C6 .45|2 B5 5 v")]
def moteur_kiko(s):   # riff « j » = une note de koto, « z » = taiko (0 don, 1 ten, 2 ka) ; deux rythmes de baião
    s=rep(s,'    if(typ==="v"){   /* clavecin','    if(typ==="j"){ if(_horsFenetre(t0)) return; try{ _taikoRendre(); }catch(e){} _kotoNoteGrille(idx|0, audioCtx.currentTime+Math.max(0.08,t0), 0.7*fo*(typeof _rythmeVol==="number"?_rythmeVol:1)); return; }   /* koto écrit dans le riff */\n    if(typ==="z"){ if(_horsFenetre(t0)) return; const tz=audioCtx.currentTime+Math.max(0.08,t0), vz=fo*(typeof _rythmeVol==="number"?_rythmeVol:1)*(typeof _activeGrid.taikoGain==="number"?_activeGrid.taikoGain:1); try{ _taikoRendre(); }catch(e){} _taikoEchJouer(["don","ten","ka"][idx|0]||"don", tz, vz); return; }   /* taiko écrit dans le riff */\n    if(typ==="v"){   /* clavecin')
    L=['metalBaiaoLeger:{label:"🤘 Baião léger", hidden:true, kit:"std", drum:{kick:[[0,.9],[1.5,.7]],snare:[],rim:[[1,.5],[2.5,.6],[3.5,.35]],hihat:[[0,.3],[.5,.5],[1,.3],[1.5,.5],[2,.3],[2.5,.5],[3,.3],[3.5,.5]]}, guitar:{mode:"strum",hits:[[0,.9]]}},','metalBaiao:{label:"🤘 Baião", hidden:true, kit:"metal", drum:{kick:[[0,1],[1.5,.85],[2,.5],[3.5,.5]],snare:[[1,.55],[3,1]],tomL:[[2.5,.5]],hihat:[[0,.4],[.5,.55],[1,.4],[1.5,.55],[2,.4],[2.5,.55],[3,.4],[3.5,.55]]}, guitar:{mode:"strum",hits:[[0,.9]]}},']
    for x in L: n=x.split(':')[0]; s=rep(s,'\nmetalGalop:{label:','\n'+x+'\nmetalGalop:{label:'); s=rep(s,'metalSilence metalBaroque ','metalSilence metalBaroque %s '%n) if 'metalSilence metalBaroque %s '%n not in s else s; s=rep(s,'metalBaroque:"guitar", ','metalBaroque:"guitar", %s:"guitar", '%n)
    return s
if __name__=='__main__':
    s=moteur_kiko(lire(sys.argv[1])); out=[]; mi=lambda x:NO.index(x[:-1])+12*int(x[-1])+12; O=[40,45,50,55,59,64]
    for ID,L,bpm,gr0,a,o in (("maq-a",MA_,84,DEM,sys.argv[3],'voix:"guitar", nappe:"cordesE", phraseSon:"shakuhachi"'),("maq-b",MB_,108,BF,sys.argv[4],'voix:"nylon", nappe:"cordesE", phraseSon:"accordeon"')):
        p_,c_,t_=ecrire4(L,VK,gK); print(ID,t_,'temps',round(t_*60/bpm,1),'s'); a=a.split(',')
        out.append(tete(ID,ID,bpm,gr0,"E:5","E",'%s, soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s, taikoGain:%s, kotoDb:%s'%((o,)+tuple(a)),p_,c_))
        for i,(n,d,gr,nap,r,b,p,q) in enumerate(L):
            pcs={(O[k]+int(x))%12 for k,x in enumerate(VK[n].split('-')) if x!='x'}
            for w,z in [('p',z) for z in P(p)]+[('g',z) for z in P(q)]:
                if z[2]>=1.4 and mi(z[1])%12 not in pcs: print(ID,i,n,w,z,'FROTTE' if any((mi(z[1])-c)%12 in(1,11) for c in pcs) else 'couleur')
            for z in P(p):
                for w in P(q):
                    if min(z[0]+z[2],w[0]+w[2])-max(z[0],w[0])>.6 and abs(mi(z[1])-mi(w[1]))%12 in (1,2,10,11): print(ID,i,n,z,w)
    i=s.index('{id:"metal-heavy-phrygien"'); open(sys.argv[2],'w',encoding='utf-8').write(s[:i]+',\n'.join(out)+',\n'+s[i:])
