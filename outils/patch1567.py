# v1567 — « Deux II-V-I, le Sol change de rôle » : les 7 accords de la capture de Jérémy (02/12), Jazz, swing 110, Solo en arpèges de la tierce
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
#  nom, temps, doigté, gamme, notes de l'accord, arpège joué, notes de l'arpège, basse
A=[("Am7",4,"5-x-5-5-5-x","A:1","A G C E","Cmaj7","C E G B",[[0,12,1],[1,15,1],[2,19,1],[3,16,1]]),
   ("D9",4,"x-5-4-5-5-5","D:4","D F# C E A","F#m7b5","F# A C E",[[0,12,1],[1,16,1],[2,19,1],[3,18,1]]),
   ("Gmaj7",4,"3-x-4-4-3-x","G:0","G F# B D","Bm7","B D F# A",[[0,12,1],[1,14,1],[2,16,1],[3,19,1]]),
   ("G6",4,"3-x-2-4-3-x","G:0","G E B D","Em7","E G B D",[[0,12,1],[1,16,1],[2,21,1],[3,20,1]]),
   ("Dm9",4,"x-x-3-5-5-5","D:1","F C E A","Fmaj7","F A C E",[[0,12,1],[1,15,1],[2,19,1],[3,18,1]]),
   ("G7alt",4,"x-x-3-4-4-4","G:melodicMinor:6","F B D# G#","Fm7b5","F G# B D#",[[0,12,1],[1,16,1],[2,20,1],[3,18,1]]),
   ("C6/9",8,"x-x-2-2-3-3","C:0","E A D G","Am7","A C E G",[[0,12,1],[1,16,1],[2,19,1],[3,21,1],[4,24,1],[5,21,1],[6,19,1],[7,20,1]])]
for nm,b,v,s,cn,aj,an,bl in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
    assert {m%12 for m in ms}==pcs(cn),(nm,sorted(m%12 for m in ms))
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3 and min(fr)>1, nm
# 8 mesures : b0 Am7, b1 D9, b2 Gmaj7, b3 G6, b4 Dm9, b5 G7alt, b6-b7 C6/9. Tour 1 : guitare sur les mesures paires, sax sur les impaires ; tour 2 : l'inverse.
BAR=[0,1,2,3,4,5,6,6]; DEB=[0,4,8,12,16,20,24,24]
G1={0:[[0,"C5",.5],[.5,"B4",.5],[1,"G4",.5],[1.5,"E4",.5],[2,"G4",.5],[2.5,"B4",1.5,"vib"]],
    2:[[0,"B4",.5],[.5,"A4",.5],[1,"F#4",.5],[1.5,"D4",.5],[2,"F#4",.5],[2.5,"A4",1.5,"vib"]],
    4:[[0,"F4",.5],[.5,"A4",.5],[1,"C5",.5],[1.5,"E5",1,"vib"],[2.5,"C5",.5],[3,"A4",1]],
    6:[[0,"C5",1],[1,"A4",.5],[1.5,"G4",.5],[2,"E4",.5],[2.5,"A4",1.5,"vib"]]}
G2={1:[[.5,"E5",.5],[1,"C5",.5],[1.5,"A4",.5],[2,"F#4",2,"vib"]],
    3:[[0,"G4",.5],[.5,"B4",.5],[1,"D5",.5],[1.5,"E5",2.5,"vib"]],
    5:[[0,"F4",.5],[.5,"G#4",.5],[1,"B4",.5],[1.5,"D#5",.5],[2,"B4",.5],[2.5,"G#4",.5],[3,"B4",1]],
    7:[[0,"A4",1],[1,"G4",1],[2,"E4",2,"vib"]]}
S1={1:[["F#4",0,.5],["A4",.5,.5],["C5",1,.5],["E5",1.5,2,"vib"]],
    3:[["D5",0,.5],["B4",.5,.5],["G4",1,.5],["E4",1.5,2,"vib"]],
    5:[["G#4",0,.5],["B4",.5,.5],["D#5",1,.5],["F5",1.5,.5],["D#5",2,.5],["B4",2.5,1.5,"vib"]],
    7:[["E5",.5,.5],["C5",1,.5],["A4",1.5,.5],["G4",2,2,"vib"]]}
S2={0:[["E4",0,.5],["G4",.5,.5],["B4",1,.5],["C5",1.5,.5],["B4",2,2,"vib"]],
    2:[["A4",0,.5],["B4",.5,.5],["D5",1,.5],["F#5",1.5,2.5,"vib"]],
    4:[["E5",0,1],["C5",1,.5],["A4",1.5,.5],["F4",2,.5],["A4",2.5,1.5,"vib"]],
    6:[["C5",0,.5],["E5",.5,.5],["G5",1,.5],["A5",1.5,2.5,"vib"]]}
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
ch=",\n".join('{name:"%s",arpJoue:"%s",position:5,beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:%s}'%(nm,aj,b,v,s,J(bl),J(solo(G1,i)),J(solo(G2,i))) for i,(nm,b,v,s,cn,aj,an,bl) in enumerate(A))
grille=('{id:"jz-sol-change-de-role", fondamentale:"nom", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:5.5, soloDb:8, basseDb:-3.5, rythmeDb:15,   /* v1567 : mesuré bande téléphone, même équilibre que jz-arpege-immobile — rythmique −20,4, sax −21,6, basse −21,7, Solo −22,4 */ root:"G", scale:"G:0", lecons:{voicings:2, harmonique:3, immobile:1},   // v1567 — accords relevés sur une capture de Jérémy (02/12) ; ses choix : Jazz, forme de la capture, Solo en arpèges de la tierce, swing 110\n'
 'name:"Deux II-V-I — le Sol change de rôle",\n'
 'tempo:110, groove:"jazz",\n'
 'desc:"Le geste : la main reste entre les cases 2 et 5. Le Sol arrive comme tonique (Gmaj7, G6), puis devient la dominante de Do (G7alt) : on monte d\'une quarte. Les trois derniers accords sont sans fondamentale. Pour improviser, un arpège une tierce plus haut ou plus bas : Am7 → Cmaj7, D9 → F#m7♭5, Gmaj7 → Bm7, G6 → Em7, Dm9 → Fmaj7 (la forme de l\'accord), G7alt → Fm7♭5, C6/9 → Am7.",\n'
 'phrase:'+J(glob(S1))+', phrase2:'+J(glob(S2))+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-deux-noms-un-accord"'; assert t.count('\n'+a)==1
i=t.index('\n'+a)+1; prev=t[i-80:i]; t=t[:i]+grille+t[i:]; E.append({'old_text':prev+a,'new_text':prev+grille+a})
a2='const NOUVEAUTES=[\n'; ln='["jz-sol-change-de-role","nouvelle v1567 : deux II-V-I, le Sol change de rôle (accords de ta capture)"],   // v1567\n'
assert t.count(a2)==1; t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1567.json','w'),ensure_ascii=False)
print("ok",len(E))
