# python3 outils/patch1971.py [base v1970] — v1971 : la descente phrygienne réécrite, « il manque une marche » (Jérémy, sur les deux maquettes : « Les deux. Je pense que ça serait bien aussi des fois d'ajouter des passages Sweep ou tap »).
# Fa# phrygien, heavy, ♩ 120, 64 s par tour : la main descend cases 7, 5, 3 et s'arrête sur Sol ; le Fa# m n'arrive qu'à la fin. La basse galope sur une note puis respire. 1er tour = la maquette (deux guitares à la tierce), avec un seul balayage, dans le silence, juste avant la dernière marche ; 2e : le synthé a le thème, la guitare balaie ; 3e : tapping, la main gauche redescend le même escalier sur la corde de Mi aiguë (7 5 3 2).
import sys; sys.path.insert(0,'outils')
from patch1968 import *
K="F#:2"; V={"Bm":"7-x-9-7-7-x","A":"5-x-7-6-5-x","G":"3-x-5-4-3-x","F#m":"2-x-4-2-2-x","D":"x-5-7-7-7-x","Em":"x-7-9-9-8-x"}
GN=["C#","D","E","F#","G","A","B"]
def tierce(t):
    o=[]
    for x in t.split('|'):
        a=x.split(' '); k=GN.index(a[1][:-1])+2; oc=int(a[1][-1])+(k>6); a[1]=GN[k%7]+str(oc); o.append(' '.join(a))
    return '|'.join(o)
