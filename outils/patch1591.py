# v1591 — « La tierce en dessous » refaite (Jérémy, 03/12) : II-V-I en Do puis en Fa, 2 mesures par accord ; la grille est écrite deux fois
# (12 accords) : 1re moitié = arpèges DESSOUS (6-R-3-5), 2e moitié = arpèges DESSUS (3-5-7-9), la guitare sur tous les accords ;
# au tour suivant la guitare se tait et le sax chante sur les 12 accords (rien de haché). Basse écrite qui bouge, harmoniques baissées.
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
NOMS=['Do','Do#','Ré','Ré#','Mi','Fa','Fa#','Sol','Sol#','La','La#','Si']
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
lst=lambda s:[(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()]
DO=pcs("C D E F G A B"); FA=pcs("F G A A# C D E")
#        nom    doigté          gamme   notes          arp dessous  notes         arp dessus   notes        gamme du sax
A=[("Dm7","x-5-7-5-6-x","D:1","D F A C",   "Bm7b5","B D F A",   "Fmaj7","F A C E",   DO),
   ("G7","3-x-3-4-3-x","G:4","G B D F",    "Em7","E G B D",     "Bm7b5","B D F A",   DO),
   ("C6/9","x-3-2-2-3-3","C:0","C E A D G","Am7","A C E G",     "Em7","E G B D",     DO),
   ("Gm7","3-x-3-3-3-x","G:1","G A# D F",  "Em7b5","E G A# D",  "Bbmaj7","A# D F A", FA),
   ("C7","x-3-5-3-5-x","C:4","C E G A#",   "Am7","A C E G",     "Em7b5","E G A# D",  FA),
   ("Fmaj7","x-x-3-5-5-5","F:0","F A C E", "Dm7","D F A C",     "Am7","A C E G",     FA)]
for nm,v,s,cn,*_ in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']; assert {m%12 for m in ms}==pcs(cn),nm
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3,nm
GD={0:[[0,"B3",1],[1,"D4",.5],[1.5,"F4",.5],[2,"A4",1.5,"vib"],[3.5,"F4",.5],[4,"D4",1],[5,"F4",.5],[5.5,"A4",.5],[6,"B4",2,"vib"]],
    1:[[.5,"D4",.5],[1,"E4",.5],[1.5,"G4",.5],[2,"B4",2,"vib"],[4,"G4",.5],[4.5,"E4",.5],[5,"D4",1],[6,"E4",2,"vib"]],
    2:[[0,"A3",1],[1,"C4",.5],[1.5,"E4",.5],[2,"G4",1],[3,"A4",1,"vib"],[4.5,"G4",.5],[5,"E4",1],[6,"A4",2,"vib"]],
    3:[[.5,"E4",.5],[1,"G4",.5],[1.5,"A#4",.5],[2,"D5",2,"vib"],[4,"A#4",.5],[4.5,"G4",.5],[5,"E4",1],[6,"D4",2,"vib"]],
    4:[[0,"A4",1.5,"vib"],[1.5,"G4",.5],[2,"E4",.5],[2.5,"C4",.5],[3,"E4",1],[4,"G4",.5],[4.5,"A4",.5],[5,"C5",1],[6,"A4",2,"vib"]],
    5:[[.5,"C4",.5],[1,"D4",.5],[1.5,"F4",.5],[2,"A4",2,"vib"],[4,"C5",1],[5,"A4",.5],[5.5,"F4",.5],[6,"D4",2,"vib"]]}
GU={0:[[0,"C4",.5],[.5,"E4",.5],[1,"F4",1],[2,"A4",2,"vib"],[4,"C5",.5],[4.5,"A4",.5],[5,"F4",1],[6,"E4",2,"vib"]],
    1:[[.5,"B3",.5],[1,"D4",.5],[1.5,"F4",.5],[2,"A4",2,"vib"],[4.5,"F4",.5],[5,"D4",.5],[5.5,"F4",.5],[6,"B3",2,"vib"]],
    2:[[0,"E4",.5],[.5,"G4",.5],[1,"B4",1],[2,"D5",2,"vib"],[4,"B4",1],[5,"G4",.5],[5.5,"B4",.5],[6,"D5",2,"vib"]],
    3:[[.5,"A#3",.5],[1,"D4",.5],[1.5,"F4",.5],[2,"A4",2,"vib"],[4,"A#4",1],[5,"A4",.5],[5.5,"F4",.5],[6,"D4",2,"vib"]],
    4:[[0,"E4",1],[1,"G4",.5],[1.5,"A#4",.5],[2,"D5",1.5,"vib"],[3.5,"A#4",.5],[4,"G4",1],[5,"E4",.5],[5.5,"G4",.5],[6,"A#4",2,"vib"]],
    5:[[.5,"E4",.5],[1,"G4",.5],[1.5,"A4",.5],[2,"C5",2,"vib"],[4,"A4",1],[5,"E4",1],[6,"G4",2,"vib"]]}
for G,col in ((GD,5),(GU,7)):
    for i,ev in G.items():
        for e in ev: assert mid(e[1])%12 in pcs(A[i][col]) and 57<=mid(e[1])<=74 and e[0]+e[2]<=8,(A[i][0],e)
        assert all(abs(mid(ev[k+1][1])-mid(ev[k][1]))<=7 for k in range(len(ev)-1)),(A[i][0],"saut")
S=[["A4",0,1],["C5",1,1],["D5",2,2,"vib"],["E5",4.5,.5],["F5",5,1],["C5",6,1],["D5",7,1],
   ["B4",8,1.5,"vib"],["C5",9.5,.5],["D5",10,1],["F5",11,1],["D5",12,.5],["C5",12.5,.5],["B4",13,1],["G4",14,2,"vib"],
   ["A4",16.5,.5],["C5",17,1],["E5",18,2,"vib"],["D5",20,1],["C5",21,1],["A4",22,2,"vib"],
   ["A#4",24,1],["D5",25,1],["F5",26,1.5,"vib"],["E5",27.5,.5],["D5",28,1],["C5",29,1],["A#4",30,2,"vib"],
   ["G4",32.5,.5],["A#4",33,1],["C5",34,1],["E5",35,1],["C5",36,1],["D5",37,.5],["A#4",37.5,.5],["G4",38,2,"vib"],
   ["A4",40,1],["C5",41,1],["F5",42,2,"vib"],["E5",44,1],["C5",45,1],["A4",46,2,"vib"],
   ["F5",48,1.5,"vib"],["E5",49.5,.5],["D5",50,1],["C5",51,1],["A4",52,1],["C5",53,1],["D5",54,2,"vib"],
   ["F5",56.5,.5],["E5",57,.5],["D5",57.5,.5],["B4",58,1.5,"vib"],["D5",59.5,.5],["G5",60,2],["F5",62,2,"vib"],
   ["E5",64,1],["G5",65,2,"vib"],["E5",67,1],["D5",68,1],["C5",69,1],["E5",70,2,"vib"],
   ["D5",72.5,.5],["F5",73,1.5,"vib"],["E5",74.5,.5],["D5",75,1],["A#4",76,1],["A4",77,1],["G4",78,2,"vib"],
   ["E5",80,1],["D5",81,.5],["C5",81.5,.5],["A#4",82,1.5,"vib"],["C5",83.5,.5],["E5",84,1],["G5",85,1],["E5",86,2,"vib"],
   ["F5",88,1],["E5",89,1],["C5",90,1],["A4",91,1],["C5",92,1],["F5",93,3,"vib"]]
for n,b,d,*x in S:
    k=int(b//8); i=k%6; cn=pcs(A[i][3])
    assert mid(n)%12 in A[i][8] and 57<=mid(n)<=79 and b+d<=8*(k+1),(n,b)
    if b%2==0: assert mid(n)%12 in cn,(A[i][0],"temps fort sax",n,b)
vus=[json.dumps(x) for G in (GD,GU) for x in G.values()]; assert len(vus)==len(set(vus))
# basse écrite, hauteur réelle : R(2) 5 8 | 3 5 x approche (demi-ton sous la fondamentale suivante)
base=lambda i:28+((lst(A[i][3])[0]-4)%12)
LO,HI=28,55
R=[]
for k in range(12):
    i=k%6; c=[m for m in (base(i),base(i)+12) if m+12<=HI] or [base(i)]
    R.append(min(c,key=lambda m:abs(m-(R[-1] if R else 38))))
def ligne(k):
    i=k%6; r=R[k]; iv=[(q-lst(A[i][3])[0])%12 for q in lst(A[i][3])]; t3=r+[x for x in iv if x in (3,4)][0]; t5=r+[x for x in iv if x in (7,6,8)][0]
    cible=R[(k+1)%12]; ap=cible-1
    tons=sorted({r+o*12+x for o in (-1,0,1) for x in iv if LO<=r+o*12+x<=HI})
    xs=[m for m in tons if m not in (ap,) and abs(m-ap)<=7 and abs(m-t5)<=7 and m!=t5]
    x=min(xs,key=lambda m:abs(m-(t5+ap)/2)) if xs else t3
    L=[(r,2),(t5,1),(r+12 if r+12<=HI else t3,1),(t3,1),(t5,1),(x,1),(ap,1)]
    b=0; out=[]
    for m,d in L:
        assert LO-1<=m<=HI+2,(A[i][0],m); out.append([b,m-base(i),d]); b+=d
    for (m1,_),(m2,_) in zip(L,L[1:]): assert abs(m2-m1)<=12,(A[i][0],L)
    return out,[m for m,_ in L]
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
SAX,SOLO,BAS=sys.argv[3],sys.argv[4],sys.argv[5]
chs=[]; lignes=[]
for k in range(12):
    i=k%6; nm,v,s=A[i][0],A[i][1],A[i][2]; aj=A[i][4] if k<6 else A[i][6]; G=GD if k<6 else GU
    bl,abs_=ligne(k); lignes.append(" ".join(NOMS[m%12]+str(m//12-1) for m in abs_))
    chs.append('{name:"%s",arpJoue:"%s",position:3,beats:8,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:[]}'%(nm,aj,v,s,J(bl),J(G[i])))
grille=('{id:"jz-tierce-dessous", nappeAccord:true, choeurLarge:true, fondamentale:"nom", basseHauteurReelle:true, basseHarmoniques:-24, basseDb:'+BAS+', soloAuto:true, soloTour2Muet:true, soloGuitare:"electric", soloSon:"claire", phraseAuto:true, phraseSon:"sax", phraseDb:'+SAX+', soloDb:'+SOLO+', rythmeDb:15, root:"C", scale:"C:0", lecons:{voicings:2, harmonique:3},   // v1577 — leçon 2 ; v1591 : II-V-I en Do puis en Fa, dessous puis dessus à la guitare, puis le sax ; basse écrite (choix de Jérémy)\n'
 'name:"La tierce en dessous — puis au-dessus",\n'
 'tempo:76, groove:"jazz",\n'
 'desc:"Le geste : Ré m7, Sol 7, Do 6/9, puis Sol m7, Do 7, Fa maj7 (la même cadence une quarte au-dessus), deux mesures chacun, joués deux fois. 1re fois, la guitare part une tierce sous la fondamentale (6-R-3-5) : Si m7♭5, Mi m7, La m7, Mi m7♭5, La m7, Ré m7. 2e fois, une tierce au-dessus (3-5-7-9) : Fa maj7, Si m7♭5, Mi m7, Si♭ maj7, Mi m7♭5, La m7. Puis le sax chante sur toute la grille. Pour improviser : choisis ton côté à chaque accord, dessous pour adoucir, dessus pour ouvrir.",\n'
 'phrase:[], phrase2:'+J(S)+',\n'
 'chords:['+",\n".join(chs)+']},\n')
i0=t.index('{id:"jz-tierce-dessous"'); i1=t.index('\n{id:"',i0)+1
E.append({'old_text':t[i0:i1],'new_text':grille}); t=t[:i0]+grille+t[i1:]
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1591.json','w'),ensure_ascii=False)
print("ok"); print("\n".join(f"{A[k%6][0]:6s} {l}" for k,l in enumerate(lignes)))
