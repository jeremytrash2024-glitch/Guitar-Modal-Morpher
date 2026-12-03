# v1583 — fus-accent-glisse refaite (Jérémy : « moyen, on a de moins en moins d'accords » ; Mi m / Do lydien mêmes notes : déjà connu).
# 6 accords, 2 mesures chacun : Mi m7 – La m7 – Ré 7 – Sol maj7 – Do maj7 – Si 7 ; Fusion droite 90 ; doigtés choisis par lui.
# La guitare joue des croches continues en groupes de 3 (1re note appuyée « fort »), chaque note prise dans l'arpège de l'accord qui sonne :
# 96 croches = 32 groupes, l'appui tourne d'un bout à l'autre de la grille et retombe sur le 1 au début de chaque tour.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
NOMS=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
nom=lambda m:NOMS[m%12]+str(m//12-1)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
A=[("Em7","x-7-9-7-8-x","E:5","E G B D"),("Am7","5-x-5-5-5-x","A:1","A C E G"),("D7","x-5-7-5-7-x","D:4","D F# A C"),
   ("Gmaj7","x-x-5-7-7-7","G:0","G B D F#"),("Cmaj7","8-x-9-9-8-x","C:3","C E G B"),("B7","7-x-7-8-7-x","E:harmonicMinor:4","B D# F# A")]
for nm,v,s,cn in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']; assert {m%12 for m in ms}==pcs(cn),nm
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3, nm
LO,HI=59,76   # Si3 à Mi5 : cases 5 à 12
tons=lambda i:[m for m in range(LO,HI+1) if m%12 in pcs(A[i][3])]
acc=lambda e:(e//16)%6   # accord qui sonne à la croche e (16 croches par accord)
def pas(p,d,i):
    L=tons(i); c=[m for m in L if (m>p if d>0 else m<p)]
    return (min(c) if d>0 else max(c)) if c else None
def ligne(depart,d):
    out=[]; prec=None
    for c in range(32):
        e0=3*c; i0=acc(e0)
        proche=lambda i,x:min(tons(i),key=lambda m:(abs(m-x),m))
        if prec is None: deb=proche(i0,depart)
        else:
            deb=proche(i0,prec[1][1])            # la 2e note du groupe précédent
            a1=pas(deb,d,acc(e0+1)); a2=pas(a1,d,acc(e0+2)) if a1 else None
            if a2 is None: d=-d; deb=proche(i0,prec[2][1])   # au bord : on repart de la dernière note, dans l'autre sens
        x=deb; cell=[(e0,x,True)]
        for j in (1,2):
            x=pas(x,d,acc(e0+j)) or pas(x,-d,acc(e0+j)); cell.append((e0+j,x,False))
        out+=cell; prec=cell
    return out
T1=ligne(59,+1); T2=ligne(76,-1)
for T in (T1,T2):
    assert len(T)==96
    for e,m,f in T: assert m%12 in pcs(A[acc(e)][3]) and LO<=m<=HI,(e,m)
    for k in range(1,96): assert abs(T[k][1]-T[k-1][1])<=7,(k,T[k-1],T[k])   # pas de grand saut
    sur_temps=[e for e,m,f in T if f and e%2==0]; assert len(sur_temps)==16 and all(e%6==0 for e in sur_temps)
def pour(T,i):
    return [[ (e-16*i)/2, nom(m), 0.5]+(["fort"] if f else []) for e,m,f in T if acc(e)==i]
S1=[["G4",1,6.5],["G4",9,6.5],["F#4",17,6.5],["F#4",25,6.5],["E4",33,6.5],["D#4",41,6.5]]
S2=[["D5",1,6.5],["C5",9,6.5],["C5",17,6.5],["B4",25,6.5],["B4",33,6.5],["A4",41,6.5]]
for S in (S1,S2):
    for n,b,du in S: assert mid(n)%12 in pcs(A[int(b)//8][3]),(n,b)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",position:7,beats:8,voicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}'%(nm,v,s,J(pour(T1,i)),J(pour(T2,i))) for i,(nm,v,s,cn) in enumerate(A))
SAX,SOLO,RY=sys.argv[3],sys.argv[4],sys.argv[5]
grille=('{id:"fus-accent-glisse", lecons:{immobile:2}, fondamentale:"nom", root:"E", scale:"E:5", voix:"guitar", guitare:"electric", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:'+SAX+', soloDb:'+SOLO+', rythmeDb:'+RY+', basseSon:"fingerReel", basseHauteurReelle:true,   // v1582 — leçon d\'arpèges 4 sur 5 ; v1583 : refaite sur 6 accords (Jérémy : « de moins en moins d\'accords »), ses doigtés\n'
 'name:"L\'accent qui glisse — six arpèges en groupes de 3",\n'
 'tempo:90, groove:"fusionDroit",\n'
 'desc:"Le geste : Mi m7, La m7, Ré 7, Sol maj7, Do maj7, Si 7, deux mesures chacun. La guitare joue en croches continues, groupées par 3, la 1re note de chaque groupe appuyée ; chaque note est prise dans l\'arpège de l\'accord qui sonne, et l\'arpège change en plein groupe quand l\'accord change. Un appui sur deux tombe sur un temps, et ce temps change à chaque fois : le 1, le 4, le 3, le 2, puis ça recommence. Le sax tient une note par accord. Pour improviser : garde le motif de 3 notes, change seulement de notes quand l\'accord change.",\n'
 'phrase:'+J(S1)+', phrase2:'+J(S2)+',\n'
 'chords:['+ch+']},\n')
a='{id:"fus-accent-glisse"'; b='{id:"fus-just-two-of-us"'
i=t.index(a); j=t.index(b,i); E.append({'old_text':t[i:j],'new_text':grille}); t=t[:i]+grille+t[j:]
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1583.json','w'),ensure_ascii=False)
print("ok"); print(" ".join(nom(m)+("!" if f else "") for e,m,f in T1)); print(" ".join(nom(m)+("!" if f else "") for e,m,f in T2))
