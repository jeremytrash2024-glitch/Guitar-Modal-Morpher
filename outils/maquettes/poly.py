# python3 outils/maquettes/poly.py <base> <sortie> <optsA> <optsB> — deux maquettes pour « Polymétrie syncopée en Mi » (31/12) : A « La roue à trois dents » (♩ 120), B « L'horloge et le cœur » (♩ 84). Un seul tour écrit (copié trois fois).
import sys; sys.path.insert(0,'outils'); sys.path.insert(0,'outils/maquettes')
from blast import *
def grille(T):  # {temps absolu: coup} → mesures de quatre temps
    def f(d,ev):
        m=[[] for _ in range(d//4)]
        for t,x in ev: m[int(t//4)].append('%g%s'%(t%4,x))
        return '/'.join(' '.join(x) if x else '0n.1@0*.01' for x in m)
    return f(*T)
# ---------- A : trois croches qui tournent contre quatre temps ; 8 tours de roue = 3 mesures
VR={"Em9":"0-x-4-4-3-x","Cmaj7#11":"x-3-4-4-3-x","Gmaj7":"3-x-4-4-3-x","Bm/F#":"2-x-4-4-3-x","C":"x-3-5-5-5-x","G":"3-x-5-4-3-x","D":"x-5-7-7-7-x","A":"5-x-7-6-5-x","Am":"x-x-7-9-10-8","F":"x-8-7-5-6-x","B7":"x-2-4-2-4-x","E":"x-7-6-4-5-x"}
gR=lambda n:{"A":"E:1","F":"E:2","B7":"E:harmonicMinor:0","E":"E:0"}.get(n,"E:5")
def roue_calme(d,o,f=1.25): return grille((d,[(1.5*i,'n%g@%d*%g'%(3.2,o[i%len(o)],f if i%4 else f+.25)) for i in range(int(d/1.5))]))
def roue_nette(d,k=0): return grille((d,[(1.5*i+1,('k.45@0*1.35' if (i+k)%3==1 else 'k.2@%d*1.2'%(i%2))) for i in range(int(d/1.5)) if 1.5*i+1<d]))
def roue_basse(d,oct=12):
    o=[]
    for i in range(int(d/1.5)):
        t=1.5*i; o+=['%g,0,.42'%t,'%g,%d,.3'%(t+.5,oct if i%4==3 else 0)]
    if d%1.5: o.append('%g,0,.4'%(d-.5))
    return ' '.join(o)
R2=dict(E=0); OC={"Cmaj7#11":-5,"C":-5,"D":-5}
rb=lambda n,d:roue_basse(d,OC.get(n,12))
S_,TI,DE2,LG,RO,CO,FN="metalSilence","metalTic","metalDemi","progLarge","metalRoue","metalCoup","metalFin"
SW2={"Am":"E3 A3 E4 A4 C5 E5","F":"C4 F4 A4 C5 F5 A5","C":"G3 C4 G4 C5 E5 G5","G":"D3 G3 D4 G4 B4 D5","B7":"B3 D#4 F#4 B4 D#5 F#5"}
u6=lambda n,t:serie(t,SW2[n],6); d6=lambda n,t:serie(t,' '.join(reversed(SW2[n].split())),6)
t3=lambda t,c,k:serie(t,' '.join([c]*k),6)
def t34(t,c): return serie(t,' '.join((c.split()*6)[:16]),4)   # tapping de trois notes en doubles croches : trois contre quatre, quatre temps
arp=lambda i:LB[i%3]+'/'+LB[(i+1)%3]
AA=[("Em9",12,S_,1,roue_calme(12,[0,1,2,3]),"0,0,x 4,0,x 8,0,x","",""),
 ("Cmaj7#11",12,S_,1,roue_calme(12,[0,1,2,3]),"0,0,3.8 4,0,3.8 8,0,3.8","",""),
 ("Gmaj7",12,S_,2,roue_calme(12,[0,2,1,3]),"0,0,3.8 4,0,3.8 8,0,3.8","4.5 B5 1.4|6 D6 5.6 v",""),
 ("Bm/F#",12,S_,2,roue_calme(12,[0,2,1,3]),"0,0,3.8 4,0,3.8 8,0,3.8","4.5 A5 1.4|6 F#5 5.6 v",""),
 ("Em9",12,TI,-3,roue_calme(12,[0,1,2,3]),rb("Em9",12),"",""),
 ("Cmaj7#11",12,TI,-3,roue_nette(12),rb("Cmaj7#11",12),"","6 E5 1|7 G5 1|8 B5 3.6 v"),
 ("Gmaj7",12,DE2,-1,roue_nette(12,1),rb("Gmaj7",12),"0 D5 1|1 G5 1|2 B5 3.6 v|6 A5 1|7 B5 1|8 D6 3.6 v",""),
 ("Bm/F#",12,DE2,-1,roue_nette(12,2),rb("Bm/F#",12),"","0 D6 1|1 B5 1|2 F#5 3.6 v|6 A5 1|7 B5 1|8 D6 3.6 v"),
 ("Em9",12,DE2,0,roue_nette(12),rb("Em9",12),"0 E6 1|1 D6 1|2 B5 3.6 v|6 F#5 1|7 G5 1|8 B5 3.6 v",""),
 ("Cmaj7#11",12,DE2,0,roue_nette(12,1),rb("Cmaj7#11",12),"6 E5 1|7 G5 1|8 F#5 3.6 v","0 B5 1|1 G5 1|2 E5 3.6 v"),
 ("C",8,LG,3,arp(0),"0,0,3.4 4,0,1.9 6,0,1.8","","0 E5 3 v|3 G5 1|4 C6 3.6 v"),("G",8,LG,3,arp(1),"0,0,3.4 4,0,1.9 6,0,1.8","","0 B5 3 v|3 A5 1|4 G5 3.6 v"),
 ("D",8,LG,3,arp(2),"0,0,3.4 4,0,1.9 6,0,1.8","0 F#5 3 v|3 G5 1|4 A5 3.6 v","0 A5 3 v|3 B5 1|4 D6 3.6 v"),("A",8,LG,3,arp(0),"0,0,3.4 4,0,1.9 6,0,1.8","0 E6 7.6 v","0 C#6 3 v|3 B5 1|4 A5 3.6 v")]
SOL=[("Am","",J("0 A5 1|1 C6 .5|1.5 B5 .5|2 A5 1.9 v",u6("Am",4),"5 A5 2.8 v")),("F","4 F6 3.6 v",J(t34(0,"C6 F5 A5"),"4 C6 3.6 v")),("C","",J(u6("C",0),d6("C",1),"2 G5 1.9 v",t3(4,"G5 C5 E5",4),"6 G5 1.8 v")),("G","4 D6 3.6 v",J(t34(0,"B5 D5 G5"),"4 B5 3.6 v")),
 ("Am","0 E6 7.6 v",J(u6("Am",0),d6("Am",1),u6("Am",2),"3 A5 4.6 v")),("F","0 C6 7.6 v",J(u6("F",0),d6("F",1),u6("F",2),"3 C6 4.6 v")),("B7","0 D#6 7.6 v",J(t34(0,"B5 D#5 F#5"),"4 A5 1|5 F#5 1|6 B5 1.8 v")),("B7","4 F#6 3.6 v",J(t3(0,"F#5 A4 D#5",4),t3(2,"B5 D#5 F#5",4),t3(4,"D#6 F#5 B5",4),"6 F#6 1.9 v"))]
AA+=[(n,8,RO,1,roue_nette(8,i),rb(n,8),p,g) for i,(n,p,g) in enumerate(SOL)]
AA+=[("B7",4,CO,-60,"0p.3*1.3","0,0,.3","",""),
 ("Em9",12,RO,3,roue_nette(12),rb("Em9",12),"0 E6 1.4|1.5 D6 1.4|3 B5 2.8 v|6 G5 1.4|7.5 A5 1.4|9 B5 2.8 v",""),
 ("Cmaj7#11",12,RO,3,roue_nette(12,1),rb("Cmaj7#11",12),"0 E6 1.4|1.5 D6 1.4|3 B5 2.8 v|6 G5 1.4|7.5 F#5 1.4|9 E5 2.8 v","0 G5 1.4|1.5 F#5 1.4|3 E5 2.8 v|6 E5 1.4|7.5 D5 1.4|9 B4 2.8 v"),
 ("A",12,DE2,4,roue_calme(12,[0,1,2,3]),"0,0,1.4 1.5,0,1.4 3,0,2.8 6,0,1.4 7.5,0,1.4 9,0,2.8","0 E6 1.4|1.5 C#6 1.4|3 A5 2.8 v|6 B5 1.4|7.5 C#6 1.4|9 E6 2.8 v","0 C#6 1.4|1.5 A5 1.4|3 E5 2.8 v|6 G5 1.4|7.5 A5 1.4|9 C#6 2.8 v"),
 ("E",12,FN,4,roue_calme(12,[0,1,2,3]),"0,0,3.8 4,0,3.8 8,0,3","0 E6 11 v","0 G#5 11 v")]
# ---------- B : un Mi qui fait tic toutes les trois doubles croches (corde de Si, case 5), et un cœur à quatre temps
VH={"Em":"x-x-2-4-5-3","C":"x-3-5-5-5-x","Am":"5-x-7-5-5-x","G6":"3-x-5-4-5-x","Fmaj7":"x-8-7-5-5-x","B7":"x-2-4-2-4-x","C#m7b5":"x-4-5-4-5-x","E":"x-7-6-4-5-x","A":"5-x-7-6-5-x","Dsus2":"x-5-7-7-5-x"}
gH=lambda n:{"Fmaj7":"E:2","B7":"E:harmonicMinor:0","C#m7b5":"E:1","E":"E:0","A":"E:0"}.get(n,"E:5")
def tic(d,n,pas=.75,corps=1,f=1.15):
    k=2 if n=="Em" else 3; ev=[]
    for b in range(0,d,4):
        if corps and (corps==1 or b%8==0): ev.append((b+0.0,'n%g@0*1.1'%3.6)); ev.append((b+.02,'n%g@1*.8'%3.4))
    t=0
    while t<d-1e-6: ev.append((t,'n.42@%d*%g'%(k,f))); t=round(t+pas,3)
    return grille((d,sorted(ev)))
def coeur(d,oct=None): return ' '.join('%g,0,.38 %g,0,.9 %g,0,.38 %g,%s,.9'%(b,b+.5,b+2,b+2.5,oct if (oct and b==d-4) else 0) for b in range(0,d,4))
PA2="metalCoeur"; o4={"C":7,"Dsus2":-5,"B7":7,"C#m7b5":0}
BB_=[("Em",12,S_,0,tic(12,"Em",corps=0,f=1.3),"0,0,x 4,0,x 8,0,x","",""),("C",12,S_,2,tic(12,"C"),"0,0,3.8 4,0,3.8 8,0,3.8","6 E5 5.6 v",""),
 ("Am",12,PA2,2,tic(12,"Am"),coeur(12,7),"3 E5 1|4 A5 1|5 C6 2.6 v|8 B5 3.6 v",""),("G6",12,PA2,2,tic(12,"G6"),coeur(12,7),"","1 B5 1|2 A5 1|3 G5 2.6 v|7 A5 1|8 B5 3.6 v"),
 ("Fmaj7",8,DE2,1,tic(8,"Fmaj7"),coeur(8,7),"0 C6 1|1 B5 .5|1.5 A5 2 v","4 A5 .5|4.5 C6 .5|5 E6 2.6 v"),("C",8,DE2,1,tic(8,"C"),coeur(8,7),"3 G5 .5|3.5 C6 .5|4 E6 1.4 v","0 D6 1|1 C6 .5|1.5 G5 1.4 v|6 E5 .5|6.5 G5 1.4 v"),
 ("Am",8,DE2,1,tic(8,"Am"),coeur(8,7),"0 A5 .5|.5 C6 1.4 v|4 C6 .5|4.5 E6 1.4 v","2 B5 .5|2.5 A5 1.4 v|6 D6 .5|6.5 C6 1.4 v"),("B7",8,DE2,1,tic(8,"B7"),coeur(8,7),"0 F#5 1|1 A5 1|2 B5 1.8 v|4 D#6 3.6 v","4 B5 3.6 v")]
SH={"Em":"B3 E4 B4 E5 G5 B5 E6 B5","C":"G3 C4 G4 C5 E5 G5 C6 G5","Am":"E3 A3 E4 A4 C5 E5 A5 E5","B7":"B3 D#4 F#4 B4 D#5 F#5 A5 F#5","F":"C4 F4 A4 C5 F5 A5 C6 A5","C#o":"C#4 G4 B4 C#5 E5 G5 B5 G5"}
uh=lambda n,t:serie(t,SH[n],8); dh=lambda n,t:serie(t,' '.join(reversed(SH[n].split()[:7]))+' '+SH[n].split()[1],8)
ORG=[("Em","0 E6 3.6 v",J(uh("Em",0),"1 B5 2.8 v")),("C","",J(uh("C",0),dh("C",1),"2 G5 1.9 v")),("Am","0 C6 1|1 B5 1|2 A5 1.8 v",J(t9(0,"E5 A4 C5",6),"2 E5 1.9 v")),("B7","0 D#6 3.6 v",J(uh("B7",0),dh("B7",1),uh("B7",2),"3 B5 .9 v")),
 ("Am","0 E6 3.6 v",J(t9(0,"A5 C5 E5",6),"2 A5 1.9 v")),("Fmaj7","",J(uh("F",0),dh("F",1),"2 A5 1.9 v")),("C#m7b5","0 E6 1.8 v|2 G6 1.8 v",J(t9(0,"B5 E5 G5",9),"3 B5 .9 v")),("B7","0 F#6 3.6 v",J(t9(0,"F#5 A4 D#5",3),t9(1,"B5 D#5 F#5",3),t9(2,"D#6 F#5 B5",3),"3 D#6 .9 v"))]
BB_+=[(n,4,BZ,1,NC[i%2],p4,p,g) for i,(n,p,g) in enumerate(ORG)]
BB_+=[("Em",8,S_,-60,"0n.1@0*.01/0n.1@0*.01",coeur(8),"4 B4 3.6 v","")]
fin=lambda n:tic(8,n,pas=1)
BB_+=[("E",8,PA2,3,fin("E"),coeur(8,7),"0 G#5 3 v|3 F#5 1|4 E5 3.6 v","0 B4 3 v|3 A4 1|4 G#4 3.6 v"),("A",8,PA2,3,fin("A"),coeur(8,7),"0 C#6 3 v|3 B5 1|4 A5 3.6 v","0 A5 3 v|3 G#5 1|4 E5 3.6 v"),
 ("C",8,DE2,3,fin("C"),coeur(8,7),"0 E6 3 v|3 D6 1|4 C6 3.6 v","0 G5 3 v|3 F#5 1|4 E5 3.6 v"),("Dsus2",8,DE2,3,fin("Dsus2"),coeur(8,-5),"0 D6 3 v|3 E6 1|4 F#6 3.6 v","0 A5 3 v|3 B5 1|4 D6 3.6 v"),
 ("E",12,FN,3,"0n3.6@0*1.2 0.02n3.4@1*.9 0n.42@3*1.2 1n.42@3*1.1 2n.42@3*1.1 3n.42@3*1/0n.42@3*1 1n.42@3*.9 2n.42@3*.8 3n.42@3*.7/0n3@3*.7","0,0,.38 .5,0,3 4,0,x 8,0,x","0 E6 1|1 F#6 1|2 G#6 6 v","0 G#5 1|1 A5 1|2 B5 6 v")]
MOTEUR='''
metalRoue:{label:"La roue (3 contre 4)", hidden:true, kit:"metal", drum:{kick:[[0,1],[.5,.6],[1.5,.9],[2,.6],[3,.9],[3.5,.6]],snare:[[1,.9],[3,1]],hihat:[[0,.5],[1,.45],[2,.5],[3,.45]]}, drumB:{kick:[[.5,.9],[1,.6],[2,.9],[2.5,.6],[3.5,.8]],snare:[[1,.9],[3,1]],hihat:[[0,.5],[1,.45],[2,.5],[3,.45]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalCoeur:{label:"Le cœur", hidden:true, kit:"metal", drum:{kick:[[0,.9],[.5,.6],[2,.8],[2.5,.5]],snare:[],hihat:[]}, guitar:{mode:"strum",hits:[[0,.9]]}},'''
if __name__=='__main__':
    s=lire(sys.argv[1]); pa,ca,ta=ecrire4(AA,VR,gR); pb,cb,tb=ecrire4(BB_,VH,gH); print('A',ta,round(ta*60/120),'s ; B',tb,round(tb*60/84),'s')
    oa='voix:"guitar", guitare:"electric", nappe:"cordesE", phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%tuple(sys.argv[3].split(','))
    ob='voix:"guitar", guitare:"electric", nappe:"cordesE", phraseSon:"violon", soloGuitare:"electric", soloSon:"saturee", rythmeDb:%s, basseDb:%s, basseHarmoniques:-8, soloDb:%s, phraseDb:%s, nappeDb:%s'%tuple(sys.argv[4].split(','))
    G=tete("maq-a","A",120,"metalDemi","E:5","E",oa,pa,ca)+',\n'+tete("maq-b","B",84,"metalDemi","E:5","E",ob,pb,cb)
    i=s.index('{id:"metal-heavy-phrygien"'); s=s[:i]+G+',\n'+s[i:]
    s=rep(s,'\nmetalGalop:{label:',MOTEUR+'\nmetalGalop:{label:'); s=rep(s,'metal metalSept ','metal metalRoue metalCoeur metalSept '); s=rep(s,'metal:"guitar", metalSept:"guitar",','metal:"guitar", metalRoue:"guitar", metalCoeur:"guitar", metalSept:"guitar",')
    open(sys.argv[2],'w',encoding='utf-8').write(s)
