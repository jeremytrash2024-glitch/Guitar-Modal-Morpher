# v1568 — « Le mineur devient dominante » : II-V-i en La mineur, puis Am6 devient D9 (même forme, la basse passe de La à Ré) → Sol. Jazz, bossa 120, Solo en arpèges de la quinte (choix de Jérémy, 02/12)
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
#  nom, temps, doigté, gamme, notes de l'accord, arpège joué, notes de l'arpège, basse
A=[("Bm7b5",4,"x-x-3-4-3-5","B:6","F B D A","Fmaj7","F A C E",[[0,12,1.5],[1.5,18,.5],[2,18,2]]),
   ("E7alt",4,"x-5-6-5-6-x","E:melodicMinor:6","D G# C F","Dm7b5","D F G# C",[[0,12,1.5],[1.5,20,.5],[2,20,2]]),
   ("Am9",4,"5-x-5-5-5-7","A:5","A G C E B","Em7","E G B D",[[0,12,1.5],[1.5,19,.5],[2,19,2]]),
   ("Am6",4,"5-x-4-5-5-x","A:1","A F# C E","Em7","E G B D",[[0,12,1.5],[1.5,19,.5],[2,19,2]]),
   ("D9",4,"x-5-4-5-5-x","D:4","D F# C E","Am7","A C E G",[[0,12,1.5],[1.5,19,.5],[2,19,2]]),
   ("Gmaj7",4,"3-x-4-4-3-x","G:3","G F# B D","Dmaj7","D F# A C#",[[0,12,1.5],[1.5,19,.5],[2,19,2]]),
   ("G6/9",8,"3-x-2-2-3-3","G:3","G E A D","Dmaj7","D F# A C#",[[0,12,1.5],[1.5,19,.5],[2,19,2],[4,12,1.5],[5.5,19,.5],[6,19,2]])]
for nm,b,v,s,cn,aj,an,bl in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
    assert {m%12 for m in ms}==pcs(cn),(nm,sorted(m%12 for m in ms))
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3 and min(fr)>1, nm
# 8 mesures : b0 Am7, b1 D9, b2 Gmaj7, b3 G6, b4 Dm9, b5 G7alt, b6-b7 C6/9. Tour 1 : guitare sur les mesures paires, sax sur les impaires ; tour 2 : l'inverse.
BAR=[0,1,2,3,4,5,6,6]; DEB=[0,4,8,12,16,20,24,24]
G1={0:[[0,"F4",.5],[.5,"A4",.5],[1,"C5",.5],[1.5,"E5",1.5,"vib"],[3,"C5",1]],
    2:[[0,"B4",1],[1,"G4",.5],[1.5,"E4",.5],[2,"G4",.5],[2.5,"D5",1.5,"vib"]],
    4:[[0,"E4",.5],[.5,"G4",.5],[1,"A4",.5],[1.5,"C5",2.5,"vib"]],
    6:[[0,"D5",.5],[.5,"C#5",.5],[1,"A4",.5],[1.5,"F#4",2.5,"vib"]]}
G2={1:[[0,"F4",.5],[.5,"G#4",.5],[1,"C5",.5],[1.5,"D5",.5],[2,"C5",2,"vib"]],
    3:[[.5,"D5",.5],[1,"B4",.5],[1.5,"G4",.5],[2,"E4",.5],[2.5,"B4",1.5,"vib"]],
    5:[[0,"C#5",.5],[.5,"D5",.5],[1,"A4",.5],[1.5,"F#4",.5],[2,"A4",2,"vib"]],
    7:[[0,"F#4",1],[1,"A4",1],[2,"D5",2,"vib"]]}
S1={1:[["D5",0,.5],["G#4",.5,.5],["F4",1,.5],["G#4",1.5,.5],["C5",2,2,"vib"]],
    3:[["E5",0,.5],["D5",.5,.5],["B4",1,.5],["G4",1.5,.5],["E4",2,2,"vib"]],
    5:[["C#5",0,1.5,"vib"],["A4",1.5,.5],["F#4",2,.5],["A4",2.5,1.5,"vib"]],
    7:[["A4",.5,.5],["C#5",1,.5],["D5",1.5,.5],["F#5",2,2,"vib"]]}