def duo(t): return '|'.join(x+'|'+y for x,y in zip(t.split('|'),tierce(t).split('|')))
def vite(t,notes,par=6): return '|'.join('%g %s %g'%(round(t+i/par,3),n,round(.96/par,3)) for i,n in enumerate(notes.split()))
# balayages : une note par corde, du grave à l'aigu ; la note tenue qui suit est sur la corde de Mi aiguë
SW={"Bm":"F#3 B3 F#4 B4 D5 F#5","A":"E3 A3 E4 A4 C#5 E5","G":"D3 G3 D4 G4 B4 D5","F#m":"C#3 F#3 C#4 F#4 A4 C#5","D":"A3 D4 A4 D5 F#5 A5","Em":"B3 E4 B4 E5 G5 B5"}
HAUT={"Bm":"B5","A":"A5","G":"G5","F#m":"F#5","D":"D6","Em":"E6"}
def inv(n): return ' '.join(reversed((SW[n]+' '+HAUT[n]).split()[1:]))
# tapping, corde de Mi aiguë : main droite, puis les deux doigts de la main gauche
TP={"Bm":"F#5 B4 D5","A":"E5 A4 C#5","G":"D5 G4 B4","F#m":"C#5 F#4 A4"}
def tape(t,cell,n): return vite(t,' '.join([cell]*n))
def rifs(*x): return [[mes(b) for b in t] for t in x]
def force(m,k): return [h[:4]+[round(h[4]*k,2)] for h in mes(m)]
def tours(r,k=0): return [[mes(LA[(r+t)%3])] if not k else [mes(LA[(r+t)%3]),mes(LA[(r+t+2)%3])] for t in range(3)]
GA="0,0,.3 .5,0,.2 .75,0,.2 1,0,.4 2,0,.3 2.5,0,.2 2.75,0,.2 3,12,.4"; GB="0,0,.3 .5,0,.2 .75,0,.2 1,0,.4 2.5,0,.2 2.75,0,.2 3,0,.4 3.5,7,.3"; GC="0,0,.4 .75,0,.2 1,0,.4 2,0,.3 2.5,0,.2 2.75,0,.2 3,12,.3 3.5,0,.3"
def plus4(t): return ' '.join('%g,%s'%(float(x.split(',')[0])+4,','.join(x.split(',')[1:])) for x in t.split())
NON="0,0,x 4,0,x"; Bs=lambda *t:[B(x) for x in t]
def calme(n,m,b,nap,*T): return (n,8,"metalSilence",nap,[[mes(f"0n7@0*1.5 1n6@{p[0]}*1.2 2n5@{p[1]}*1.3 3n4.6@{p[2]}*1.7"),mes(f"1n2.8@{p[0]}*1 2n1.9@{p[1]}*1.1")] for p in (m,(m[1],m[0],m[2]),m)],b,T)
g1=Bs(GA,GB,GC); g2=Bs(GB,GA,GA)
def vg(n,b,r,*T,gr="metalGalop",nap=-3): return (n,4,gr,nap,tours(r),b,T)
def lg(n,q,r,*T,nap=1): return (n,4,"progLarge",nap,tours(r),Bs(f"0,0,1.2 1.5,0,.6 2.5,0,.4 3.5,{q},.4",f"0,0,1.2 1.5,0,.3 2,{q},.4 2.5,0,1.3",f"0,0,.4 .5,0,.9 1.5,0,.6 2.5,0,.4 3.5,{q},.4"),T)
V0=[[mes("0n.2@2*.01")]]*3
t1="0 F#5 1|1 E5 .5|1.5 D5 .5|2 F#5 1.9 v"; t2="0 E5 1|1 D5 .5|1.5 C#5 .5|2 E5 1.9 v"; t3="0 D5 1|1 C#5 .5|1.5 B4 .5|2 D5 1.9 v"
def coupe(t): a=t.split('|'); return '|'.join(a[:3]),a[3]
pD="0 F#5 1|1 A5 1|2 D6 1.9 v"; pA="0 C#6 1.5 v|1.5 B5 .5|2 A5 1.9 v"; pE="0 G5 1|1 B5 1|2 E6 1.9 v"; pG="0 D6 1.5 v|1.5 C#6 .5|2 B5 1.9 v"
gD="0 D5 1|1 F#5 1|2 A5 1.9 v"; gA="0 A5 1.5 v|1.5 G5 .5|2 E5 1.9 v"; gE="0 E5 1|1 G5 1|2 B5 1.9 v"; gG="0 B5 1.5 v|1.5 A5 .5|2 G5 1.9 v"
LE="metalGalopLeger"; TI="metalTic"; tr=Bs("0,0,3.8 4,0,3.8","0,0,3.8 4,0,1.8 6,0,1.8","0,0,3.8 4,0,3.8")
A=[calme("Bm",(59,62,66),Bs(NON,NON,NON),-1,("",""),("4 F#5 3.8 v",""),("","4 B4 3.8 v")),
 calme("A",(57,61,64),Bs(NON,NON,NON),0,("",""),("4 E5 3.8 v",""),("","4 C#5 3.8 v")),
 calme("G",(55,59,62),tr,1,("","4 A4 3.6 v"),("4 D5 1|5 C#5 1|6 B4 1.9 v",""),("","4 D5 1|5 G5 1|6 A5 1.9 v")),
 ("Bm",4,TI,-60,V0,g1,(("",""),)*3),("Bm",4,TI,-60,V0,g2,(("",""),)*3),
 vg("Bm",g1,0,("",t1),(t1,""),coupe(t1),gr=LE),vg("A",g1,1,("",t2),(t2,""),coupe(t2),gr=LE),vg("G",g1,0,("",t3),(t3,""),coupe(t3),gr=LE),
 vg("G",g2,2,("1 A5 .5|1.5 G5 .5|2 F#5 1.9 v",""),("",vite(1,SW["G"])+"|2 G5 .5|2.5 F#5 1.4 v"),("1 A5 .5|1.5 G5 .5|2 F#5 1.9 v",""),gr=LE),
 vg("Bm",g1,1,("",duo(t1)),(tierce(t1),t1),("2 B5 1.9 v",tape(0,TP["Bm"],4)+"|2 F#5 1.9 v")),vg("A",g1,2,("",duo(t2)),(tierce(t2),t2),("2 A5 1.9 v",tape(0,TP["A"],4)+"|2 E5 1.9 v")),vg("G",g1,1,("",duo(t3)),(tierce(t3),t3),("2 G5 1.9 v",tape(0,TP["G"],4)+"|2 D5 1.9 v")),
 vg("G",g2,0,("",duo("0 E5 .5|.5 F#5 .5|1 A5 2.8 v")),("0 G5 .5|.5 A5 .5|1 C#6 2.8 v","0 E5 .5|.5 F#5 .5|1 A5 2.8 v"),("0 C#6 2.8 v",tape(0,TP["G"],2)+'|'+tape(1,"G5 B4 D5",2)+'|'+tape(2,"B5 D5 G5",2)+"|3 A5 .9 v")),
 lg("D",-5,0,(pD,""),("",pD),(pD,"")),lg("A",7,1,(pA,""),("",pA),("",pA)),lg("Em",7,2,(pE,""),("",pE),(pE,"")),lg("G",7,1,(pG,""),("",pG),("",pG)),
 lg("D",-5,2,(pD,gD),(gD,pD),(pD,gD),nap=2),lg("A",7,0,(pA,gA),(gA,pA),(pA,gA),nap=2),lg("Em",7,1,(pE,gE),(gE,pE),(pE,vite(0,SW["Em"])+"|1 G5 2.8 v"),nap=2),lg("G",7,0,(pG,gG),(gG,pG),(pG,gG),nap=2),
 # la basse descend seule, et dans le silence un balayage de Sol, un demi-ton au-dessus de l'arrivée
 ("Bm",4,"metalCoup",-60,V0,Bs(*["0,0,.9 1,-2,.9 2,-4,.9"]*3),(("",vite(3,SW["G"])),("",vite(3,"D6 B5 G5 D5 B4 G4")),("3 D6 .24|3.25 C#6 .24|3.5 B5 .24|3.75 A5 .24",vite(3,SW["G"])))),
 ("F#m",8,"metalGalop",3,tours(0,1),Bs(GA+' '+plus4(GB),GB+' '+plus4(GA),GC+' '+plus4(GB)),(("2 F#6 5.5 v",duo("0 C#5 1|1 B4 .5|1.5 A4 .5|2 F#5 5.5 v")),("0 C#5 1|1 B4 .5|1.5 A4 .5|2 F#5 5.5 v",vite(0,SW["F#m"])+'|'+vite(1,inv("F#m"))+"|2 C#6 5.5 v"),
   ("0 F#5 3.8 v|4 F#6 3.6 v",tape(0,TP["F#m"],2)+'|'+tape(1,"F#5 A4 C#5",2)+'|'+tape(2,"A5 C#5 F#5",2)+'|'+tape(3,"C#6 F#5 A5",2)+"|4 C#6 3.6 v"))),
 *[vg(n,g1,r,(h,duo(t)),(t,vite(2,SW[n])+f"|3 {HAUT[n]} .9 v"),(h,duo(t)) if n!='G' else (h,t),nap=3) for n,r,h,t in (("Bm",1,"0 D6 3.8 v",t1),("A",2,"0 C#6 3.8 v",t2),("G",0,"0 B5 3.8 v",t3))],
 ("F#m",8,"metalFin",3,[[mes("0p7*1"),mes("0n.2@2*.01")]]*3,Bs(*["0,0,3.8 4,0,3.6"]*3),(("0 A5 .5|.5 C#6 .5|1 F#6 6 v","0 A4 .5|0 C#5 .5|.5 C#5 .5|.5 F#5 .5|1 F#5 6 v|1 A5 6 v"),("0 C#5 .5|.5 F#5 .5|1 A5 6 v","0 A4 .5|.5 C#5 .5|1 F#5 6 v"),("0 A5 .5|.5 C#6 .5|1 F#6 6 v",vite(0,SW["F#m"])+"|1 F#5 6 v")))]
