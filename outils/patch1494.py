import re,json,sys
src=open(sys.argv[1],encoding='utf-8').read(); orig=src
SD,PD=sys.argv[3],sys.argv[4]   # hindou soloDb, phraseDb
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def rep(b,a,c):
    assert b.count(a)==1,(a,b.count(a)); return b.replace(a,c)
# Le Fa# reste en haut : encore -3 dB
i0=src.index('{id:"rock-fadiese-en-haut"'); i1=src.index('{id:"rock-fadiese-hindou"',i0); b=src[i0:i1]
b=rep(b,'phraseDb:2, rythmeDb:-4, soloDb:-3.5,','phraseDb:-1, rythmeDb:-4, soloDb:-6.5,')
src=src[:i0]+b+src[i1:]
# Mi hindou
i0=src.index('{id:"rock-fadiese-hindou"'); i1=src.index('{id:"rock-timmons-triade-glisse"',i0); b=src[i0:i1]
b=rep(b,'phraseDb:6, rythmeDb:-4, soloDb:0.5,','phraseDb:%s, rythmeDb:-4, soloDb:%s,'%(PD,SD))
PA=[["E3",4,0.5],["G#3",4.5,0.5],["C4",5,2,"vib"],
    ["F#3",16,0.25],["A3",16.25,0.25],["C4",16.5,0.25],["D4",16.75,0.25],["E4",17,2,"vib"],
    ["D4",24,0.25],["C4",24.25,0.25],["B3",24.5,0.25],["A3",24.75,0.25],["G#3",25,0.25],["A3",25.25,0.25],["B3",25.5,0.25],["C4",25.75,0.25],["D4",26,2,"vib"],["C4",28.5,0.5],["B3",29,0.5],["C4",29.5,1.5,"vib"]]
PB=[["G#4",0,0.5,"glissé"],["B4",0.5,0.5],["E5",1,2,"vib"],
    ["E5",8,0.5],["G5",8.5,0.5],["B5",9,1.5,"vib"],["A5",11,0.5],["G5",11.5,0.5],["F#5",12,2,"vib"],
    ["A4",20,0.25],["C5",20.25,0.25],["E5",20.5,0.25],["F#5",20.75,0.25],["A5",21,0.25],["G#5",21.25,0.25],["F#5",21.5,0.25],["E5",21.75,0.25],["C5",22,1,"vib"],
    ["B5",32,2,"vib"],["G#5",34,1],["E5",35,1],["B4",36,0.5],["C5",36.5,1.5,"vib"]]
b=re.sub(r'\nphrase:\[\[.*?\]\],\n','\nphrase:'+J(PA)+',\n',b,count=1)
b=re.sub(r'\nphrase2:\[\[.*?\]\],\n','\nphrase2:'+J(PB)+',\n',b,count=1)
S={0:([[0,"E3",0.5,"glissé"],[0.5,"G#3",0.5],[1,"B3",2,"vib"]],[]),
   1:([],[[0,"E5",0.5],[0.5,"G#5",0.5],[1,"C6",2,"tiré½ vib"]]),
   2:([[0,"E3",0.5],[0.5,"G3",0.5],[1,"B3",1,"vib"],[2.5,"D4",0.5],[3,"C4",0.5],[3.5,"B3",0.5],[4,"A3",2,"vib"]],[]),
   3:([],[[0,"A4",0.25],[0.25,"C5",0.25],[0.5,"D5",0.25],[0.75,"F#5",0.25],[1,"E5",2,"vib"]]),
   4:([[0,"A3",0.25],[0.25,"C4",0.25],[0.5,"E4",0.25],[0.75,"C4",0.25],[1,"B3",0.25],[1.25,"A3",0.25],[1.5,"G#3",0.25],[1.75,"A3",0.25],[2,"C4",1,"vib"]],[]),
   5:([],[[0,"B4",0.25],[0.25,"D5",0.25],[0.5,"F#5",0.25],[0.75,"A5",0.25],[1,"B5",0.25],[1.25,"A5",0.25],[1.5,"G#5",0.25],[1.75,"F#5",0.25],[2,"A5",0.5],[2.5,"B5",0.5],[3,"C6",2,"tiré½ vib"]]),
   6:([[0,"E3",0.5,"glissé"],[0.5,"G#3",0.5],[1,"B3",2,"vib"],[4,"D4",0.5],[4.5,"B3",0.5],[5,"G#3",2,"vib"]],[])}
L=b.split('\n'); k=0
for i,l in enumerate(L):
    if re.match(r'\s*(chords:\[)?\{name:',l):
        s1,s2=S[k]; l2=re.sub(r'soloEcrit:\[.*?\]\],soloEcrit2:\[.*?\]\]\}','soloEcrit:'+J(s1)+',soloEcrit2:'+J(s2)+'}',l,count=1)
        assert l2!=l,k; L[i]=l2; k+=1
assert k==7; b='\n'.join(L)
b=rep(b,"Un tour de rythmique seule ; puis, au premier tour, Solo (guitare claire) et synthé restent sous le Fa#, et le synthé fait entendre le Si qui monte à Do, jusqu'à finir suspendu sur ce Do au-dessus du Mi 9. Au tour suivant, ils passent au-dessus du Fa# : la guitare tire le Si jusqu'au Do sur le Mi 9 b13.",
 "Un tour de rythmique seule ; puis le Solo (guitare claire) et le synthé se passent la parole d'un accord à l'autre, jamais ensemble. Au premier tour, sous le Fa#, la guitare lance une petite phrase de trois notes, Mi, Sol#, Si, et le synthé lui répond avec la même phrase où le Si monte à Do : Mi, Sol#, Do. Au tour suivant, au-dessus du Fa#, les rôles s'inversent : le synthé lance, et c'est la guitare qui tire le Si jusqu'au Do, sur le Mi 9 b13 puis au sommet, sur le Si m7 b9.")
src=src[:i0]+b+src[i1:]
open(sys.argv[2],'w',encoding='utf-8').write(src)
ol=orig.split('\n'); nl=src.split('\n'); assert len(ol)==len(nl)
ed=[{"old_text":a,"new_text":c} for a,c in zip(ol,nl) if a!=c]
for e in ed: assert orig.count(e['old_text'])==1
json.dump(ed,open('e1494.json','w'),ensure_ascii=False); print(len(ed),"edits")
