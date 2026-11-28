import re,json,sys
src=open(sys.argv[1],encoding='utf-8').read()
gid="rock-fadiese-en-haut"
i0=src.index('{id:"%s"'%gid); i1=src.index('{id:"rock-fadiese-hindou"',i0)
blk=src[i0:i1]; old=blk
A={ # chord index -> (soloEcrit, soloEcrit2)
0:([[0,"B3",0.5,"glissé"],[0.5,"D4",0.5],[1,"E4",2,"vib"]],
   [[4,"B4",0.5,"glissé"],[4.5,"D5",0.5],[5,"E5",2,"vib"]]),
1:([[0,"B3",0.5],[0.5,"C#4",0.5],[1,"E4",1,"vib"]],
   [[2,"B4",0.5],[2.5,"C#5",0.5],[3,"E5",1,"vib"]]),
2:([[0,"D4",0.5],[0.5,"C#4",0.5],[1,"B3",1,"vib"]],
   [[2,"B4",0.5],[2.5,"D5",0.5],[3,"F#5",1,"vib"]]),
3:([[0,"B3",0.5,"glissé"],[0.5,"C4",0.5],[1,"E4",1],[2,"D4",0.5],[2.5,"C4",0.5],[3,"B3",1,"vib"]],
   [[4,"B4",0.5],[4.5,"C5",0.5],[5,"E5",1,"vib"],[6,"G5",0.5],[6.5,"A5",0.5],[7,"B5",1,"vib"]]),
4:([[0,"A3",0.25],[0.25,"B3",0.25],[0.5,"C4",0.25],[0.75,"E4",0.25],[1,"D4",0.5],[1.5,"C4",0.5]],
   [[2,"C5",0.25],[2.25,"E5",0.25],[2.5,"G5",0.25],[2.75,"A5",0.25],[3,"B5",1,"tiré vib"]]),
5:([[0,"B3",0.25],[0.25,"C4",0.25],[0.5,"D4",0.25],[0.75,"E4",0.25],[1,"D4",0.25],[1.25,"C4",0.25],[1.5,"B3",0.25],[1.75,"A3",0.25],[2,"B3",0.5],[2.5,"D4",0.5],[3,"C4",1,"tiré½ vib"]],
   [[4,"D5",0.25],[4.25,"F#5",0.25],[4.5,"A5",0.25],[4.75,"B5",0.25],[5,"A5",0.25],[5.25,"F#5",0.25],[5.5,"D5",0.25],[5.75,"C5",0.25],[6,"B4",0.5],[6.5,"D5",0.5],[7,"C5",1,"tiré½ vib"]]),
6:([[0,"B3",1.5,"vib"],[1.5,"A3",0.5],[2,"G3",2,"vib"],[9,"E3",3,"vib"]],
   [[5,"E5",1.5,"vib"],[6.5,"D5",0.5],[7,"B4",2,"vib"]]),
}
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
lines=blk.split('\n'); k=0
for i,l in enumerate(lines):
    if re.match(r'\s*(chords:\[)?\{name:',l):
        s1,s2=A[k]
        l=re.sub(r'soloEcrit:\[\[.*?\]\],soloEcrit2:\[\[.*?\]\]\}', 'soloEcrit:'+J(s1)+',soloEcrit2:'+J(s2)+'}', l, count=1)
        assert 'soloEcrit:'+J(s1) in l, k
        if k in (0,6): l=l.replace('voicing:"0-2-4-0-0-2"','voicing:"0-2-2-0-0-2"'); assert '0-2-2-0-0-2' in l
        lines[i]=l; k+=1
assert k==7
blk='\n'.join(lines)
oldd="le Solo joue le même arpège sur Fa# m7 (La, Do#, Mi) puis sur La m9 (La, Do, Mi), le synthé se pose sur Do# puis sur Do. Au tour suivant, ils passent au-dessus du Fa# et le Solo s'envole sur le Si m7 b9."
newd="le Solo répète une petite phrase de trois notes, Si, Ré, Mi, dont seule la note du milieu change : Do# sur Fa# m7, Do sur Do maj7#11 ; le synthé se pose sur Do# puis sur Do. Au tour suivant, ils passent au-dessus du Fa# : la même petite phrase une octave plus haut, et le Solo monte jusqu'au Si m7 b9."
assert blk.count(oldd)==1; blk=blk.replace(oldd,newd)
src=src[:i0]+blk+src[i1:]
open(sys.argv[2],'w',encoding='utf-8').write(src)
# edits for edit_version: one per changed line
ol=old.split('\n'); nl=blk.split('\n'); ed=[{"old_text":a,"new_text":b} for a,b in zip(ol,nl) if a!=b]
json.dump(ed,open('e1491.json','w'),ensure_ascii=False); print(len(ed),"edits", sum(len(e['old_text']) for e in ed))
