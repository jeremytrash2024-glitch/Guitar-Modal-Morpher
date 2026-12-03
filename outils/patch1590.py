# v1590 — jz-basse-immobile, Solo réécrit (Jérémy : « le solo sonne bizarre » : haché, exercice, notes qui frottent, son de la guitare).
# Un tour chacun : la guitare (électrique claire) chante tout le 1er tour, le sax tout le 2e. Une mélodie, pas des arpèges :
# notes longues, pas conjoints, et sur les temps 1 et 3 seulement des notes de l'accord ou le La/Mi de la basse ; aucune note
# à un demi-ton d'une note de l'accord tenue sur un temps fort.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
DOR=pcs("A B C D E F# G")
CH=[("Am7","A C E G"),("Bm7","B D F# A"),("Cmaj7","C E G B"),("D7","D F# A C"),("Em7","E G B D"),("F#m7b5","F# A C E"),("Gmaj7","G B D F#")]
G={0:[[0,"E4",1.5],[1.5,"G4",.5],[2,"A4",2,"vib"],[4.5,"C5",.5],[5,"B4",.5],[5.5,"A4",.5],[6,"E4",2,"vib"]],
   1:[[.5,"F#4",.5],[1,"A4",1],[2,"D5",2,"vib"],[4.5,"E5",.5],[5,"D5",.5],[5.5,"B4",.5],[6,"A4",2,"vib"]],
   2:[[.5,"G4",.5],[1,"A4",.5],[1.5,"C5",.5],[2,"E5",2,"vib"],[4.5,"D5",.5],[5,"C5",.5],[5.5,"A4",.5],[6,"G4",2,"vib"]],
   3:[[.5,"F#4",.5],[1,"A4",1],[2,"D5",1.5,"vib"],[3.5,"C5",.5],[4,"A4",1],[5,"F#4",1],[6,"A4",2,"vib"]],
   4:[[0,"G4",.5],[.5,"B4",.5],[1,"E5",3,"vib"],[4,"D5",1],[5,"B4",.5],[5.5,"D5",.5],[6,"E5",2,"vib"]],
   5:[[.5,"C5",.5],[1,"A4",1],[2,"E5",1.5,"vib"],[3.5,"D5",.5],[4,"C5",1],[5,"A4",.5],[5.5,"F#4",.5],[6,"A4",2,"vib"]],
   6:[[0,"B4",1],[1,"D5",1],[2,"E5",.5],[2.5,"D5",.5],[3,"B4",1],[4,"A4",3,"vib"]]}
S=[["A4",0,1],["C5",1,1],["E5",2,1.5,"vib"],["D5",3.5,.5],["C5",4,1],["B4",5,1],["A4",6,2,"vib"],
   ["D5",8.5,1],["F#5",9.5,1.5,"vib"],["E5",11,1],["D5",12,1],["A4",13,1],["B4",14,2,"vib"],
   ["C5",16.5,.5],["E5",17,1],["G5",18,2,"vib"],["E5",20,1],["D5",21,.5],["C5",21.5,.5],["E5",22,2,"vib"],
   ["F#5",24.5,1],["E5",25.5,.5],["D5",26,1.5,"vib"],["C5",27.5,.5],["A4",28,2],["D5",30,2,"vib"],
   ["E5",32.5,.5],["G5",33,1.5,"vib"],["F#5",34.5,.5],["E5",35,1],["D5",36,1],["B4",37,1],["E5",38,2,"vib"],
   ["C5",40.5,.5],["E5",41,1],["F#5",42,1.5,"vib"],["E5",43.5,.5],["C5",44,1],["A4",45,1],["C5",46,2,"vib"],
   ["D5",48,1],["B4",49,1],["D5",50,.5],["E5",50.5,.5],["D5",51,1],["B4",52,1],["A4",53,3,"vib"]]
def verif(evs,glob):
    for e in evs:
        n,b,d=(e[0],e[1],e[2]) if glob else (e[1],e[0],e[2])
        i=int(b//8) if glob else None
        assert mid(n)%12 in DOR,(n,b)
    return True
for i,ev in G.items():
    ok=pcs(CH[i][1])|{9,4}
    for k,e in enumerate(ev):
        b,n,d=e[0],e[1],e[2]; assert mid(n)%12 in DOR and 62<=mid(n)<=76 and b+d<=8,(CH[i][0],e)
        if b in (0,2,4,6): assert mid(n)%12 in ok,(CH[i][0],"temps fort",e)
        if d>=1.5: assert all(min((mid(n)-c)%12,(c-mid(n))%12)!=1 for c in pcs(CH[i][1])) or mid(n)%12 in pcs(CH[i][1]),(CH[i][0],"tenue qui frotte",e)
    assert all(abs(mid(ev[k+1][1])-mid(ev[k][1]))<=7 for k in range(len(ev)-1)),(CH[i][0],"saut")
for n,b,d,*x in S:
    i=int(b//8); ok=pcs(CH[i][1])|{9,4}
    assert mid(n)%12 in DOR and 57<=mid(n)<=79 and b+d<=8*(i+1),(n,b)
    if (b%8) in (0,2,4,6): assert mid(n)%12 in ok,(CH[i][0],"temps fort sax",n,b)
    if d>=1.5: assert mid(n)%12 in pcs(CH[i][1]) or all(min((mid(n)-c)%12,(c-mid(n))%12)!=1 for c in pcs(CH[i][1])),(CH[i][0],"tenue sax",n)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:90],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
i0=t.index('{id:"jz-basse-immobile"'); i1=t.index('\n{id:"',i0); bloc=t[i0:i1]
# en-tête : un tour chacun, guitare électrique claire
h0=bloc[:bloc.index('soloAuto:true,')+len('soloAuto:true,')]
SOLODB,SAXDB=sys.argv[3],sys.argv[4]
import re
nb=bloc.replace('soloAuto:true,','soloAuto:true, soloTour2Muet:true, soloGuitare:"electric", soloSon:"claire",',1)
nb=re.sub(r'phraseDb:[-0-9.]+, soloDb:[-0-9.]+,','phraseDb:%s, soloDb:%s,'%(SAXDB,SOLODB),nb,1)
nb=re.sub(r'phrase:\[\[.*?\]\], phrase2:\[\[.*?\]\],','phrase:[], phrase2:'+J(S)+',',nb,1,flags=re.S)
nb=nb.replace("La guitare joue une phrase dans l'arpège de l'accord, le sax lui répond avec les notes de La dorien, jamais ensemble.","Au 1er tour, la guitare chante une mélodie ; au 2e, c'est le sax. Sur les temps forts, toujours une note de l'accord.")
for i,(nm,cn) in enumerate(CH):
    m=re.search(r'(\{name:"%s",position:\d+,basseLigne:\[\[.*?\]\],beats:8,voicing:"[^"]+",scale:"[^"]+",)soloEcrit:\[\[.*?\]\],soloEcrit2:\[\[.*?\]\]\}'%re.escape(nm),nb,flags=re.S)
    assert m,nm
    nb=nb[:m.start()]+m.group(1)+'soloEcrit:'+J(G[i])+',soloEcrit2:[]}'+nb[m.end():]
assert 'arpège de l\'accord, le sax' not in nb
E.append({'old_text':bloc,'new_text':nb}); t=t[:i0]+nb+t[i1:]
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1590.json','w'),ensure_ascii=False); print("ok")
