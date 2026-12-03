# v1582 — leçon 4 : « L'accent qui glisse » (fus-accent-glisse). Mi m7 (3 mesures) – Do maj7 (3 mesures), Fusion droite 90.
# La guitare joue UN seul arpège (Mi m7 : Mi Sol Si Ré) sur les deux accords, en cellules de 3 croches accentuées sur leur 1re note :
# l'accent retombe sur le temps tous les 3 temps (24 croches par accord = 8 cellules, donc chaque accord recommence sur le temps).
# Sax en notes longues, au même niveau. Choix de Jérémy (03/12) : Fusion, 90, Mi m7 x-7-9-7-8-x, Do maj7 8-x-9-9-8-x.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
A=[("Em7","x-7-9-7-8-x","E:5","E G B D"),("Cmaj7","8-x-9-9-8-x","C:3","C E G B")]
for nm,v,s,cn in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']; assert {m%12 for m in ms}==pcs(cn),nm
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3, nm
L=["B3","D4","E4","G4","B4","D5","E5"]          # l'arpège de Mi m7 dans la position (cases 7 à 12)
up=lambda k:[L[k],L[k+1],L[k+2]]                 # cellule qui monte, partant de la k-ième note
dn=lambda k:[L[k],L[k-1],L[k-2]]                 # cellule qui descend
MONTE=[up(0),up(1),up(2),up(3)]; DESC=[dn(6),dn(5),dn(4),dn(3)]
def cell2solo(cells):
    out=[]
    for c,cell in enumerate(cells):
        for j,n in enumerate(cell): out.append([c*1.5+j*0.5,n,0.5]+(["fort"] if j==0 else []))
    return out
V1={0:cell2solo(MONTE+DESC), 1:cell2solo(DESC+MONTE)}
V2={0:cell2solo(DESC+MONTE[::-1]), 1:cell2solo(MONTE[::-1]+DESC)}
for V in (V1,V2):
    for i,ev in V.items():
        assert len(ev)==24 and ev[-1][0]+ev[-1][2]==12,(i,len(ev))
        for k,e in enumerate(ev):
            assert mid(e[1])%12 in pcs("E G B D") and 59<=mid(e[1])<=76,e
            assert (("fort" in e[3:]) == (k%3==0)),(k,e)
        temps=[e[0] for e in ev if "fort" in e[3:]]; assert sum(1 for b in temps if b==int(b))==4,temps   # sur 8 accents, 4 tombent sur un temps (tous les 3 temps)
vus=[json.dumps(ev) for V in (V1,V2) for ev in V.values()]; assert len(vus)==len(set(vus))
# sax : deux notes tenues par accord, les mêmes sur les deux accords — Sol et Si (3 et 5 de Mi m7, puis 5 et 7 de Do maj7) ; tour 2 : Mi et Ré (R et 7, puis 3 et 9)
S1=[["G4",1,5],["B4",7,5],["G4",13,5],["B4",19,5]]; S2=[["E5",1,5],["D5",7,5],["E5",13,5],["D5",19,5]]
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",arpJoue:"Em7",position:9,beats:12,voicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}'%(nm,v,s,J(V1[i]),J(V2[i])) for i,(nm,v,s,cn) in enumerate(A))
grille=('{id:"fus-accent-glisse", lecons:{immobile:2}, fondamentale:"nom", root:"E", scale:"E:5", voix:"guitar", guitare:"electric", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:SAXDB, soloDb:SOLODB, rythmeDb:RYDB, basseSon:"fingerReel", basseHauteurReelle:true,   // v1582 — Jérémy (03/12), leçon d\'arpèges 4 sur 5 : Fusion, 90, ses doigtés ; un seul arpège, l\'accent qui glisse\n'
 'name:"L\'accent qui glisse — un arpège, des groupes de 3",\n'
 'tempo:90, groove:"fusionDroit",\n'
 'desc:"Le geste : Mi m7 puis Do maj7, trois mesures chacun, la main dans les cases 7 à 9. La guitare ne joue qu\'un arpège, Mi m7 (Mi Sol Si Ré), sur les deux accords, en croches groupées par 3 : la 1re note de chaque groupe est appuyée. Un appui sur deux tombe sur un temps, l\'autre à contretemps, et jamais sur le même temps de la mesure : le 1, puis le 4, puis le 3, puis le 2. Chaque accord repart sur le 1. Sur Do maj7, les mêmes notes deviennent 3-5-7-9. Le sax tient deux notes. Pour improviser : prends 3 notes de l\'arpège, répète-les en croches et laisse l\'appui tourner.",\n'
 'phrase:'+J(S1)+', phrase2:'+J(S2)+',\n'
 'chords:['+ch+']},\n')
SAX,SOLO,RY=sys.argv[3],sys.argv[4],sys.argv[5]; grille=grille.replace("SAXDB",SAX).replace("SOLODB",SOLO).replace("RYDB",RY)
a='{id:"fus-just-two-of-us"'; rep(a,grille+a)
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-accent-glisse","nouvelle v1582 : l\'accent qui glisse (leçon d\'arpèges)"],   // v1582\n')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1582.json','w'),ensure_ascii=False)
print("ok",len(E)); print(J(V1[0]))
