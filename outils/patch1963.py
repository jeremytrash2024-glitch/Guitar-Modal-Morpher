# python3 outils/patch1963.py [base v1962] — v1963 : La phrygien b4, « Do ou Do# ? » remplace les deux grilles moyennes (v1961, v1962). Jérémy : « Les bonnes notes jouent mais ne racontent rien. Où sont les questions/réponses ? Que différence réelle entre le début et la fin ? », puis, sur la maquette : « Oui, c'est beaucoup mieux ».
# Un tour = une histoire (80 temps, ♩ 80, 60 s) : la question (folk seule, tout bas ; une phrase reste en l'air, l'autre repart de sa dernière note), la dispute (Do / Do#, la même phrase, une note change ; les répliques raccourcissent jusqu'à La 7#9), le silence (un doigt seul passe de Do à Do#), les deux ensemble en majeur, puis le doute revient. 1er tour = la maquette ; 2e : la guitare demande ; 3e : ils se coupent la parole.
# Moteur : nappeDb par accord (nappe et chœurs suivent l'histoire) ; quatre rythmes, metalSilence, metalDispute, metalCri, metalFin.
import sys,re; sys.path.insert(0,'outils')
from recette import *
NIV='rythmeDb:RY, basseDb:BA, basseHarmoniques:-12, soloDb:SO, phraseDb:PH, nappeDb:NA, jeuVivant:true'.replace('RY','16.5').replace('BA','-4.5').replace('SO','-6.5').replace('PH','8.5').replace('NA','3')
s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
MOTS={'v':'vib','t':'tiré½','T':'tiré','l':'lâché½','g':'glissé½','G':'glissé','f':'fantôme','F':'fort'}
def P(txt):
    o=[]
    for x in (txt.split('|') if txt else []):
        a=x.split(); o.append([float(a[0]),a[1],float(a[2])]+([' '.join(MOTS[z] for z in a[3:])] if len(a)>3 else []))
    return o
def B(t): return [[(float(y) if '.' in y else int(y)) if y!='x' else 'x' for y in x.split(',')] for x in t.split()]
K="A:harmonicMajor:2"
def st(t,d,f): return ' '.join('%gf%g@%d*%g'%(round(t+k*.02,2),d,k,round(f,3)) for k in range(4))
def mes(txt,k=1):
    o=[]
    for x in txt.split():
        b,t,d,i,f=re.fullmatch(r'([\d.]+)([a-z])([\d.]+)(?:@(\d))?(?:\*([\d.]+))?',x).groups(); o.append([float(b),t,float(d),int(i or 0),round(float(f or 1)*k,3)])
    return o
A={1:'0f3.9@0*.8 1f2.9@1*.6 2f1.9@2*.75 3f.9@3*.6',2:'0f3.9@0*.7 1.5f2.4@2*.7 2.5f1.4@3*.6',3:'0f3.9@0*.8 1f2.9@2*.65 1.5f2.4@3*.75 3f.9@1*.55',4:'0f3.9@0*.8 .5f3.4@1*.6 1f2.9@2*.7 2f1.9@3*.8 3f.9@2*.55',5:'0f3@0*.9 .5f2.4@1*.7 1f2.4@2*.8 1.5f2@3*.9 2f1.9@2*.75 2.5f1.4@3*.85 3f.9@1*.75 3.5f.4@2*.8',
   6:'0f3.9@0*.75 2f1.9@3*.7 2.5f1.4@2*.55 3.5f.4@1*.5',7:'0f3.9@0*.8 .5f3.4@2*.65 1.5f2.4@1*.6 2f1.9@3*.75',8:'0f3@0*.9 .5f2.4@2*.75 .75f2.4@3*.7 1.5f2@1*.8 2f1.9@3*.9 2.5f1.4@2*.75 3f.9@3*.8 3.5f.4@1*.7'}
