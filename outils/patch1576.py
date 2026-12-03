# v1576 — « Chaque arpège atterrit sur le suivant » (leçon 1 de la série du 03/12) : Ré m7 – Sol 7 – Do maj7 – Sol m7 – Do 7 – Fa maj7,
# seulement 3-5-7 sur chaque accord ; la 7 glisse d'un demi-ton et devient la tierce suivante. Choix de Jérémy : une position (cases 3 à 7),
# 8 mesures (Do maj7 et Fa maj7 sur 2 mesures, la 9 ajoutée), guitare et sax un accord chacun, Jazz 76.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
#  nom, temps, doigté, gamme, notes de l'accord, 3-5-7, 9 (tonique)
A=[("Dm7",4,"x-5-7-5-6-x","D:1","D F A C","F A C",None),
   ("G7",4,"3-x-3-4-3-x","G:4","G B D F","B D F",None),
   ("Cmaj7",8,"x-3-5-4-5-x","C:0","C E G B","E G B","D"),
   ("Gm7",4,"3-x-3-3-3-x","G:1","G A# D F","A# D F",None),
   ("C7",4,"x-3-5-3-5-x","C:4","C E G A#","E G A#",None),
   ("Fmaj7",8,"x-x-3-5-5-5","F:0","F A C E","A C E","G")]
for nm,b,v,s,cn,a3,n9 in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
    assert {m%12 for m in ms}==pcs(cn),(nm,sorted(m%12 for m in ms))
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3 and min(fr)>=3 and max(fr)<=7, nm   # une position : cases 3 à 7
# Version 1 (tour 1 : guitare sur 0,2,4 ; sax sur 1,3,5) et version 2 (tour 2 : l'inverse). [temps, note, durée, (vib)]
V1={0:[[0,"F4",1],[1,"A4",1],[2,"F4",1],[3,"C4",1]],
    1:[[0,"B3",1.5,"vib"],[1.5,"D4",.5],[2,"F4",.5],[2.5,"D4",.5],[3,"F4",1]],
    2:[[0,"E4",1],[1,"G4",1],[2,"B4",2,"vib"],[4,"D4",2.5,"vib"],[6.5,"B3",1.5]],
    3:[[0,"A#3",1.5,"vib"],[1.5,"D4",.5],[2,"A#3",.5],[2.5,"D4",.5],[3,"F4",1]],
    4:[[0,"E4",1],[1,"G4",.5],[1.5,"A#4",.5],[2,"G4",1],[3,"A#4",1]],
    5:[[0,"A4",1.5,"vib"],[1.5,"C5",.5],[2,"A4",.5],[2.5,"E4",1.5],[4,"G4",2.5,"vib"],[6.5,"E4",1.5]]}
V2={0:[[0,"F4",1.5,"vib"],[1.5,"A4",.5],[2,"F4",.5],[2.5,"A3",.5],[3,"C4",1]],
    1:[[0,"B3",1],[1,"D4",1],[2,"B3",.5],[2.5,"D4",.5],[3,"F4",1,"vib"]],
    2:[[0,"E4",.5],[.5,"G4",.5],[1,"B4",2.5,"vib"],[3.5,"G4",.5],[4,"D4",3,"vib"],[7,"B3",1]],
    3:[[0,"A#3",1],[1,"D4",.5],[1.5,"F4",.5],[2,"D4",1],[3,"F4",1,"vib"]],
    4:[[0,"E4",1.5,"vib"],[1.5,"G4",.5],[2,"E4",.5],[2.5,"G4",.5],[3,"A#4",1,"vib"]],
    5:[[0,"A4",1],[1,"C5",1],[2,"A4",1],[3,"E4",1],[4,"G4",3,"vib"],[7,"E4",1]]}
