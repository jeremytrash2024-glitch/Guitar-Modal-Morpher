# v1560 — « Becker — le Si qui reste » : sweeps en Mi majeur, chaque sweep finit sur le même Si (Mi aiguë case 7) ; synthé à la Rudess au 2e tour, en violet
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}; N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN={'E':40,'A':45,'D':50,'G':55,'B':59,'e':64}
def nf(s,f): m=OPEN[s]+f; return N[m%12]+str(m//12-1)
r=lambda x:round(x,3); T=1/3
def sweep3(c, troisieme=(0,1,2), tenue=3):   # triolets : montée, redescente, montée, puis la note tenue
    n=[nf(s,f) for s,f in c]; ev=[]
    for b,seq in ((0,[0,1,2]),(1,[3,2,1]),(2,list(troisieme))):
        for k,i in enumerate(seq): ev.append([r(b+k*T),n[i],0.333])
    ev.append([3,n[tenue],1,"vib"]); return ev
def sweep5(c):   # Mi sur cinq cordes : montée entière et redescente en doubles croches, deux croches, le Si tenu
    n=[nf(s,f) for s,f in c]; ev=[]
    for k,i in enumerate([0,1,2,3,4,3,2,1]): ev.append([r(k*0.25),n[i],0.25])
    ev+= [[2.0,n[2],0.5],[2.5,n[3],0.5],[3,n[4],1,"vib"]]; return ev
SE=[('G',4),('B',5),('e',4),('e',7)]          # Mi : Si Mi Sol# Si
SB=[('G',8),('B',7),('e',7),('e',9)]          # Si/Ré# : Ré# Fa# Si Do# (la 9 monte, retombe sur Si)
SC=[('G',6),('B',5),('e',4),('e',7)]          # Do#m7 : Do# Mi Sol# Si
SA=[('G',6),('B',5),('e',5),('e',7)]          # La add9 : Do# Mi La Si
G=[("E","x-7-6-4-x-x","E:0",4,sweep3(SE)),
   ("B/D#","x-6-4-4-x-x","B:4",7,sweep3(SB,(0,1,3),2)),
   ("C#m7","x-4-6-6-5-x","C#:5",4,sweep3(SC)),
   ("Aadd9","x-x-7-6-5-x","A:3",5,sweep3(SA)),
   ("E/G#","x-x-6-4-5-x","E:0",4,sweep3(SE)),
   ("Aadd9","x-x-7-6-5-x","A:3",5,sweep3(SA)),
   ("B","x-2-4-4-x-x","B:4",7,sweep3(SB,(0,1,3),2)),
   ("E","x-7-6-4-x-x","E:0",7,sweep5([('A',7),('D',9),('G',9),('B',9),('e',7)]))]
PC={"E":[4,8,11],"B/D#":[11,3,6,1],"B":[11,3,6,1],"C#m7":[1,4,8,11],"Aadd9":[9,1,4,11],"E/G#":[4,8,11]}
for nm,v,s,pos,ev in G:
    for e in ev: assert mid(e[1])%12 in PC[nm],(nm,e)
    assert ev[-1][1]=="B4", nm   # le Si qui reste
sy=[["B4",0,1,"glissé"],["E5",1,1],["G#5",2,1.75,"vib"],["F#5",4,1.5],["D#5",5.5,0.5],["B4",6,1.75,"vib"],
    ["C#5",8,1],["E5",9,1],["G#5",10,1],["B5",11,1],["A5",12,1.5,"vib"],["E5",13.5,0.5],["C#5",14,1.75],
    ["G#4",16,0.5,"glissé"],["B4",16.5,0.5],["E5",17,1],["G#5",18,1.75,"vib"],["B5",20,1],["A5",21,1],["E5",22,1],["C#5",23,1],
    ["D#5",24,1],["F#5",25,1],["B5",26,1.75,"vib"],["G#5",28,1],["E5",29,1],["B4",30,2,"vib"]]
for x in sy:
    k=int(x[1]//4); assert mid(x[0])%12 in PC[G[k][0]], ("synthé hors accord",x)
ch=",\n".join('{name:"%s",position:%d,beats:4,voicing:"%s",scale:"%s",soloEcrit:%s}'%(nm,pos,v,s,json.dumps(ev,ensure_ascii=False,separators=(",",":"))) for nm,v,s,pos,ev in G)
grille=('{id:"metal-becker-si-reste", fondamentale:"nom", nappeAccord:true, basseDb:-1.5, riff:[[0.0,"f",1,0],[0.5,"f",1,1],[1.0,"f",1,2],[1.5,"f",1,3],[2.0,"f",1,2],[2.5,"f",1,1],[3.0,"f",1,2],[3.5,"f",1,3]], chugGain:0.12, soloAuto:true, soloTour2Muet:true, phraseAuto:true, phraseSon:"rudess", phraseDb:PHDB, intro:1, soloSon:"saturee", rythmeDb:RYDB, soloDb:SODB, lecons:{voicings:2, immobile:2},   // v1560 — Jérémy (30/11) : 2e sweep à la Becker, côté lumineux (Mi majeur) ; synthé à la Rudess au 2e tour ; rythmique cases 4 à 7 (son choix)\n'
 'root:"E", scale:"E:0", name:"Becker — le Si qui reste", tempo:76, groove:"ballad",\n'
 'desc:"Le geste : chaque sweep finit sur le même Si, Mi aiguë case 7, tenu avec vibrato. Il change de rôle sous tes doigts : quinte de Mi, fondamentale de Si, septième de Do# m, neuvième de La. Dessous, la basse descend Mi – Ré# – Do# – La, puis remonte Sol# – La – Si. Sur Si/Ré#, le sweep monte jusqu\'au Do# (case 9) et retombe sur le Si : la 9 qui se pose. Trois cordes partout, cinq seulement sur le dernier Mi, pour finir grand. Rythmique cases 4 à 7 : la main gauche ne quitte pas la zone du sweep. Au 2e tour, la guitare se tait et le synthé à la Rudess chante, en violet sur le manche.",\n'
 'phrase:[], phrase2:'+json.dumps(sy,ensure_ascii=False,separators=(",",":"))+',\n'
 'chords:['+ch+']},\n')
for k in ("PHDB","RYDB","SODB"): grille=grille.replace(k, sys.argv[3+("PHDB","RYDB","SODB").index(k)])
a='{id:"metal-megadeth-mi"'; assert t.count('\n'+a)==1
i=t.index('\n'+a)+1; prev=t[i-80:i]; t=t[:i]+grille+t[i:]; E.append({'old_text':prev+a,'new_text':prev+grille+a})
o='const _fl=(_phraseSonGrille==="shakuhachi");   // v1559 : la flûte en vert, le sax en rose\n'
n='const _fl=(_phraseSonGrille==="shakuhachi"), _sy=(_phraseSonGrille==="rudess");   // v1559 : la flûte en vert, le sax en rose ; v1560 : le synthé en violet\n'
assert t.count(o)==1; t=t.replace(o,n); E.append({'old_text':o,'new_text':n})
o='c.setAttribute("fill",_fl?"#3ed67a":"#ff6fb1");c.setAttribute("stroke",_fl?"#b6f5cc":"#ffc4df");'
n='c.setAttribute("fill",_fl?"#3ed67a":_sy?"#b07cff":"#ff6fb1");c.setAttribute("stroke",_fl?"#b6f5cc":_sy?"#ddc8ff":"#ffc4df");'
assert t.count(o)==1; t=t.replace(o,n); E.append({'old_text':o,'new_text':n})
o='tx.setAttribute("fill",_fl?"#0b2a15":"#2a0f1c");'; n='tx.setAttribute("fill",_fl?"#0b2a15":_sy?"#1d0f33":"#2a0f1c");'
assert t.count(o)==1; t=t.replace(o,n); E.append({'old_text':o,'new_text':n})
a2='const NOUVEAUTES=[\n'; ln='["metal-becker-si-reste","nouvelle v1560 : Becker, le Si qui reste (synthé en violet)"],   // v1560\n'
t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1560.json','w'),ensure_ascii=False)
print("ok", len(E))
