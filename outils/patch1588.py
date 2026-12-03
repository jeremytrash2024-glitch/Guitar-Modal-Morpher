# v1588 — « La basse ne bouge pas » améliorée (Jérémy, 03/12) : tout le dorien sur la pédale de La (7 accords, 2 mesures chacun, 14 mesures),
# basse corrigée (harmoniques de la contrebasse : la 5e harmonique du La1 faisait sonner un Do# contre le Do de tous les accords),
# Solo = l'arpège de l'accord en vraies phrases (1re mesure), sax = une mélodie qui répond (2e mesure), jamais ensemble.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
DOR=pcs("A B C D E F# G")
A=[("Am7","5-x-5-5-5-x","A:1","A C E G",4),("Bm7","7-x-7-7-7-x","B:2","B D F# A",6),("Cmaj7","8-x-9-9-8-x","C:3","C E G B",7),
   ("D7","x-5-7-5-7-x","D:4","D F# A C",5),("Em7","x-7-9-7-8-x","E:5","E G B D",7),("F#m7b5","x-9-10-9-10-x","F#:6","F# A C E",8),
   ("Gmaj7","x-10-12-11-12-x","G:0","G B D F#",10)]
for nm,v,s,cn,pos in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
    assert {m%12 for m in ms}==pcs(cn) and pcs(cn)<=DOR,nm
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3,nm
G1={0:[[0,"E4",.5],[.5,"G4",.5],[1,"A4",1],[2,"G4",.5],[2.5,"E4",.5],[3,"C4",1,"vib"]],
    1:[[0,"D4",.5],[.5,"F#4",.5],[1,"A4",.5],[1.5,"B4",.5],[2,"D5",.5],[2.5,"B4",.5],[3,"F#4",1,"vib"]],
    2:[[.5,"C4",.5],[1,"E4",.5],[1.5,"G4",.5],[2,"B4",2,"vib"]],
    3:[[0,"A4",.5],[.5,"F#4",.5],[1,"D4",.5],[1.5,"F#4",.5],[2,"A4",.5],[2.5,"C5",.5],[3,"D5",1,"vib"]],
    4:[[0,"B4",1],[1,"G4",.5],[1.5,"E4",.5],[2,"G4",.5],[2.5,"B4",.5],[3,"D5",1,"vib"]],
    5:[[0,"F#4",.5],[.5,"A4",.5],[1,"C5",.5],[1.5,"E5",1,"vib"],[2.5,"C5",.5],[3,"A4",.5],[3.5,"F#4",.5]],
    6:[[0,"D4",.5],[.5,"F#4",.5],[1,"G4",.5],[1.5,"B4",.5],[2,"D5",.5],[2.5,"B4",.5],[3,"F#4",1,"vib"]]}
G2={0:[[0,"A4",1.5,"vib"],[1.5,"G4",.5],[2,"E4",.5],[2.5,"C4",.5],[3,"E4",1]],
    1:[[.5,"B4",.5],[1,"A4",.5],[1.5,"F#4",.5],[2,"D4",.5],[2.5,"F#4",.5],[3,"B4",1,"vib"]],
    2:[[0,"G4",.5],[.5,"E4",.5],[1,"C4",1],[2,"E4",.5],[2.5,"G4",.5],[3,"B4",1,"vib"]],
    3:[[0,"C5",1,"vib"],[1,"A4",.5],[1.5,"F#4",.5],[2,"A4",.5],[2.5,"D4",.5],[3,"F#4",1,"vib"]],
    4:[[.5,"D5",.5],[1,"B4",.5],[1.5,"G4",.5],[2,"E4",1],[3,"B4",1,"vib"]],
    5:[[0,"E5",1,"vib"],[1,"C5",.5],[1.5,"A4",.5],[2,"F#4",.5],[2.5,"A4",.5],[3,"C5",1]],
    6:[[0,"F#4",1],[1,"G4",.5],[1.5,"B4",.5],[2,"D5",1,"vib"],[3,"B4",1]]}
