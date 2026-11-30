# v1559 — « Becker — le sweep qui garde la main » : sweeping sur 3 cordes (5 quand il faut), un tour chacun guitare / shakuhachi, la flûte en vert
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}; N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN={'E':40,'A':45,'D':50,'G':55,'B':59,'e':64}
def nf(s,f): m=OPEN[s]+f; return N[m%12]+str(m//12-1)
r=lambda x:round(x,3)
def sweep3(c):   # 4 notes : 3 cordes en montée, la 4e (Mi aiguë) au-dessus ; triolets
    n=[nf(s,f) for s,f in c]; T=1/3; ev=[]
    for b,seq in ((0,[0,1,2]),(1,[3,2,1]),(2,[0,1,2])):
        for k,i in enumerate(seq): ev.append([r(b+k*T),n[i],0.333])
    ev.append([3,n[3],1,"vib"]); return ev
def sweep5(c):   # 5 ou 6 notes : montée et descente en doubles croches, remontée en triolet, note tenue
    n=[nf(s,f) for s,f in c]; L=len(n); ev=[]
    seq=list(range(L))+([4,3] if L==6 else [3,2,1])   # 8 doubles croches : montée entière, redescente
    for k,i in enumerate(seq): ev.append([r(k*0.25),n[i],0.25])
    for k,i in enumerate([2,3,4]): ev.append([r(2+k/3),n[i],0.333])
    ev.append([3,n[5] if L==6 else n[3],1,"vib"]); return ev   # sur Mi : finir sur le Sol#, la sensible
G=[  # nom, doigté rythmique, gamme, position, sweep (corde, case)
 ("Am","5-7-7-5-x-x","A:harmonicMinor:0",5,sweep3([('G',5),('B',5),('e',5),('e',8)])),
 ("Dm7","x-5-7-5-6-x","D:harmonicMinor:3",5,sweep3([('G',7),('B',6),('e',5),('e',8)])),
 ("G#dim7","4-x-3-4-3-x","E:harmonicMinor:4",4,sweep3([('G',7),('B',6),('e',4),('e',7)])),
 ("E","0-2-2-1-x-x","E:harmonicMinor:4",4,sweep3([('G',4),('B',5),('e',4),('e',7)])),
 ("Am","5-7-7-5-x-x","A:5",5,sweep5([('A',7),('D',7),('G',5),('B',5),('e',5),('e',8)])),
 ("G","3-5-5-4-x-x","G:4",7,sweep3([('G',7),('B',8),('e',7),('e',10)])),
 ("F","1-3-3-2-x-x","F:3",5,sweep3([('G',5),('B',6),('e',5),('e',8)])),
 ("E","0-2-2-1-x-x","E:harmonicMinor:4",7,sweep5([('A',7),('D',9),('G',9),('B',9),('e',7)])),
]
PC={"Am":[9,0,4],"Dm7":[2,5,9,0],"G#dim7":[8,11,2,5],"E":[4,8,11],"G":[7,11,2],"F":[5,9,0]}
for nm,v,s,pos,ev in G:
    for e in ev: assert mid(e[1])%12 in PC[nm],(nm,e)
fl=[["E5",0,2],["C5",2,1],["A4",3,0.75],["D5",4,2.5,"vib"],["F5",6.5,1.25],["D5",8,1.5],["B4",9.5,0.5],["G#4",10,1.75,"vib"],["B4",12,1.5],["G#4",13.5,0.5],["E4",14,1.75],
    ["A4",16,1],["C5",17,1],["E5",18,1.75,"vib"],["D5",20,2],["B4",22,1.75],["C5",24,1.5],["A4",25.5,0.5],["F4",26,1.75],["G#4",28,1],["B4",29,1],["G#4",30,2,"vib"]]
SC=[0,2,4,5,7,8,11]   # La mineur harmonique (+ Fa et Sol naturels du 2e bloc)
for x in fl:
    k=int(x[1]//4); assert mid(x[0])%12 in PC[G[k][0]], ("flûte hors accord",x)
ch=",\n".join('{name:"%s",position:%d,beats:4,voicing:"%s",scale:"%s",soloEcrit:%s}'%(nm,pos,v,s,json.dumps(ev,ensure_ascii=False,separators=(",",":"))) for nm,v,s,pos,ev in G)
grille=('{id:"metal-becker-sweep", fondamentale:"nom", nappeAccord:true, basseDb:-1.5, riff:[[0.0,"f",1,0],[0.5,"f",1,1],[1.0,"f",1,2],[1.5,"f",1,3],[2.0,"f",1,2],[2.5,"f",1,1],[3.0,"f",1,2],[3.5,"f",1,3]], chugGain:0.12, soloAuto:true, soloTour2Muet:true, phraseAuto:true, phraseSon:"shakuhachi", phraseDb:2, intro:1, soloSon:"saturee", rythmeDb:11, soloDb:7, lecons:{harmonique:2, voicings:2},   // v1559 — Jérémy (30/11) : sweeping à la Jason Becker, un tour guitare, un tour shakuhachi (en vert sur le manche) ; 3 cordes, 5 seulement quand il faut\n'
 'root:"A", scale:"A:harmonicMinor:0", name:"Becker — le sweep qui garde la main", tempo:76, groove:"ballad",\n'
 'desc:"Le geste : sweep sur trois cordes (Sol, Si, Mi aiguë), un seul coup de médiator qui « tombe » à travers les cordes, puis remonte. Le haut ne bouge presque pas : sur La m et Ré m7, la Mi aiguë garde les cases 5 et 8, seules Sol et Si changent ; sur Sol# dim7 et Mi, c\'est l\'inverse, les cases 4 et 7 restent. Deuxième moitié : la descente La m – Sol – Fa – Mi, ouverte et fermée par un sweep sur cinq cordes (depuis la La, case 7), le seul moment où la main doit couvrir tout l\'accord. À travailler lentement : une note à la fois, chaque doigt se lève dès que la suivante sonne (pas d\'accord plaqué). Au 2e tour, la guitare se tait et le shakuhachi chante la mélodie, en vert sur le manche : joue avec lui, en tenant les notes.",\n'
 'phrase:[], phrase2:'+json.dumps(fl,ensure_ascii=False,separators=(",",":"))+',\n'
 'chords:['+ch+']},\n')
a='{id:"metal-megadeth-mi"'; assert t.count('\n'+a)==1
i=t.index('\n'+a)+1; prevline=t[i-80:i]
t=t[:i]+grille+t[i:]; E.append({'old_text':prevline+a,'new_text':prevline+grille+a})
o='const c=document.createElementNS("http://www.w3.org/2000/svg","circle");c.setAttribute("cx",cx);c.setAttribute("cy",cy);c.setAttribute("r","11");c.setAttribute("fill","#ff6fb1");c.setAttribute("stroke","#ffc4df");c.setAttribute("stroke-width","2.5");'
n='const _fl=(_phraseSonGrille==="shakuhachi");   // v1559 : la flûte en vert, le sax en rose\nconst c=document.createElementNS("http://www.w3.org/2000/svg","circle");c.setAttribute("cx",cx);c.setAttribute("cy",cy);c.setAttribute("r","11");c.setAttribute("fill",_fl?"#3ed67a":"#ff6fb1");c.setAttribute("stroke",_fl?"#b6f5cc":"#ffc4df");c.setAttribute("stroke-width","2.5");'
assert t.count(o)==1; t=t.replace(o,n); E.append({'old_text':o,'new_text':n})
o='tx.setAttribute("fill","#2a0f1c");'; assert t.count(o)==1
n='tx.setAttribute("fill",_fl?"#0b2a15":"#2a0f1c");'; t=t.replace(o,n); E.append({'old_text':o,'new_text':n})
a2='const NOUVEAUTES=[\n'; ln='["metal-becker-sweep","nouvelle v1559 : Becker, le sweep qui garde la main (flûte en vert)"],   // v1559\n'
t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1559.json','w'),ensure_ascii=False)
print("ok", len(E))