def nouveaute(s,ID,t,v):
    s,n=re.subn(r'\n\["%s","v[^\n]*\],[^\n]*'%ID,'',s); return rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","%s"],   // v%d\n'%(ID,t,v))
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire(); ID="metal-heavy-phrygien"; ph,ch,t0=ecrire2(A,K,V); assert t0==128,t0
    OG='''{id:"%s", lecons:{modal:3, basses:2, cadences:2}, root:"F#", scale:"%s", fondamentale:"nom", feel:"droit", voix:"guitar", guitare:"electric", echo:true, nappeAccord:true, nappe:"chaudeE", phraseSon:"rudess", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, rythmeDb:9, basseDb:-6.5, basseHarmoniques:-8, soloDb:-8.5, phraseDb:9, nappeDb:3, jeuVivant:true,   /* v1971 : réécrite */
name:"Descente phrygienne — il manque une marche", tempo:120, groove:"metalGalop",
desc:"Le geste : la main descend l'escalier sur la corde de Mi, cases 7, 5, 3 : Si m, La, Sol. La dernière marche, Fa# m (case 2), n'arrive qu'à la fin. Au 2e tour, des balayages ; au 3e, du tapping sur la corde aiguë, avec le même escalier : 7, 5, 3, 2. Pour improviser : Fa# phrygien partout (Fa# Sol La Si Do# Ré Mi). Reste en l'air sur le Sol, et garde le Fa# pour l'arrivée.",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,K,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
    i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]
    s=rep(s,'\n"%s":7.5,'%ID,'')
    s=rep(s,'\nmetalSilence:{label:','''
metalGalop:{label:"🤘 Galop qui respire", kit:"metal", drum:{kick:[[0,1],[.5,.6],[.75,.7],[2,1],[2.5,.6],[2.75,.7]],snare:[[1,.9],[3,1]],hihat:[[0,.45],[1,.4],[2,.45],[3,.4]]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1971
metalGalopLeger:{label:"🤘 Galop léger", hidden:true, kit:"metal", drum:{kick:[[0,.9],[.75,.5],[2,.8],[2.75,.5]],snare:[[1,.5],[3,.6]],hihat:[[0,.35],[1,.3],[2,.35],[3,.3]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalTic:{label:"🤘 Le charleston compte", hidden:true, kit:"metal", drum:{kick:[],snare:[],hihat:[[0,.4],[1,.55],[2,.4],[3,.55]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalCoup:{label:"🤘 Un coup, puis rien", hidden:true, kit:"metal", drum:{kick:[[0,1]],snare:[[0,.8]],hihat:[]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalSilence:{label:''')
    s=rep(s,'metalDispute metalCri metalFin metalSilence gallop','metalDispute metalCri metalFin metalSilence metalGalop metalGalopLeger metalTic metalCoup gallop'); s=rep(s,'metalSilence:"guitar", gallop:"guitar",','metalSilence:"guitar", metalGalop:"guitar", metalGalopLeger:"guitar", metalTic:"guitar", metalCoup:"guitar", gallop:"guitar",')
    s=rep(s,'["gallop","Heavy","galop"],','["gallop","Heavy","galop"],["metalGalop","Heavy","galop qui respire"],')
    i=s.index('const REFAITES="'); k=s.index('"',i+16); w=s[i+16:k].split(); w.remove(ID); s=s[:i+16]+' '.join(w)+s[k:]; print('Refaites :',len(w))
    s=nouveaute(s,ID,"v1971 : la Descente phrygienne réécrite, il manque une marche — basse au galop, deux guitares, balayages et tapping (Metal)",1971)
    s=rep(s,'>v1970 · 31/12</div>','>v1971 · 31/12</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
