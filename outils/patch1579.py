# v1579 — leçon 3 : « La basse ne bouge pas » (jz-basse-immobile). Pédale de La à la basse (champ pedale:"A"),
# au-dessus La dorien qui monte : La m7 – Si m7 – Do maj7 – Ré 7, 2 mesures chacun, 66. La guitare joue l'arpège sur tous les accords,
# le sax tient des notes longues en fond. Choix de Jérémy (03/12) : doigtés 5-x-5-5-5-x / 7-x-7-7-7-x / 8-x-9-9-8-x / x-5-7-5-7-x.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
DOR=pcs("A B C D E F# G")
A=[("Am7","5-x-5-5-5-x","A:1","A C E G"),("Bm7","7-x-7-7-7-x","B:2","B D F# A"),
   ("Cmaj7","8-x-9-9-8-x","C:3","C E G B"),("D7","x-5-7-5-7-x","D:4","D F# A C")]
for nm,v,s,cn in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
    assert {m%12 for m in ms}==pcs(cn) and pcs(cn)<=DOR,(nm,sorted(m%12 for m in ms))
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3 and min(fr)>=5 and max(fr)<=9, nm
# tour 1 : arpège qui monte, puis la note de couleur tenue (sur le La de la basse : Si m7 → Fa# = 6 dorienne, Do maj7 → Si = 9, Ré 7 → Ré = 4)
V1={0:[[0,"A3",1],[1,"C4",1],[2,"E4",1],[3,"G4",1],[4,"A4",2.5,"vib"],[6.5,"G4",.5],[7,"E4",1]],
    1:[[0,"B3",1],[1,"D4",1],[2,"F#4",1],[3,"A4",1],[4,"B4",1],[5,"A4",.5],[5.5,"F#4",2.5,"vib"]],
    2:[[0,"C4",1],[1,"E4",1],[2,"G4",1],[3,"B4",3,"vib"],[6,"G4",.5],[6.5,"E4",1.5]],
    3:[[0,"D4",1],[1,"F#4",1],[2,"A4",1],[3,"C5",1],[4,"A4",.5],[4.5,"F#4",.5],[5,"D4",3,"vib"]]}
# tour 2 : l'arpège redescend, puis remonte vers une autre note tenue (Sol = ♭7, Si = 9, Si = 9 encore, Fa# = 6 dorienne)
V2={0:[[0,"G4",1],[1,"E4",1],[2,"C4",1],[3,"A3",1],[4,"C4",.5],[4.5,"E4",.5],[5,"G4",3,"vib"]],
    1:[[0,"A4",1],[1,"F#4",1],[2,"D4",1],[3,"B3",1],[4,"D4",.5],[4.5,"F#4",.5],[5,"B4",3,"vib"]],
    2:[[0,"B4",1],[1,"G4",1],[2,"E4",1],[3,"C4",1],[4,"E4",.5],[4.5,"G4",1],[5.5,"B4",2.5,"vib"]],
    3:[[0,"C5",1],[1,"A4",1],[2,"F#4",1],[3,"D4",1],[4,"F#4",.5],[4.5,"A4",.5],[5,"F#4",3,"vib"]]}
for V in (V1,V2):
    for i,ev in V.items():
        nm=A[i][0]; ap=pcs(A[i][3])
        for e in ev: assert mid(e[1])%12 in ap and 57<=mid(e[1])<=72,(nm,e)
        assert abs(sum(e[2] for e in ev)-8)<1e-9 and all(ev[k][0]+ev[k][2]==ev[k+1][0] for k in range(len(ev)-1)),(nm,"8 temps sans trou")
assert mid(V1[0][0][1])%12==9 and mid(V2[3][-1][1])%12==6   # part de La, finit sur Fa# (la sixte dorienne)
vus=[json.dumps(ev) for V in (V1,V2) for ev in V.values()]; assert len(vus)==len(set(vus))
# sax en fond : tour 1, une ligne qui monte avec les accords (Mi, Fa#, Sol, La) ; tour 2 : Do, Si, Si (la même note, fondamentale puis 7e), La
S1=[["E4",1,6.5],["F#4",9,6.5],["G4",17,6.5],["A4",25,6.5]]; S2=[["C5",1,6.5],["B4",9,6.5],["B4",17,6.5],["A4",25,6.5]]
for S in (S1,S2):
    for n,b0,du in S: assert mid(n)%12 in pcs(A[b0//8][3]) and b0%8+du<=8,(n,b0)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",position:6,beats:8,voicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}'%(nm,v,s,J(V1[i]),J(V2[i])) for i,(nm,v,s,cn) in enumerate(A))
grille=('{id:"jz-basse-immobile", pedale:"A", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:-1, soloDb:8.5, basseDb:-2.5, rythmeDb:15,   /* v1579 : réglages de jz-tierce-dessous v1578 (sax en fond) */ root:"A", scale:"A:1", lecons:{voicings:2, modal:2, immobile:2},   // v1579 — Jérémy (03/12), leçon 3 sur 5 : pédale à la basse seule, montée 8 mesures, 66, guitare + sax en fond, ses doigtés\n'
 'name:"La basse ne bouge pas — La dorien qui monte",\n'
 'tempo:66, groove:"jazz",\n'
 'desc:"Le geste : la basse tient La ; au-dessus, la main monte La m7, Si m7, Do maj7, Ré 7, puis revient. La guitare joue l\'arpège de chaque accord et tient la note qui frotte contre le La : Fa# sur Si m7 (la sixte dorienne), Si sur Do maj7 (la 9), Ré sur Ré 7. Au 2e tour, l\'arpège redescend. Le sax tient des notes longues en fond. Pour improviser : garde l\'oreille sur la basse et cherche, dans chaque arpège, la note qui change la couleur du La.",\n'
 'phrase:'+J(S1)+', phrase2:'+J(S2)+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-deux-noms-un-accord"'; rep(a,grille+a)
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["jz-basse-immobile","nouvelle v1579 : la basse ne bouge pas, La dorien qui monte (leçon d\'arpèges)"],   // v1579\n')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1579.json','w'),ensure_ascii=False)
print("ok",len(E))