S1=[["B4",4.5,.5],["C5",5,.5],["E5",5.5,2,"vib"], ["D5",12.5,.5],["E5",13,.5],["F#5",13.5,2,"vib"],
    ["E5",20.5,.5],["F#5",21,.5],["G5",21.5,1],["E5",22.5,1.5], ["F#5",28.5,.5],["E5",29,.5],["D5",29.5,2,"vib"],
    ["G5",36.5,.5],["F#5",37,.5],["E5",37.5,.5],["D5",38,2,"vib"], ["C5",44.5,.5],["D5",45,.5],["E5",45.5,1],["F#5",46.5,1.5,"vib"],
    ["G5",52.5,1],["F#5",53.5,.5],["D5",54,.5],["B4",54.5,1.5,"vib"]]
S2=[["E5",4,1],["D5",5,.5],["C5",5.5,2,"vib"], ["F#5",12,1],["E5",13,.5],["D5",13.5,2,"vib"],
    ["G5",20,1],["F#5",21,.5],["E5",21.5,.5],["B4",22,2,"vib"], ["F#5",28,.5],["A4",28.5,.5],["D5",29,1],["C5",30,2,"vib"],
    ["B4",36,.5],["D5",36.5,.5],["E5",37,1],["G5",38,2,"vib"], ["E5",44,.5],["C5",44.5,.5],["A4",45,1],["F#4",46,2,"vib"],
    ["D5",52,.5],["F#5",52.5,.5],["G5",53,1],["F#5",54,2,"vib"]]
for G in (G1,G2):
    for i,ev in G.items():
        for e in ev: assert mid(e[1])%12 in pcs(A[i][3]) and 57<=mid(e[1])<=76 and e[0]+e[2]<=4,(A[i][0],e)   # l'arpège, 1re mesure seulement
for S in (S1,S2):
    for n,b,d,*x in S:
        i=int(b)//8; assert mid(n)%12 in DOR and 57<=mid(n)<=79 and 4<=b%8 and b%8+d<=8,(n,b)
    for i in range(7):
        fin=[e for e in S if int(e[1])//8==i][-1]; assert mid(fin[0])%12 in pcs(A[i][3]),(A[i][0],fin)   # la phrase finit sur une note de l'accord
vus=[json.dumps(x) for G in (G1,G2) for x in G.values()]; assert len(vus)==len(set(vus))
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
SAX,SOLO,HB=sys.argv[3],sys.argv[4],sys.argv[5]
ch=",\n".join('{name:"%s",position:%d,beats:8,voicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}'%(nm,pos,v,s,J(G1[i]),J(G2[i])) for i,(nm,v,s,cn,pos) in enumerate(A))
grille=('{id:"jz-basse-immobile", nappeAccord:true, choeurLarge:true, pedale:"A", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:'+SAX+', soloDb:'+SOLO+', basseDb:'+sys.argv[6]+', basseHarmoniques:'+HB+', rythmeDb:15,   /* v1588 : harmoniques de basse baissées (le Do#, 5e harmonique du La1, frottait contre le Do) */ root:"A", scale:"A:1", lecons:{voicings:2, modal:2, immobile:2},   // v1579 — leçon 3 ; v1588 : tout le dorien (7 accords), Solo en phrases d\'arpège, sax qui répond (choix de Jérémy)\n'
 'name:"La basse ne bouge pas — tout le dorien sur La",\n'
 'tempo:66, groove:"jazz",\n'
 'desc:"Le geste : la basse tient La ; au-dessus, la main monte les sept accords de La dorien, deux mesures chacun : La m7, Si m7, Do maj7, Ré 7, Mi m7, Fa# m7♭5, Sol maj7. La guitare joue une phrase dans l\'arpège de l\'accord, le sax lui répond avec les notes de La dorien, jamais ensemble. Pour improviser : prends l\'arpège de l\'accord et finis sur la note qui colore le La.",\n'
 'phrase:'+J(S1)+', phrase2:'+J(S2)+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-basse-immobile"'; i=t.index(a); j=t.index('\n{id:"',i)+1
E.append({'old_text':t[i:j],'new_text':grille}); t=t[:i]+grille+t[j:]
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1588.json','w'),ensure_ascii=False); print("ok")