H=[st(0,.4,.95)+' '+st(.75,.2,.6)+' '+st(1,.4,.8)+' '+st(1.5,.4,.7), st(0,.4,.95)+' '+st(.5,.4,.65)+' '+st(1.25,.2,.6)+' '+st(1.5,.4,.85), st(0,.2,.95)+' '+st(.5,.2,.6)+' '+st(.75,.2,.7)+' '+st(1,.4,.9)+' '+st(1.75,.2,.7)]
CRI=' '.join(st(t,.3,.8+i*.07) for i,t in enumerate((0,.5,1,1.5)))+' '+st(2,1.9,1.15)
G={1:st(0,2.4,1.15)+' 1.5f1@3*.8 2f1@2*.8 '+st(2.5,1.4,.9),2:st(0,1.4,1)+' '+st(1.5,.9,.8)+' '+st(2.5,1.4,.95)+' 3.5f.5@3*.8',3:st(0,3.9,1.2)+' 2f1.9@3*.7 3f.9@2*.6',4:st(0,1.4,1.1)+' 1.5f.9@2*.8 2f.9@3*.85 '+st(3,.9,.85)}
# trois tours de guitare : [mesures] par accord, avec leur force
def gt(k,*x): return [[mes(A[a],k) for a in y] for y in x]
def gg(*x): return [[mes(G[a]) for a in y] for y in x]
p2=lambda q:(B(f'0,0,.45 .5,0,.4 1,{q},.45 1.5,0,.4'),B(f'0,0,.4 .5,0,.2 .75,0,.2 1,{q},.4 1.5,0,.4'))
tn=(B('0,0,3.8'),B('0,0,3.8')); mu=(B('0,0,x'),B('0,0,x'))
VI='metalSilence'; RU='metalDispute'; PO='metalPose'
dis=[[mes(h)] for h in H]
# nom, doigté, temps, basse, nappe (notes), nappe (dB), rythme, guitare ×3, puis (violon, guitare) ×3
L=[("Am","5-x-7-5-5-x",8,mu,'A3 E4 C5',-60,VI,gt(1.6,(2,1),(6,2),(7,6)),('',''),('',''),('','')),
 ("Am","5-x-7-5-5-x",4,mu,'A3 E4 C5',-8,VI,gt(.9,(1,),(7,),(2,)),('0 A4 .5|.5 C5 .5|1 E5 1|2 G5 1.5 v',''),('','0 E5 .5|.5 C5 .5|1 A4 1|2 A#4 .5|2.5 G5 1.1 v'),('0 A4 .5|.5 C5 .5|1 G5 .8 v','2 G5 .5|2.5 E5 .5|3 C5 .8 v')),
 ("Fmaj7","x-8-7-5-5-x",4,tn,'A3 F4 C5',-7,VI,gt(.8,(3,),(4,),(6,)),('','0 G5 .5|.5 F5 .5|1 E5 1|2 C5 1.6 v'),('0 G5 .5|.5 A5 .5|1 F5 1|2 E5 1.6 v',''),('2 A5 .5|2.5 G5 .5|3 F5 .8 v','0 E5 .5|.5 F5 .5|1 A5 .8 v')),
 ("Am","5-x-7-5-5-x",4,tn,'A3 E4 C5',-5,VI,gt(.85,(1,),(2,),(7,)),('0 A4 .5|.5 C5 .5|1 E5 .5|1.5 G5 .5|2 A#5 1.4 v',''),('','0 E5 .5|.5 C5 .5|1 A4 .5|1.5 A#4 .5|2 A#5 1.4 v'),('0 C5 .5|.5 E5 .5|1 A#5 .8 v','2 A#5 .5|2.5 A5 .5|3 E5 .8 v')),
 ("Gm7b5","3-x-3-3-2-x",4,tn,'A#3 F4 C#5',-4,VI,gt(.85,(3,),(7,),(4,)),('','0 A#5 .5|.5 A5 .5|1 G5 .75|1.75 F5 .25|2 C#5 1.6 v'),('0 A#5 .75 v|.75 G5 .25|1 F5 .5|1.5 G5 .5|2 C#5 1.6 v',''),('2 A#5 .5|2.5 G5 .5|3 C#5 .8 v','0 F5 .5|.5 G5 .5|1 A#5 .8 v')),
 ("Am","5-x-7-5-5-x",4,(B('0,0,1.9 2,7,1.8'),B('0,0,1.4 1.5,0,.4 2,7,1.8')),'A3 E4 C5',-2,VI,gt(.9,(4,),(5,),(8,)),('0 C5 1.25 v|1.5 C5 .5|2 E5 .5|2.5 A5 .5|3 C6 .8 v',''),('','0 C5 1.25 v|1.5 E5 .5|2 C5 .5|2.5 E5 .5|3 C6 .8 v'),('0 C5 .75|.75 E5 .25|1 C6 .8 v','2 C6 .5|2.5 A5 .5|3 C6 .8 v')),
 ("Edim7","x-7-8-6-8-x",4,(B('0,0,1.9 2,0,.9 3,3,.8'),B('0,0,.9 1,0,.9 2,3,.9 3,0,.8')),'A#3 G4 C#5',0,VI,gt(.9,(5,),(8,),(5,)),('','0 C#6 1.25 t v|1.5 A#5 .5|2 G5 .5|2.5 A#5 .5|3 C#6 .8 v'),('0 C#6 1.25 v|1.5 G5 .5|2 A#5 .5|2.5 G5 .5|3 C#6 .8 v',''),('2 C#6 .5|2.5 A#5 .5|3 C#6 .8 v','0 C#6 .75|.75 A#5 .25|1 C#6 .8 v')),
 ("Fmaj7","x-8-7-5-5-x",2,p2(4),'A3 F4 C5',-3,RU,dis,('0 C6 .7 F|.75 A5 .25|1 C6 .8 v',''),('','0 C6 .45 F|.5 C6 .2|.75 A5 .25|1 C6 .8 v'),('0 A5 .25|.25 C6 .25|.5 E6 .5|1 C6 .8 v','')),
 ("Fmaj7#5","x-8-7-6-5-x",2,p2(4),'A3 F4 C#5',-3,RU,dis,('','0 C#6 .7 F|.75 A5 .25|1 C#6 .8 v'),('0 C#6 .45 F|.5 C#6 .2|.75 A5 .25|1 C#6 .8 v',''),('','0 A5 .25|.25 C#6 .25|.5 E6 .5|1 C#6 .8 v')),
 ("C/E","x-7-5-5-5-x",2,p2(3),'C4 G4 C5',-3,RU,dis,('0 G5 .25|.25 C6 .5|.75 C6 .25|1 E6 .8 v',''),('','0 E6 .5|.5 C6 .25|.75 G5 .25|1 C6 .8 v'),('0 C6 .25|.25 E6 .25|.5 C6 .5|1 G5 .8 v','')),
 ("C#dim/E","x-7-5-6-5-x",2,p2(3),'C#4 G4 C#5',-3,RU,dis,('','0 G5 .25|.25 C#6 .5|.75 C#6 .25|1 E6 .8 v'),('0 E6 .5|.5 C#6 .25|.75 G5 .25|1 C#6 .8 v',''),('','0 C#6 .25|.25 E6 .25|.5 C#6 .5|1 G5 .8 v')),
 ("F/Bb","6-x-7-5-6-x",2,p2(7),'A#3 F4 C5',-3,RU,dis,('0 E6 .25|.25 F6 .5 F|.75 E6 .25|1 C6 .8 v',''),('','0 C6 .25|.25 F6 .5 F|.75 E6 .25|1 C6 .8 v'),('0 C6 .5|.5 F6 .5|1 C6 .3 F|1.5 C6 .4 F','')),
 ("Bbm(maj7)","6-x-7-6-6-x",2,p2(7),'A#3 F4 C#5',-3,RU,dis,('','0 E6 .25|.25 F6 .5 F|.75 E6 .25|1 C#6 .8 v'),('0 C#6 .25|.25 F6 .5 F|.75 E6 .25|1 C#6 .8 v',''),('','0 C#6 .5|.5 F6 .5|1 C#6 .3 F|1.5 C#6 .4 F')),
 ("A7#9","x-12-11-12-13-x",4,(B('0,0,.4 .5,0,.4 1,0,.4 1.5,0,.4 2,0,1.4'),)*2,'A3 G4 C#5',0,'metalCri',[[mes(CRI)]]*3,('0 C6 .4 F|1 C6 .4 F|2 C6 1.4 v F','.5 C#6 .4 F|1.5 C#6 .4 F|2 C#6 1.4 t v F'),('.5 C#6 .4 F|1.5 C#6 .4 F|2.5 C#6 .9 v F','0 C6 .4 F|1 C6 .4 F|2 C6 .4 F|2.5 C#6 .9 t v F'),('0 C6 .2 F|.5 C6 .2 F|1 C6 .2 F|1.5 C6 .2 F|2 C6 1.4 v F','.25 C#6 .2 F|.75 C#6 .2 F|1.25 C#6 .2 F|1.75 C#6 .2 F|2 C#6 1.4 t v F')),
 ("Am","5-x-7-5-5-x",2,mu,'A3 E4 C5',-60,VI,[[mes('1f.9@2*1.1')]]*3,('',''),('',''),('','')),
 ("A","5-x-7-6-5-x",2,mu,'A3 E4 C#5',-60,VI,[[mes('0f1.9@2*1.4 1f.9@3*.8')],[mes('0f1.9@2*1.4')],[mes('0f1.9@2*1.4 1.5f.4@1*.7')]],('',''),('',''),('','')),
 ("A","x-12-14-14-14-x",8,(B('0,0,1.4 1.5,0,.4 2.5,7,1.4 4,0,1.4 5.5,0,.4 6.5,7,.9 7.5,0,.4'),B('0,0,.9 1,7,.4 1.5,0,.4 2.5,7,.9 3.5,0,.4 4,0,.9 5,7,.4 5.5,0,.4 6.5,7,.9 7.5,0,.4')),'A3 E4 A4 C#5',3,PO,gg((1,2),(4,1),(2,4)),
  ('0 A5 .5|.5 C#6 .5|1 E6 2.8 v|4 F6 .5|4.5 E6 .5|5 C#6 2.8 v','0 E5 .5|.5 A5 .5|1 C#6 2.8 v|4 A5 .5|4.5 G5 .5|5 A5 2.8 v'),
  ('0 E6 .5|.5 C#6 .5|1 A5 1 v|2 A#5 .5|2.5 E6 1.3 v|4 F6 .5|4.5 E6 .5|5 C#6 2.8 v','0 C#6 .5|.5 A5 .5|1 E5 1 v|2 G5 .5|2.5 C#6 1.3 v|4 A5 .5|4.5 G5 .5|5 A5 2.8 v'),
  ('0 A5 .5|.5 C#6 .5|1 E6 1.8 v|3 C#6 .5|3.5 E6 .5|4 F6 .5|4.5 E6 3.3 v','0 E5 .5|.5 A5 .5|1 C#6 1.8 v|3 A5 .5|3.5 C#6 .5|4 A5 .5|4.5 C#6 3.3 v')),
 ("F","x-8-10-10-10-x",4,(B('0,0,1.4 1.5,0,.4 2.5,7,1.4'),B('0,0,.9 1,0,.4 1.5,7,.9 2.5,0,.4 3,4,.9')),'A3 F4 C5',3,PO,gg((1,),(2,),(4,)),('0 A5 .75|.75 C6 .25|1 F6 2.4 v','0 F5 .75|.75 A5 .25|1 C6 2.4 v'),('0 C6 .75|.75 A5 .25|1 F6 2.4 v','0 A5 .75|.75 F5 .25|1 A5 2.4 v'),('0 F6 1.5 v|1.5 E6 .5|2 C6 1.8 v','0 A5 1.5 v|1.5 G5 .5|2 A5 1.8 v')),
 ("Bbm","6-x-8-6-6-x",4,(B('0,0,1.4 1.5,0,.4 2.5,7,.9 3.5,0,.4'),B('0,0,.9 1,0,.4 1.5,7,.9 2.5,0,.4 3,7,.4 3.5,0,.4')),'A#3 F4 C#5',3,PO,gg((2,),(4,),(1,)),('0 F6 1 v|1 E6 .5|1.5 C#6 .5|2 A#5 1.8 v','0 A#5 1 v|1 A5 .5|1.5 F5 .5|2 C#5 1.8 v'),('0 F6 1 v|1 C#6 .5|1.5 A#5 .5|2 C#6 1.8 v','0 C#6 1 v|1 A#5 .5|1.5 F5 .5|2 A#5 1.8 v'),('0 C#6 1 v|1 E6 1|2 F6 1.8 v','0 A#5 1 v|1 C#6 1|2 C#6 1.8 v')),
 ("A","5-x-7-6-5-x",8,(B('0,0,3.9 4,0,3.8'),)*2,'A3 E4 A4 C#5',3,'metalFin',[[mes(G[3]),mes('0f.2@0*.05')],[mes(G[3]),mes('2f1.9@2*.5')],[mes(G[3]),mes('1f2.9@3*.5')]],('0 A5 .5|.5 C#6 .5|1 E6 1 v|2 C#6 5 v','0 C#5 .5|.5 E5 .5|1 A5 1 v|2 A5 5 v'),('0 E6 .5|.5 F6 .5|1 E6 1 v|2 C#6 5 v','0 C#6 .5|.5 A5 .5|1 C#6 1 v|2 A5 5 v'),('0 E6 .5|.5 C#6 .5|1 A5 1 v|2 C#6 5 v','0 C#6 .5|.5 A5 .5|1 E5 1 v|2 E5 5 v')),
 ("Am","5-x-7-5-5-x",4,tn,'A3 E4 C5',-6,VI,gt(.8,(2,),(6,),(1,)),('1 C#5 1 v|2 C5 1.8 v',''),('','1 C#5 1 v|2 C5 1.8 l v'),('1 C#5 1 v','2 C5 1.8 v'))]
