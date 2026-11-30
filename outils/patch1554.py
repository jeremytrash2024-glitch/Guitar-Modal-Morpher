# v1554 — « Le 3-5-7-9 qui monte le manche » : La m7, Ré m7, Sol 7, Do maj7 trois fois, en position III, V puis VIII (doigtés choisis par Jérémy).
# Le Solo joue l'arpège de la tierce (comme la leçon 3) DANS la position du moment ; champ « position » pour que la note s'allume au bon endroit.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
js=lambda l: json.dumps(l, ensure_ascii=False, separators=(",",":"))
TUN=[40,45,50,55,59,64]; N=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]; nom=lambda m:N[m%12]+str(m//12-1)
ACC=[("Am7","Cmaj7",[0,4,7,11],"A:5",[[0,12,1],[1,15,1],[2,19,1],[3,16,1]]),("Dm7","Fmaj7",[5,9,0,4],"D:1",[[0,12,1],[1,15,1],[2,19,1],[3,16,1]]),
     ("G7","Bm7b5",[11,2,5,9],"G:4",[[0,12,1],[1,16,1],[2,19,1],[3,16,1]]),("Cmaj7","Em7",[4,7,11,2],"C:0",[[0,12,1],[1,16,1],[2,19,1],[3,10,1]])]
POS=[(3,(2,6),["x-0-2-2-1-3","x-x-3-5-3-5","3-x-3-4-3-x","x-3-2-0-0-0"]),
     (5,(4,8),["5-x-5-5-5-x","x-5-7-5-6-x","x-x-5-7-6-7","x-3-5-4-5-x"]),
     (8,(7,11),["x-x-7-9-8-8","x-x-10-10-10-10","x-x-9-10-8-10","x-x-10-9-8-7"])]
SOLO={3:["C4 E4 G4 E4 C4 B3 G3 E3","F3 A3 C4 E4 F4 E4 C4 A3","B3 D4 F4 A4 F4 D4 B3 A3","G3 B3 D4 E4 G4 E4|D4"],
      5:["E4 G4 B4 G4 E4 C4 B3 G3","F4 A4 C5 A4 F4 E4 C4 A3","B4 A4 F4 D4 B3 D4 F4 A4","B4 G4 E4 B3 E4 G4|D4"],
      8:["E4 G4 B4 C5 B4 G4 E4 C4","E4 F4 A4 C5 A4 F4 E4 C4","D5 B4 A4 F4 D4 F4 A4 B4","E4 G4 B4 D5 B4 G4|D5"]}   # écrit à la main, vérifié dans la boîte de chaque position
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}; mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
lignes=[]
for pos,(a,b),V in POS:
    box={o+f for o in TUN for f in range(a,b+1)}
    for k,(c,arp,pcs,sc,bl) in enumerate(ACC):
        txt=SOLO[pos][k]; corps,_,fin=txt.partition("|"); notes=corps.split()
        so=[[x*0.5,n,0.5] for x,n in enumerate(notes)]+([[3,fin,1,"vib"]] if fin else [])
        for e in so: assert mid(e[1]) in box and mid(e[1])%12 in pcs, (pos,c,e)
        lignes.append('{name:"%s",arpJoue:"%s",position:%d,beats:4,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s}'%(c,arp,pos,V[k],sc,js(bl),js(so)))
g=('{id:"jz-tierce-trois-positions", fondamentale:"nom", soloAuto:true, soloDb:7.5, basseDb:-2.5, rythmeDb:12.5, root:"C", scale:"C:0", lecons:{voicings:3, harmonique:3},   // v1554 — Jérémy (30/11) : la leçon 3 en trois positions (III, V, VIII), doigtés choisis par lui\n'
   'name:"Le 3-5-7-9 qui monte le manche",\ntempo:76, groove:"jazz",\n'
   'desc:"Le geste : La m7, Ré m7, Sol 7, Do maj7, trois fois, et la main monte : position III, puis V, puis VIII. Le Solo joue l\'arpège de la tierce dans la position du moment. Pour improviser : retrouve le 3-5-7-9 de chaque accord sans quitter ta position.",\n'
   'chords:['+",\n".join(lignes)+']},\n')
anc='{id:"jz-deux-noms-un-accord"'; assert t.count(anc)==1; t=t.replace(anc,g+anc)
a2='const NOUVEAUTES=[\n'; ln='["jz-tierce-trois-positions","nouvelle v1554 : le 3-5-7-9 qui monte le manche"],   // v1554\n'; t=t.replace(a2,a2+ln,1)
# la note jouée s'allume dans la position de l'accord quand il en donne une
o='const sc=_soloDernPos ? Math.abs(f-_soloDernPos.fret)+Math.abs(s-_soloDernPos.string)*0.6 : Math.abs(f-7);'
n='const _ac=(typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.chords) ? _activeGrid.chords[((typeof _gridAudibleIdx==="number"?_gridAudibleIdx:0)%_activeGrid.chords.length+_activeGrid.chords.length)%_activeGrid.chords.length] : null;\n        const sc=(_ac && typeof _ac.position==="number") ? Math.abs(f-(_ac.position+1))*2+(_soloDernPos?Math.abs(f-_soloDernPos.fret)*0.3:0) : _soloDernPos ? Math.abs(f-_soloDernPos.fret)+Math.abs(s-_soloDernPos.string)*0.6 : Math.abs(f-7);   // v1554 : champ « position »'
assert t.count(o)==1; t=t.replace(o,n)
open(sys.argv[2],'w',encoding='utf-8').write(t)
json.dump([{'old_text':a2,'new_text':a2+ln},{'old_text':anc,'new_text':g+anc},{'old_text':o,'new_text':n}],open('/home/claude/w/edits1554.json','w'),ensure_ascii=False)
print("ok", len(lignes))
