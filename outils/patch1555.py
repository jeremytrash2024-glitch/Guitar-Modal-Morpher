# v1555 — « Le saut à la quarte » : ii-V-I en Do (position V) puis le même en Fa (position X), doigtés choisis par Jérémy.
# Le Solo (arpège de la tierce) de la seconde moitié = la première transposée d'une quarte : même dessin, cinq cases plus haut, mêmes cordes.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
js=lambda l: json.dumps(l, ensure_ascii=False, separators=(",",":"))
N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]; NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0); nom=lambda m:N[m%12]+str(m//12-1)
cro=lambda s:[[i*0.5,n,0.5] for i,n in enumerate(s.split())]
A=[cro("F4 A4 E4 C4 A3 C4 E4 F4"), cro("D4 F4 A4 B4 A4 F4 D4 B3"), cro("E4 D4 B3 G3 E3 G3 B3 D4"), [[0,"B4",1],[1,"E4",1],[2,"D4",2,"vib"]]]
B=[[[e[0],nom(mid(e[1])+5)]+e[2:] for e in bar] for bar in A]   # + une quarte
C=[("Dm7","Fmaj7",5,"x-5-7-5-6-x","D:1",[[0,12,1],[1,15,1],[2,19,1],[3,16,1]],A[0]),
   ("G7","Bm7b5",5,"x-x-5-7-6-7","G:4",[[0,12,1],[1,16,1],[2,19,1],[3,16,1]],A[1]),
   ("Cmaj7","Em7",5,"x-3-5-4-5-x","C:0",[[0,12,1],[1,16,1],[2,19,1],[3,21,1]],A[2]),
   ("Cmaj7","Em7",5,"x-3-5-4-5-x","C:0",[[0,12,1],[1,11,1],[2,9,1],[3,8,1]],A[3]),
   ("Gm7","Bbmaj7",10,"x-10-12-10-11-x","G:1",[[0,12,1],[1,15,1],[2,19,1],[3,16,1]],B[0]),
   ("C7","Em7b5",10,"8-x-8-9-8-x","C:4",[[0,12,1],[1,16,1],[2,19,1],[3,16,1]],B[1]),
   ("Fmaj7","Am7",10,"x-8-10-9-10-x","F:0",[[0,12,1],[1,16,1],[2,19,1],[3,21,1]],B[2]),
   ("Fmaj7","Am7",10,"x-8-10-9-10-x","F:0",[[0,12,1],[1,16,1],[2,14,1],[3,10,1]],B[3])]
# vérifs : notes du Solo dans l'arpège joué ; doigtés = notes de l'accord ; Solo jouable cases 4-7 puis 9-12
TUN=[40,45,50,55,59,64]
ARP={"Fmaj7":[5,9,0,4],"Bm7b5":[11,2,5,9],"Em7":[4,7,11,2],"Bbmaj7":[10,2,5,9],"Em7b5":[4,7,10,2],"Am7":[9,0,4,7]}
ACC={"Dm7":{2,5,9,0},"G7":{7,11,2,5},"Cmaj7":{0,4,7,11},"Gm7":{7,10,2,5},"C7":{0,4,7,10},"Fmaj7":{5,9,0,4}}
for n,a,pos,v,sc,bl,so in C:
    assert {(TUN[i]+int(f))%12 for i,f in enumerate(v.split('-')) if f!='x'}==ACC[n], (n,v)
    lo,hi=(4,7) if pos==5 else (9,12); box={o+f for o in TUN for f in range(lo,hi+1)}
    for e in so: assert mid(e[1])%12 in ARP[a] and mid(e[1]) in box, (n,e)
lignes=['{name:"%s",arpJoue:"%s",position:%d,beats:4,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s}'%(n,a,pos,v,sc,js(bl),js(so)) for n,a,pos,v,sc,bl,so in C]
g=('{id:"jz-saut-quarte", fondamentale:"nom", soloAuto:true, soloDb:7.5, basseDb:-2.5, rythmeDb:12.5, root:"C", scale:"C:0", lecons:{voicings:2, harmonique:3},   // v1555 — Jérémy (30/11), idée 2 sur 3 : ii-V-I en Do puis en Fa, le Solo garde le même dessin cinq cases plus haut\n'
   'name:"Le saut à la quarte",\ntempo:76, groove:"jazz",\n'
   'desc:"Le geste : Ré m7, Sol 7, Do maj7 en position V, puis la même cadence une quarte au-dessus, Sol m7, Do 7, Fa maj7, en position X. Le Solo garde le même dessin : sa seconde moitié est la première, cinq cases plus haut, sur les mêmes cordes. Pour improviser : invente une phrase sur la première moitié, rejoue-la cinq cases plus haut.",\n'
   'chords:['+",\n".join(lignes)+']},\n')
anc='{id:"jz-deux-noms-un-accord"'; assert t.count(anc)==1; t=t.replace(anc,g+anc)
a2='const NOUVEAUTES=[\n'; ln='["jz-saut-quarte","nouvelle v1555 : le saut à la quarte"],   // v1555\n'; t=t.replace(a2,a2+ln,1)
open(sys.argv[2],'w',encoding='utf-8').write(t)
json.dump([{'old_text':a2,'new_text':a2+ln},{'old_text':anc,'new_text':g+anc}],open('/home/claude/w/edits1555.json','w'),ensure_ascii=False)
print('ok')
