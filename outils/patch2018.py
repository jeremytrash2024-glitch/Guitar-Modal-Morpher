# python3 outils/patch2018.py [base v2017] — v2018 : quatre Funk réécrites (Jérémy : « Après le son n'est pas aussi bon et certaines grilles ont des accords farfelues » ; planches A à O ; il choisit : supprimer F, commencer par le Funk), sur le modèle de « Une seule fois, le Ré# ».
# K Funk 7#9 psychédélique : les trois doigts de Ré 7#9 sont ceux de La♭ 13, seule la basse change. M Groove funk : le Fa# (corde de Si, case 7) tient sous quatre accords, puis monte d'une case. N dim7 : la basse monte l'escalier, case par case. O film noir : un doigt descend la corde de Ré, cases 7 6 5 4, et le Fa arrive avec Ré m6.
# F « Just The Two Of Us (néo-soul) » supprimée, l'autre version (fus-just-two-of-us) reste. Les six validées (jusqu'à La lydien b3) sortent de la liste « À écouter ».
import sys,re,json,os; sys.path.insert(0,'outils')
from recette import *
from patch2014 import P,RR,n1,n2,n3,n4,n5
BS=json.load(open('outils/basses2018.json')) if os.path.exists('outils/basses2018.json') else {}
E4=[("n1","n3"),("n2","n5"),("n3","n4"),("n5","n1"),("n4","n2")]; NN=dict(n1=n1,n2=n2,n3=n3,n4=n4,n5=n5)
# basse : r = fondamentale jouée, q = l'autre note, x = une troisième (2e tour), a = la note qui mène à l'accord suivant (toutes dans l'accord ou sa gamme)
def b4(t,r,q,x,a): f=lambda *l:[[round(t+u,2),n,d] for u,n,d in l]; return f((0,r,1.2),(1.75,r,.25),(2.5,q,.8),(3.5,a,.4)),f((0,r,.7),(.75,r,.25),(1.75,r,.25),(2.5,q,.4),(3,x,.4),(3.5,a,.4))
def b8(r,q,x,a): u1,u2=b4(0,r,q,x,r); v1=[[4,r,1.2],[5.75,r,.25],[6.5,x,.4],[7.5,a,.4]]; v2=[[4,r,.7],[4.75,r,.25],[5.75,q,.25],[6.5,x,.4],[7,q,.4],[7.5,a,.4]]; return u1+v1,u2+v2
G={}
G["fk-hendrix"]=dict(nom="Funk 7#9 psychédélique — les mêmes trois doigts, deux basses",t=92,root="D",K="D:1",lec="dominantes:2, couleurs:2",o1="sggsggssg",o2="gssgssggs",
 desc="Le geste : Ré 7#9, puis la descente d'une case à la fois, Si♭, La, La♭, Sol. Sur La♭ 13, tes trois doigts du haut sont exactement ceux de Ré 7#9 : seule la basse a changé. Pour improviser : Ré dorien, ou la penta mineure de Ré, sur Ré 7#9 et Sol 13. Dans la descente, vise la note du haut, corde de Si : Sol, Fa, Fa, Mi.",
 A=[("D7#9","x-5-4-5-6-x",8,"D:1",38,0,-2,-5,-2,"0 D5 .5|.75 F5 .25|1 D5 .5|1.5 C5 .5|2 D5 1.5 v|4 A4 .5|4.5 C5 .5|5 D5 .5|5.5 F5 2 v","0 D5 .25|.25 F5 .25|.5 G5 .5|1 A5 .5|1.5 C6 .5|2 A5 1.5 v|4 G5 .5|4.5 A5 .5|5 C6 .5|5.5 D6 2 v"),
  ("C9","x-3-2-3-3-x",4,"C:4",36,0,-5,4,0,".5 G5 .5|1 E5 .5|1.5 D5 .5|2 E5 1.6 v","0 D5 .5|.5 E5 .5|1 G5 .5|1.5 E5 2 v"),
  ("D7#9","x-5-4-5-6-x",4,"D:1",38,0,-5,-2,-2,"0 C5 .5|.5 A4 .5|1 C5 .5|1.5 D5 2 v","0 F5 .5|.5 D5 .5|1 C5 .5|1.5 F5 2 v"),
  ("D7#9","x-5-4-5-6-x",8,"D:1",38,0,-5,-2,-2,"0 F5 .5|.75 D5 .25|1 F5 .5|1.5 G5 .5|2 A5 1.5 v|4 G5 .5|4.5 F5 .5|5 D5 .5|5.5 C5 2 v","0 C6 .5|.5 A5 .5|1 F5 .5|1.5 A5 .5|2 C6 1.5 v|4 D6 .5|4.5 C6 .5|5 A5 .5|5.5 F5 2 v"),
  ("Bb13","6-x-6-7-8-x",4,"A#:melodicMinor:3",34,0,4,7,0,".5 D5 .5|1 F5 .5|1.5 G5 2 v","0 F5 .5|.5 G5 .5|1 F5 .5|1.5 D5 2 v"),
  ("A7#5","5-x-5-6-6-x",4,"A:melodicMinor:6",33,0,4,8,0,"0 G5 .5|.5 F5 .5|1 C#5 .5|1.5 F5 2 v",".5 C#5 .5|1 D#5 .5|1.5 F5 2 v"),
  ("Ab13","4-x-4-5-6-x",4,"G#:melodicMinor:3",32,0,4,-2,0,".5 D#5 .5|1 C5 .5|1.5 F5 2 v","0 F5 .5|.5 G#5 .5|1 A#5 .5|1.5 C6 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,4,-2,5,"0 F5 .5|.5 D5 .5|1 B4 .5|1.5 E5 2 v","0 D6 .5|.5 B5 .5|1 G5 .5|1.5 B5 2 v"),
  ("D7#9","x-5-4-5-6-x",8,"D:1",38,0,-2,-5,-2,"0 D5 .5|.5 F5 .5|1 D5 .5|1.5 C5 .5|2 D5 3 v","0 A5 .5|.5 F5 .5|1 D5 .5|1.5 C5 .5|2 D5 3 v")])
G["fk-fusion-alt"]=dict(nom="Groove funk en Mi — le Fa# tient, puis lâche",t=108,root="E",K="E:4",lec="dominantes:3, lydien:2, immobile:1",o1="sgsgssg",o2="gsgsggs",
 desc="Le geste : le Fa#, corde de Si, case 7, ne bouge pas sous Mi 9, La 13, Do maj7#11 et Si 7. Au tout dernier moment, ce doigt monte d'une case : Fa# devient Sol, et Si 7#5 pousse vers Mi. Pour improviser : Mi mixolydien, La mixolydien, Do lydien, puis Si phrygien dominant. Tiens le Fa# partout, et monte sur Sol avec l'accord.",
 A=[("E9","x-7-6-7-7-x",8,"E:4",28,0,7,10,7,".5 B4 .5|1 D5 .5|1.5 F#5 2 v|4 E5 .5|4.75 D5 .25|5 B4 .5|5.5 D5 2 v","0 F#5 .5|.5 E5 .5|1 F#5 .5|1.5 D6 2 v|4 B5 .5|4.5 G#5 .5|5 F#5 .5|5.5 E5 2 v"),
  ("A13","5-x-5-6-7-x",8,"A:4",33,0,4,-5,-3,".5 E5 .5|1 G5 .5|1.5 F#5 2 v|4 A5 .5|4.5 G5 .5|5 E5 .5|5.5 C#5 2 v","0 C#5 .5|.5 E5 .5|1 F#5 .5|1.5 G5 2 v|4 F#5 .5|4.5 E5 .5|5 C#5 .5|5.5 A4 2 v"),
  ("E9","x-7-6-7-7-x",8,"E:4",28,0,7,10,10,"0 E5 .5|.5 F#5 .5|1 G#5 .5|1.5 F#5 2 v|4 D5 .5|4.5 E5 .5|5 F#5 .5|5.5 G#5 2 v","0 B4 .25|.25 D5 .25|.5 E5 .25|.75 F#5 .25|1 G#5 .5|1.5 B5 .5|2 D6 1.5 v|4 C#6 .5|4.5 B5 .5|5 G#5 .5|5.5 F#5 2 v"),
  ("Cmaj7#11","8-x-9-9-7-x",8,"C:3",36,0,4,-1,0,".5 G5 .5|1 E5 .5|1.5 F#5 2 v|4 G5 .5|4.5 B5 .5|5 A5 .5|5.5 E5 2 v","0 G5 .5|.5 F#5 .5|1 G5 .5|1.5 B4 2 v|4 D5 .5|4.5 E5 .5|5 G5 .5|5.5 F#5 2 v"),
  ("B7","7-x-7-8-7-x",4,"B:4",35,0,-2,4,0,".5 D#5 .5|1 E5 .5|1.5 F#5 2 v","0 B5 .5|.5 A5 .5|1 F#5 .5|1.5 D#5 2 v"),
  ("B7#5","7-x-7-8-8-x",4,"B:harmonicMinor:4",35,0,4,-4,-8,"0 F#5 .5|.5 G5 .5|1 A5 .5|1.5 G5 2 v","0 F#5 .5|.5 G5 .5|1 B5 .5|1.5 D#6 2 v"),
  ("E9","x-7-6-7-7-x",8,"E:4",28,0,7,10,7,"0 G#5 .5|.5 F#5 .5|1 E5 .5|1.5 D5 .5|2 F#5 1.5 v|4 B4 .5|4.5 D5 .5|5 E5 2.4 v","0 E5 .5|.5 G#5 .5|1 F#5 .5|1.5 E5 .5|2 D5 1.5 v|4 B4 .5|4.5 D5 .5|5 E5 2.4 v")])
G["fk-col-dim7"]=dict(nom="🎨 dim7 — le pont chromatique",t=94,root="C",K="C:0",lec="couleurs:1, diminue:1, basses:1",o1="ssggssggsgsg",o2="ggssggssgsgs",
 desc="Le geste : la basse monte d'une case à chaque accord sur la corde de La, 3, 4, 5, 6, 7 : Do, Do#, Ré, Ré#, Mi. Les deux diminués ne sont que des marches entre deux accords stables. Pour improviser : Do majeur sur les accords stables, et les notes du diminué lui-même quand il passe : Do# Mi Sol Si♭, puis Ré# Fa# La Do.",
 A=[("Cmaj7","x-3-5-4-5-x",4,"C:0",36,0,4,-5,0,".5 C5 .5|1 D5 .5|1.5 E5 2 v","0 G5 .5|.5 B5 .5|1 C6 .5|1.5 B5 2 v"),
  ("C#dim7","x-4-5-3-5-x",4,"C#:harmonicMinor:6",37,0,3,-3,0,"0 E5 .5|.5 D5 .5|1 C#5 .5|1.5 E5 2 v","0 A#5 .5|.5 G5 .5|1 E5 .5|1.5 C#5 2 v"),
  ("Dm7","x-5-7-5-6-x",4,"D:1",38,0,3,-5,0,".5 D5 .5|1 E5 .5|1.5 F5 2 v","0 D5 .5|.5 F5 .5|1 G5 .5|1.5 A5 2 v"),
  ("D#dim7","x-6-7-5-7-x",4,"D#:harmonicMinor:6",39,0,3,-3,0,"0 F#5 .5|.5 E5 .5|1 D#5 .5|1.5 F#5 2 v","0 A5 .5|.5 F#5 .5|1 D#5 .5|1.5 C5 2 v"),
  ("Em7","x-7-9-7-8-x",4,"E:2",40,12,7,10,7,".5 E5 .5|1 F5 .5|1.5 G5 2 v","0 B4 .25|.25 D5 .25|.5 E5 .25|.75 G5 .25|1 B5 .5|1.5 D6 2 v"),
  ("A7#5","5-x-5-6-6-x",4,"A:harmonicMinor:4",33,0,4,-2,4,"0 A5 .5|.5 G5 .5|1 F5 .5|1.5 C#5 2 v","0 C#6 .5|.5 A#5 .5|1 G5 .5|1.5 F5 2 v"),
  ("Dm9","x-5-3-5-5-x",4,"D:1",38,0,3,-2,-5,"0 D5 .5|.5 F5 .5|1 A5 .5|1.5 C6 2 v","0 E5 .5|.5 F5 .5|1 G5 .5|1.5 E5 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,-2,4,4,"0 B5 .5|.5 A5 .5|1 F5 .5|1.5 E5 2 v","0 D5 .5|.5 B4 .5|1 D5 .5|1.5 F5 2 v"),
  ("Cmaj7","x-3-5-4-5-x",4,"C:0",36,0,4,-5,0,"0 E5 .5|.5 G5 .5|1 E5 .5|1.5 C5 2 v","0 E5 .5|.5 G5 .5|1 B5 .5|1.5 E6 2 v"),
  ("C#dim7","x-4-5-3-5-x",4,"C#:harmonicMinor:6",37,0,3,-3,0,".5 A#4 .5|1 C#5 .5|1.5 G5 2 v","0 E5 .5|.5 G5 .5|1 E5 .5|1.5 C#5 2 v"),
  ("Dm9","x-5-3-5-5-x",4,"D:1",38,0,3,-2,-5,"0 F5 .5|.5 E5 .5|1 D5 .5|1.5 C5 2 v","0 A5 .5|.5 C6 .5|1 A5 .5|1.5 F5 2 v"),
  ("G13","3-x-3-4-5-x",4,"G:4",31,0,-2,4,4,"0 B4 .5|.5 D5 .5|1 F5 .5|1.5 B5 2 v","0 E5 .5|.5 F5 .5|1 E5 .5|1.5 B4 2 v")])
G["fk-col-mmaj7"]=dict(nom="🎨 min(maj7) — couleur film noir",t=92,root="A",K="A:melodicMinor:0",lec="immobile:3, basses:1, couleurs:1, melodique:1",o1="ssggsggsgsg",o2="ggssgssgsgs",
 desc="Le geste : la même forme de La mineur, case 5, et un seul doigt qui descend la corde de Ré : cases 7, 6, 5, 4. La, Sol#, Sol, Fa#. La marche suivante, le Fa, arrive avec Ré m6. Pour improviser : La mineur, avec Sol# sur La m(maj7) et Fa# sur La m6 ; Ré dorien, puis Mi phrygien dominant. Pose-toi sur la note du doigt qui descend.",
 A=[("Am","5-x-7-5-5-x",4,"A:5",33,0,7,3,0,".5 E5 .5|1 C5 .5|1.5 A5 2 v","0 A4 .25|.25 C5 .25|.5 E5 .5|1 C6 .5|1.5 A5 2 v"),
  ("Am(maj7)","5-x-6-5-5-x",4,"A:harmonicMinor:0",33,0,3,7,0,"0 E5 .5|.5 C5 .5|1 B4 .5|1.5 G#5 2 v","0 B5 .5|.5 C6 .5|1 B5 .5|1.5 G#5 2 v"),
  ("Am7","5-x-5-5-5-x",4,"A:5",33,0,-2,3,-2,".5 E5 .5|1 C5 .5|1.5 G5 2 v","0 A5 .5|.5 G5 .5|1 E5 .5|1.5 G5 2 v"),
  ("Am6","5-x-4-5-5-x",4,"A:1",33,0,-3,3,3,"0 A5 .5|.5 E5 .5|1 D5 .5|1.5 F#5 2 v","0 E5 .5|.5 F#5 .5|1 A5 .5|1.5 F#5 2 v"),
  ("Dm6","x-5-3-4-3-x",8,"D:1",38,0,3,-3,3,"0 F5 .5|.5 D5 .5|1 B4 .5|1.5 F5 2 v|4 E5 .5|4.5 D5 .5|5 C5 .5|5.5 B4 2 v","0 D5 .25|.25 F5 .25|.5 A5 .5|1 B5 .5|1.5 D6 2 v|4 C6 .5|4.5 B5 .5|5 A5 .5|5.5 F5 2 v"),
  ("E7","x-7-6-7-5-x",4,"E:harmonicMinor:4",40,12,8,10,12,".5 B4 .5|1 D5 .5|1.5 G#5 2 v","0 E5 .5|.5 D5 .5|1 B4 .5|1.5 G#4 2 v"),
  ("E7b9","x-7-6-7-6-x",4,"E:harmonicMinor:4",40,12,8,10,4,"0 A5 .5|.5 G#5 .5|1 E5 .5|1.5 F5 2 v",".5 D5 .5|1 E5 .5|1.5 F5 2 v"),
  ("Am","5-x-7-5-5-x",4,"A:5",33,0,7,3,0,"0 E5 .5|.5 A4 .5|1 B4 .5|1.5 C5 2 v","0 E5 .5|.5 A5 .5|1 C6 .5|1.5 E6 2 v"),
  ("Am(maj7)","5-x-6-5-5-x",4,"A:harmonicMinor:0",33,0,3,7,0,"0 B4 .5|.5 C5 .5|1 G#4 .5|1.5 E5 2 v","0 E5 .5|.5 C5 .5|1 B4 .5|1.5 G#4 2 v"),
  ("Am7","5-x-5-5-5-x",4,"A:5",33,0,-2,3,-2,"0 D5 .5|.5 E5 .5|1 G5 .5|1.5 E5 2 v","0 G5 .5|.5 A5 .5|1 C6 .5|1.5 G5 2 v"),
  ("Am6","5-x-4-5-5-x",4,"A:1",33,0,-3,3,-3,"0 F#5 .5|.5 E5 .5|1 C5 .5|1.5 A4 2 v","0 F#5 .5|.5 E5 .5|1 D5 .5|1.5 C5 2 v")])
def texte(ID):
    g=G[ID]; ph=[[],[]]; ch=[]; t=0; k=0
    for i,(n,v,d,K,base,r,q,x,a,m1,m2) in enumerate(g['A']):
        so=[[],[]]
        for z,(m,o) in enumerate(((m1,g['o1'][i]),(m2,g['o2'][i]))):
            for y in P(m):
                assert y[0]+y[2]<=d+1e-6,(ID,i,y)
                if o=='s': ph[z].append([y[1],round(t+y[0],3)]+y[2:])
                else: so[z].append(y)
        b1,b2=(b8 if d==8 else lambda *w:b4(0,*w))(r,q,x,a); R=[E4[(k+u)%5] for u in range(d//4)]; k+=d//4
        ch.append('{name:"%s",beats:%d,voicing:"%s",scale:"%s",%sbasseLigne:%s,basseLigne2:%s,soloEcrit:%s,soloEcrit2:%s}'%(n,d,v,K,RR([NN[u] for u,_ in R],[NN[w] for _,w in R]),j(b1),j(b2),j(so[0]),j(so[1]))); t+=d
    bd=0; s_=0
    for c in g['A']:
        if s_>=16: break
        s_+=c[2]; bd+=1
    return '''{id:"%s", lecons:{%s}, root:"%s", scale:"%s", fondamentale:"nom", feel:"droit", intro:1, batterieDes:%d, voix:"nylon", echo:true, nappeAccord:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", soloAigu:true, phraseAuto:true, soloAuto:true, basseSon:"hofner", rythmeDb:12, basseDbSynth:12.6, basseSortieDb:%g, soloDb:8, phraseDb:7,   /* v2018 : réécrite */
name:"%s", tempo:%d, groove:"funkFusion",
desc:"%s",
phrase:%s,
phrase2:%s,
chords:[%s]}'''%(ID,g['lec'],g['root'],g['K'],bd,BS.get(ID,2),g['nom'],g['t'],g['desc'],j(ph[0]),j(ph[1]),',\n'.join(ch))
def oter(s,ID):   # retire une grille, sa virgule et ses réglages
    i=s.index('{id:"%s"'%ID); e=fin_grille(s,i); k=e
    while s[k] in ' \n\r\t': k+=1
    if s[k]==',': s=s[:i]+s[k+1:]
    else: a=s.rindex(',',0,i); s=s[:a]+s[e:]
    return re.sub(r'\n\s*(?:"%s":[-\d.]+,|\["%s","[^\n]*\],[^\n]*)'%(ID,ID),'',s)
if __name__=='__main__':
    s=lire(sys.argv[1]) if len(sys.argv)>1 else lire()
    for ID in G:
        i=s.index('{id:"%s"'%ID); s=s[:i]+texte(ID)+s[fin_grille(s,i):]; s,n=re.subn(r'\n"%s":[-\d.]+,'%ID,'',s); s=re.sub(r'\n\s*\["%s","v[^\n]*\],[^\n]*'%ID,'',s); print(ID,sum(c[2] for c in G[ID]['A']),'temps,',len(G[ID]['desc']),'signes, volumes auto retirés',n)
    s=rep(s,'const NOUVEAUTES=[\n','const NOUVEAUTES=[\n'+''.join('["%s","v2018 : %s (Funk, réécrite)"],   // v2018\n'%(x,G[x]['nom'].replace('"','')) for x in G))
    a=s.index('const REFAITES="')+16; b=s.index('"',a); V="fus-mmaj7-tiroirs-la fus-bright-lydian fus-gardiner-cm-tour fus-gardiner-neosoul-re fus-echmel-lydien-dom fus-echhmaj-lydien-b3 fus-two-of-us".split(); L=[x for x in s[a:b].split() if x not in V and x not in G]; s=s[:a]+' '.join(list(G)+L)+s[b:]; print('À écouter :',len(L)+4)
    s=oter(s,"fus-two-of-us"); print('reste de F :',s.count('"fus-two-of-us"'))
    s=rep(s,'>v2017 · 01/01</div>','>v2018 · 02/01</div>'); open('essai/complet.html','w',encoding='utf-8').write(s); print('ok')
