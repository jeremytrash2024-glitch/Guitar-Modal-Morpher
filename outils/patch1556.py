# v1556 — « La couleur mineure » : Si m7b5, Mi 7, La m7 (×2) en La mineur, position V puis VIII (doigtés choisis par Jérémy).
# Solo = arpège de la tierce : Ré m7 sur Si m7b5, Sol# dim7 sur Mi 7 (3, 5, b7, b9), Do maj7 sur La m7 ; chaque moitié finit sur la 9 de La (Si).
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:70]); t=t.replace(o,n); E.append({'old_text':o,'new_text':n})
js=lambda l: json.dumps(l, ensure_ascii=False, separators=(",",":"))
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}; mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
cro=lambda s:[[i*0.5,n,0.5] for i,n in enumerate(s.split())]
BL={"Bm7b5":[[0,12,1],[1,15,1],[2,18,1],[3,16,1]],"E7":[[0,12,1],[1,16,1],[2,19,1],[3,16,1]],"Am7a":[[0,12,1],[1,15,1],[2,19,1],[3,22,1]],"Am7b":[[0,12,1],[1,15,1],[2,17,1],[3,13,1]]}
C=[("Bm7b5","Dm7",5,"7-x-7-7-6-x","B:6",BL["Bm7b5"],cro("D4 F4 A4 C5 A4 F4 D4 C4")),
   ("E7","G#dim7",5,"0-x-6-7-5-x","E:harmonicMinor:4",BL["E7"],cro("B3 D4 F4 G#4 F4 D4 B3 G#3")),
   ("Am7","Cmaj7",5,"5-x-5-5-5-x","A:5",BL["Am7a"],cro("C4 E4 G4 B4 G4 E4 C4 B3")),
   ("Am7","Cmaj7",5,"5-x-5-5-5-x","A:5",BL["Am7b"],[[0,"C4",1],[1,"E4",1],[2,"B3",2,"vib"]]),
   ("Bm7b5","Dm7",8,"x-x-9-10-10-10","B:6",BL["Bm7b5"],cro("D5 C5 A4 F4 D4 F4 A4 C5")),
   ("E7","G#dim7",8,"x-x-9-9-9-10","E:harmonicMinor:4",BL["E7"],cro("B4 G#4 F4 D4 B3 D4 F4 G#4")),
   ("Am7","Cmaj7",8,"x-x-7-9-8-8","A:5",BL["Am7a"],cro("C5 B4 G4 E4 C4 E4 G4 B4")),
   ("Am7","Cmaj7",8,"x-x-7-9-8-8","A:5",BL["Am7b"],[[0,"C5",1],[1,"G4",1],[2,"B4",2,"vib"]])]
TUN=[40,45,50,55,59,64]
ARP={"Dm7":{2,5,9,0},"G#dim7":{8,11,2,5},"Cmaj7":{0,4,7,11}}; ACC={"Bm7b5":{11,2,5,9},"E7":{4,8,11,2},"Am7":{9,0,4,7}}
for n,a,pos,v,sc,bl,so in C:
    pcs={(TUN[i]+int(f))%12 for i,f in enumerate(v.split('-')) if f!='x'}; assert pcs<=ACC[n] and len(pcs)>=3, (n,v,pcs)
    lo,hi=(4,8) if pos==5 else (7,11); box={o+f for o in TUN for f in range(lo,hi+1)}
    for e in so: assert mid(e[1])%12 in ARP[a] and mid(e[1]) in box, (n,e)
lignes=['{name:"%s",arpJoue:"%s",position:%d,beats:4,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s}'%(n,a,pos,v,sc,js(bl),js(so)) for n,a,pos,v,sc,bl,so in C]
g=('{id:"jz-couleur-mineure", fondamentale:"nom", soloAuto:true, soloDb:7.5, basseDb:-2.5, rythmeDb:13.3, root:"A", scale:"A:5", lecons:{voicings:2, harmonique:3},   // v1556 — Jérémy (30/11), idée 3 sur 3 : le ii-V-i mineur, la 9 mineure sur Mi 7\n'
   'name:"La couleur mineure",\ntempo:76, groove:"jazz",\n'
   'desc:"Le geste : Si m7b5, Mi 7, La m7, en position V puis en position VIII. Sur Mi 7, le Solo joue Sol#, Si, Ré, Fa : la 9 mineure (Fa), sombre et tendue, qui se pose sur La m7. Pour improviser : sur Mi 7, vise le Sol# et le Fa ; sur La m7, finis sur le Si, la 9.",\n'
   'chords:['+",\n".join(lignes)+']},\n')
rep('{id:"jz-deux-noms-un-accord"', g+'{id:"jz-deux-noms-un-accord"')
a2='const NOUVEAUTES=[\n'; rep(a2, a2+'["jz-couleur-mineure","nouvelle v1556 : la couleur mineure"],   // v1556\n')
rep('const iv=q==="maj7"?[0,4,7,11]:q==="m7b5"?[0,3,6,10]:q==="m7"?[0,3,7,10]:q==="7"?[0,4,7,10]:null;',
    'const iv=q==="maj7"?[0,4,7,11]:q==="m7b5"?[0,3,6,10]:q==="m7"?[0,3,7,10]:q==="7"?[0,4,7,10]:q==="dim7"?[0,3,6,9]:null;   // v1556 : dim7')
rep('if(_labelMode==="deg") label=(_fbA.joue && _semi===2) ? "9" : SEMITONE_DEGREE_LABELS[_semi];   // v1553',
    'if(_labelMode==="deg") label=(_fbA.joue && _semi===2) ? "9" : (_fbA.joue && _semi===1) ? "b9" : SEMITONE_DEGREE_LABELS[_semi];   // v1553 ; v1556 : b9')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1556.json','w'),ensure_ascii=False); print('ok')
