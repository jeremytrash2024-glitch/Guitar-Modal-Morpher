# v1563 — « Un arpège, six accords » : Mi m7 (Mi Sol Si Ré) immobile, les accords changent son sens ; sax et guitare un accord chacun
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
ARP={4,7,11,2}
#  nom, doigté, gamme, fondamentale (pc), notes attendues (pc)
A=[("Cmaj7","x-3-5-4-5-x","C:0",0,{0,4,7,11}),
   ("Am7","5-x-5-5-5-x","A:5",9,{9,0,4,7}),
   ("Fmaj7","x-x-3-5-5-5","F:3",5,{5,9,0,4}),
   ("Dm9","x-5-3-5-5-x","D:1",2,{2,5,0,4}),
   ("G13","3-x-3-4-5-x","G:4",7,{7,11,5,4}),
   ("Em7","x-7-5-7-5-x","E:2",4,{4,7,2})]
for nm,v,s,r,pcs in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
    assert {m%12 for m in ms}==pcs,(nm,[m%12 for m in ms])
    assert f[4]=='5', ("le Mi case 5 corde de Si",nm)
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3 and min(fr)>1, nm
# Solo (guitare) : tour 1 sur les accords 2, 4, 6 ; tour 2 sur 1, 3, 5. Sax : l'inverse.
S1={1:[[0.5,"B4",1],[1.5,"G4",.5],[2,"E4",.5],[2.5,"D5",1.25,"vib"]],
    3:[[0,"E4",1.5,"vib"],[1.5,"G4",.5],[2,"B4",1.5,"vib"]],
    5:[[0,"E4",.5],[.5,"G4",.5],[1,"B4",.5],[1.5,"D5",.5],[2,"B4",.5],[2.5,"G4",.5],[3,"E4",1,"vib"]]}
S2={0:[[0.5,"D5",1],[1.5,"B4",.5],[2,"G4",.5],[2.5,"B4",1.25,"vib"]],
    2:[[0,"G4",.5],[.5,"D5",.5],[1,"B4",2.5,"vib"]],
    4:[[0,"B4",.5],[.5,"G4",.5],[1,"D5",1],[2,"E4",2,"vib"]]}
P1={0:[["E4",0,1.5],["G4",1.5,.5],["B4",2,.5],["D5",2.5,1.25,"vib"]],
    2:[["G4",0,.5],["E4",.5,.5],["G4",1,.5],["B4",1.5,2,"vib"]],
    4:[["D5",0,.5],["B4",.5,.5],["G4",1,.5],["E4",1.5,2,"vib"]]}
P2={1:[["E4",0,1],["B4",1,1],["D5",2,2,"vib"]],
    3:[["G4",.5,.5],["B4",1,.5],["D5",1.5,.5],["E5",2,1.75,"vib"]],
    5:[["D5",0,1],["B4",1,.5],["G4",1.5,.5],["E4",2,2,"vib"]]}
for d in (S1,S2):
    for k,ev in d.items():
        for e in ev: assert mid(e[1])%12 in ARP and 62<=mid(e[1])<=74 and e[0]+e[2]<=4, (k,e)   # position VII : Ré4 à Ré5
for d in (P1,P2):
    for k,ev in d.items():
        for e in ev: assert mid(e[0])%12 in ARP and e[1]+e[2]<=4, (k,e)
assert set(S1)&set(P1)==set() and set(S2)&set(P2)==set() and set(S1)|set(P1)==set(range(6)) and set(S2)|set(P2)==set(range(6))
seen=set()
for d in (S1,S2):
    for ev in d.values(): k=json.dumps(ev); assert k not in seen; seen.add(k)
for d in (P1,P2):
    for ev in d.values(): k=json.dumps(ev); assert k not in seen; seen.add(k)
glob=lambda d:[[n,4*k+b,du]+x for k in sorted(d) for n,b,du,*x in d[k]]
def basse(i):
    r=A[i][3]; nr=A[(i+1)%6][3]; dlt=(nr-r)%12; dlt=dlt-12 if dlt>6 else dlt
    return [[0,12,2],[2,19,1],[3,12+dlt-1,1]]
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",arpJoue:"Em7",position:7,beats:4,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:%s}'%(nm,v,s,J(basse(i)),J(S1.get(i,[])),J(S2.get(i,[]))) for i,(nm,v,s,r,pcs) in enumerate(A))
grille=('{id:"jz-arpege-immobile", fondamentale:"nom", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:4, soloDb:9, basseDb:-2.5, rythmeDb:11,   /* v1563 : mesuré bande téléphone — Solo −22,6, sax −23,4, rythmique −25, basse −22,8 */  root:"C", scale:"C:0", lecons:{voicings:2, harmonique:3, immobile:2},   // v1563 — Jérémy (01/12), après Jack Gardiner : un seul arpège (Mi m7), six accords ; 6 accords, ballade 66, sax et guitare un accord chacun (ses choix)\n'
 'name:"Un arpège, six accords — Mi m7 ne bouge pas",\n'
 'tempo:66, groove:"jazz",\n'
 'desc:"Le geste : un seul arpège du début à la fin, Mi m7 (Mi Sol Si Ré), en position VII ; sous les six accords, le Mi reste case 5 sur la corde de Si. Ce sont les accords qui renomment l\'arpège : 3-5-7-9 sur Do maj7, 5-7-9-11 sur La m7, 7-9-#11-13 sur Fa maj7, 9-11-13-R sur Ré m9, 6-R-3-5 sur Sol 13 (la tierce en dessous), R-3-5-7 sur Mi m7. Le sax et la guitare se répondent, un accord chacun. Pour improviser : ne joue que Mi m7, et finis chaque phrase sur la note qui colore l\'accord.",\n'
 'phrase:'+J(glob(P1))+', phrase2:'+J(glob(P2))+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-deux-noms-un-accord"'; assert t.count('\n'+a)==1
i=t.index('\n'+a)+1; prev=t[i-80:i]; t=t[:i]+grille+t[i:]; E.append({'old_text':prev+a,'new_text':prev+grille+a})
a2='const NOUVEAUTES=[\n'; ln='["jz-arpege-immobile","nouvelle v1563 : un arpège, six accords (Mi m7 ne bouge pas)"],   // v1563\n'
assert t.count(a2)==1; t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1563.json','w'),ensure_ascii=False)
print("ok",len(E)); print(grille)