ph=[[],[],[]]; ch=[]; t0=0
for n,v,d,b,na,ndb,gr,g3,*T in L:
    for t in range(3): ph[t]+=[[z[1],round(t0+z[0],3),z[2]]+z[3:] for z in P(T[t][0])]; assert len(g3[t])*4==d or d==2,(n,d)
    t0+=d
    ch.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",%s%sbasseLigne:%s,basseLigne2:%s,nappeNotes:%s,nappeDb:%d,soloEcrit:%s,soloEcrit2:%s,soloEcrit3:%s}'%(n,d,v,K,'' if gr==VI else 'groove:"%s",'%gr,''.join('riff%s:%s,'%(['','2','3'][t],j(g3[t])) for t in range(3)),j(b[0]),j(b[1]),j(na.split()),ndb,*[j(P(T[t][1])) for t in range(3)]))
assert t0==80
ID="metal-echhmaj-phrygien-b4"
OG='''{id:"%s", lecons:{harmonique:3, modal:3, voicings:2, immobile:3}, root:"A", scale:"%s", fondamentale:"nom", feel:"droit", voix:"guitar", echo:true, nappeAccord:true, nappe:"cordesE", phraseSon:"violon", soloGuitare:"electric", soloSon:"saturee", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"fingerReel", basseHauteurReelle:true, %s,   /* v1963 : un tour = une histoire */
name:"La phrygien b4 — Do ou Do# ? (Échelle majeure harm. 6/7)", tempo:80, groove:"%s",
desc:"Une histoire par tour. Le violon demande, la guitare répond à côté. Puis ils se disputent : Do, non, Do# (corde de Sol, case 5 puis 6), jusqu'à La 7#9, qui a les deux. Silence : un doigt choisit. Alors ils jouent ensemble. Pour improviser : La phrygien b4 partout (La Si♭ Do Do# Mi Fa Sol). Laisse ta question en l'air, tais-toi, puis réponds en repartant de ta dernière note.",
phrase:%s,
phrase2:%s,
phrase3:%s,
chords:[%s]}'''%(ID,K,NIV,VI,j(ph[0]),j(ph[1]),j(ph[2]),',\n'.join(ch))
i=s.index('{id:"metal-deux-tierces"'); k=fin_grille(s,i); assert s[k]==','; a=s.rindex(',',0,i); s=s[:a]+s[k:]   # les deux tierces : retirée
i=s.index('{id:"%s"'%ID); s=s[:i]+OG+s[fin_grille(s,i):]
s=rep(s,'\nmetalSix:{label:','''
metalSilence:{label:"🤘 Metal, sans batterie", kit:"metal", drum:{kick:[],snare:[],hihat:[]}, guitar:{mode:"strum",hits:[[0,.9]]}},   // v1963
metalDispute:{label:"🤘 Metal pressé", kit:"metal", drum:{kick:[[0,1],[.75,.6],[1.5,.7],[2,1],[2.75,.6],[3.5,.7]],snare:[[1,.9],[3,1]],hihat:[[0,.5],[.5,.4],[1,.5],[1.5,.4],[2,.5],[2.5,.4],[3,.5],[3.5,.45]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalCri:{label:"🤘 Metal, quatre coups", kit:"metal", drum:{kick:[[0,1],[.5,1],[1,1],[1.5,1],[2,1]],snare:[[0,.7],[.5,.8],[1,.9],[1.5,1],[2,1]],hihat:[[2,.7]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalFin:{label:"🤘 Metal, un coup", kit:"metal", drum:{kick:[[0,1]],snare:[],hihat:[[0,.7]]}, guitar:{mode:"strum",hits:[[0,.9]]}},
metalSix:{label:''')
s=rep(s,'metalGrave metalSix gallop','metalGrave metalSix metalDispute metalCri metalFin metalSilence gallop'); s=rep(s,'metalSix:"guitar", gallop:"guitar",','metalSix:"guitar", metalDispute:"guitar", metalCri:"guitar", metalFin:"guitar", metalSilence:"guitar", gallop:"guitar",')
s=rep(s,'["metalSix","Metal 6/8","deux fois trois croches"]','["metalSix","Metal 6/8","deux fois trois croches"],["metalDispute","Metal pressé","croches serrées"]')
# moteur : le niveau de la nappe et des chœurs par accord
s=rep(s,'function _nappeForce(gr){ if(!gr || (typeof gr.nappeDb!=="number" && typeof gr.nappeDebutDb!=="number")) return 1; const db=(gr.nappeDb||0)+','function _nappeAccDb(c){ return c && typeof c.nappeDb==="number" ? c.nappeDb : 0; }   // v1963 : nappeDb d\'un accord, en plus de celui de la grille ; les chœurs le suivent\nfunction _nappeForce(gr){ if(!gr || (typeof gr.nappeDb!=="number" && typeof gr.nappeDebutDb!=="number")) return 1; const db=(_nappeAccordIdx>=0 && gr.chords ? _nappeAccDb(gr.chords[_nappeAccordIdx%gr.chords.length]) : 0)+(gr.nappeDb||0)+')
s=rep(s,'const pk=CHOEUR_GAIN[y]*0.3*(i===0?0.8:1);','const pk=CHOEUR_GAIN[y]*0.3*(i===0?0.8:1)*Math.pow(10,_nappeAccDb(gridChord)/20);')
s,n=re.subn(r'\n\["(?:%s|metal-deux-tierces)","v[^\n]*\],[^\n]*'%ID,'',s); print('nouveautés retirées :',n)
s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["%s","v1963 : La phrygien b4 — Do ou Do# ?, une question, une dispute, un accord : violon et guitare (Metal)"],   // v1963\n'%ID)
s=rep(s,'>v1962 · 30/12</div>','>v1963 · 30/12</div>')
open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