for V in (V1,V2):
    for i,ev in V.items():
        nm,b,v,s,cn,a3,n9=A[i]; ok=pcs(a3)|(pcs(n9) if n9 else set())
        for e in ev: assert mid(e[1])%12 in ok and 57<=mid(e[1])<=72 and e[0]+e[2]<=b,(nm,e)   # sax : La3 au plus grave ; guitare : cases 3 à 8
        a,z=ev[0],ev[-1]; assert a[0]==0 and mid(a[1])%12==sorted(pcs(a3),key=lambda q:(q-NO[nm[0]])%12)[0],(nm,"commence sur la tierce")
        assert z[0]+z[2]==b and (mid(z[1])-NO[nm[0]]-(1 if len(nm)>1 and nm[1]=='#' else 0))%12 in (10,11),(nm,"finit sur la 7")
        if n9: assert any(mid(e[1])%12==pcs(n9).pop() for e in ev),(nm,"la 9")
    for i in range(6):   # la liaison : la 7 de l'accord glisse d'un demi-ton vers la tierce du suivant, même octave
        d=mid(V[(i+1)%6][0][1])-mid(V[i][-1][1]); assert abs(d)==1,(i,d)
vus=[json.dumps(ev) for V in (V1,V2) for ev in V.values()]; assert len(vus)==len(set(vus))
DEB=[0,4,8,16,20,24]
G1={i:V1[i] for i in (0,2,4)}; G2={i:V2[i] for i in (1,3,5)}; S1={i:V1[i] for i in (1,3,5)}; S2={i:V2[i] for i in (0,2,4)}
glob=lambda d:[[e[1],DEB[k]+e[0],e[2]]+e[3:] for k in sorted(d) for e in d[k]]
def basse(i):
    r=NO[A[i][0][0]]; nr=NO[A[(i+1)%6][0][0]]; dlt=(nr-r)%12; dlt=dlt-12 if dlt>6 else dlt; ap=12+dlt-1
    return [[0,12,2],[2,19,1],[3,ap,1]] if A[i][1]==4 else [[0,12,2],[2,19,2],[4,12,2],[6,19,1],[7,ap,1]]
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",position:4,beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:%s}'%(nm,b,v,s,J(basse(i)),J(G1.get(i,[])),J(G2.get(i,[]))) for i,(nm,b,v,s,cn,a3,n9) in enumerate(A))
grille=('{id:"jz-arpege-atterrit", fondamentale:"nom", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:5.5, soloDb:8.5, basseDb:-2.5, rythmeDb:15,   /* v1576 : réglages de jz-arpege-immobile (même équilibre : guitare et sax un accord chacun) */ root:"C", scale:"C:0", lecons:{voicings:2, harmonique:3},   // v1576 — Jérémy (03/12), leçon 1 sur 5 : une position, 8 mesures, guitare et sax un accord chacun, 76 (ses choix)\n'
 'name:"Chaque arpège atterrit sur le suivant",\n'
 'tempo:76, groove:"jazz",\n'
 'desc:"Le geste : la main reste en position III, les accords changent sous elle. Sur chaque accord, ne joue que 3-5-7 : la 7 glisse d\'un demi-ton et devient la tierce de l\'accord suivant (Do → Si, Fa → Mi, Si → Si♭…). La guitare et le sax se passent cette note, un accord chacun. Sur Do maj7 et Fa maj7, ajoute la 9 avant de repartir. Pour improviser : finis chaque phrase sur la 7, commence la suivante un demi-ton à côté.",\n'
 'phrase:'+J(glob(S1))+', phrase2:'+J(glob(S2))+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-deux-noms-un-accord"'; assert t.count('\n'+a)==1
i=t.index('\n'+a)+1; prev=t[i-80:i]; t=t[:i]+grille+t[i:]; E.append({'old_text':prev+a,'new_text':prev+grille+a})
a2='const NOUVEAUTES=[\n'; ln='["jz-arpege-atterrit","nouvelle v1576 : chaque arpège atterrit sur le suivant (leçon d\'arpèges)"],   // v1576\n'
assert t.count(a2)==1; t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1576.json','w'),ensure_ascii=False)
print("ok",len(E)); print(grille)