S2={0:[["A4",0,1],["C5",1,1],["E5",2,2,"vib"]],
    2:[["B4",0,.5],["D5",.5,.5],["E5",1,.5],["G5",1.5,2.5,"vib"]],
    4:[["G4",0,.5],["A4",.5,.5],["C5",1,.5],["E5",1.5,.5],["C5",2,2,"vib"]],
    6:[["F#5",0,1],["D5",1,.5],["C#5",1.5,.5],["A4",2,2,"vib"]]}
for d,isg in ((G1,1),(G2,1),(S1,0),(S2,0)):
    for k,ev in d.items():
        ap=pcs(A[BAR[k]][6])
        for e in ev:
            n,b0,du=(e[1],e[0],e[2]) if isg else (e[0],e[1],e[2])
            assert mid(n)%12 in ap and b0+du<=4,(k,e)
            if isg: assert 62<=mid(n)<=76,(k,e)
assert set(G1)|set(S1)==set(range(8)) and not set(G1)&set(S1) and set(G2)|set(S2)==set(range(8)) and not set(G2)&set(S2)
vus=[json.dumps(ev) for d in (G1,G2,S1,S2) for ev in d.values()]; assert len(vus)==len(set(vus))
glob=lambda d:[[n,DEB[k]+(4 if k==7 else 0)+b,du]+x for k in sorted(d) for n,b,du,*x in d[k]]
def solo(d,i):
    out=[]
    for k in sorted(d):
        if BAR[k]==i: out+=[[e[0]+(4 if k==7 else 0)]+e[1:] for e in d[k]]
    return out
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",arpJoue:"%s",position:4,beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:%s}'%(nm,aj,b,v,s,J(bl),J(solo(G1,i)),J(solo(G2,i))) for i,(nm,b,v,s,cn,aj,an,bl) in enumerate(A))
grille=('{id:"jz-mineur-devient-dominante", fondamentale:"nom", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:5.5, soloDb:8, basseDb:-3.5, rythmeDb:19,   /* v1568 : mesuré bande téléphone, même équilibre que jz-sol-change-de-role — rythmique bossa −20,8, sax −21,7, basse −22,1, Solo −22,4 */ root:"A", scale:"A:5", lecons:{voicings:2, harmonique:3, immobile:2},   // v1568 — suite de jz-sol-change-de-role ; choix de Jérémy (02/12) : le mineur devient dominante, arpèges de la quinte, bossa 120\n'
 'name:"Le mineur devient dominante — Am6 = D9",\n'
 'tempo:120, groove:"bossa",\n'
 'desc:"Le geste : II-V-i en La mineur, puis ta main garde la forme de Am6 et seule la basse passe de La (corde de Mi) à Ré (corde de La) : c\'est D9, qui mène à Sol. On monte d\'une quarte. Pour improviser, un arpège sur la quinte de chaque accord (5-7-9-11) : Bm7♭5 → Fmaj7, E7alt → Dm7♭5 (la quinte est altérée, on part de la ♭7), Am9 et Am6 → Em7, D9 → Am7, Gmaj7 et G6/9 → Dmaj7 (le Do# lydien).",\n'
 'phrase:'+J(glob(S1))+', phrase2:'+J(glob(S2))+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-deux-noms-un-accord"'; assert t.count('\n'+a)==1
i=t.index('\n'+a)+1; prev=t[i-80:i]; t=t[:i]+grille+t[i:]; E.append({'old_text':prev+a,'new_text':prev+grille+a})
a2='const NOUVEAUTES=[\n'; ln='["jz-mineur-devient-dominante","nouvelle v1568 : le mineur devient dominante (Am6 = D9), en bossa"],   // v1568\n'
assert t.count(a2)==1; t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1568.json','w'),ensure_ascii=False)
print("ok",len(E))
