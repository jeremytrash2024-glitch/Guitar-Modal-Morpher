import re,json,sys
src=open(sys.argv[1],encoding='utf-8').read(); orig=src
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def block(gid,nxt):
    i0=src.index('{id:"%s"'%gid); i1=src.index(nxt,i0); return i0,i1
def rep(b,a,c,n=1):
    assert b.count(a)==n,(a,b.count(a)); return b.replace(a,c)
# ---------- Le Fa# reste en haut ----------
i0,i1=block("rock-fadiese-en-haut",'{id:"rock-fadiese-hindou"'); b=src[i0:i1]
b=rep(b,'soloDb:0.5, intro:1','soloDb:-3.5, intro:1'); b=rep(b,'phraseDb:7.5,','phraseDb:2,')
PA=[["E4",8,0.5],["D4",8.5,0.5],["C#4",9,2,"vib"],
    ["G3",16,0.5],["B3",16.5,0.5],["C4",17,2,"vib"],["E4",20,0.25],["D4",20.25,0.25],["C4",20.5,0.25],["B3",20.75,0.25],["C4",21,2,"vib"],
    ["E4",28,0.25],["D4",28.25,0.25],["C4",28.5,0.25],["B3",28.75,0.25],["A3",29,0.25],["B3",29.25,0.25],["C4",29.5,0.25],["D4",29.75,0.25],["C4",30,2,"vib"],["B3",32,1],["A3",33,2,"vib"]]
PB=[["G4",0,0.5,"glissé"],["B4",0.5,1.5],["D5",2,1],["E5",3,2,"vib"],
    ["D5",12,0.5],["E5",12.5,0.5],["C#5",13,2,"vib"],
    ["C5",24,0.25],["D5",24.25,0.25],["C5",24.5,0.25],["B4",24.75,0.25],["E5",25,2,"vib"],
    ["B5",36,2,"vib"],["A5",38,0.5],["G5",38.5,0.5],["E5",39,3,"vib"]]
b=re.sub(r'\nphrase:\[\[.*?\]\],\n','\nphrase:'+J(PA)+',\n',b,count=1)
b=re.sub(r'\nphrase2:\[\[.*?\]\],\n','\nphrase2:'+J(PB)+',\n',b,count=1)
S={0:([[0,"B3",0.5,"glissé"],[0.5,"D4",0.5],[1,"E4",2,"vib"],[4,"D4",0.5],[4.5,"B3",0.5],[5,"G3",2,"vib"]],[]),
   1:([],[[0,"B4",0.5,"glissé"],[0.5,"C#5",0.5],[1,"E5",2,"vib"]]),
   2:([[0,"D4",0.5],[0.5,"C#4",0.5],[1,"B3",2,"vib"]],[]),
   3:([],[[0,"B4",0.5],[0.5,"C5",0.5],[1,"E5",1,"vib"],[2,"G5",0.5],[2.5,"A5",0.5],[3,"B5",2,"vib"]]),
   4:([[0,"A3",0.25],[0.25,"B3",0.25],[0.5,"C4",0.25],[0.75,"E4",0.25],[1,"D4",0.5],[1.5,"C4",0.5],[2,"B3",1,"vib"]],[]),
   5:([],[[0,"D5",0.25],[0.25,"F#5",0.25],[0.5,"A5",0.25],[0.75,"B5",0.25],[1,"A5",0.25],[1.25,"F#5",0.25],[1.5,"D5",0.25],[1.75,"C5",0.25],[2,"B4",0.5],[2.5,"D5",0.5],[3,"C5",2,"tiré½ vib"]]),
   6:([[0,"B3",1.5,"vib"],[1.5,"A3",0.5],[2,"G3",2,"vib"],[5,"E3",4,"glissé vib"]],[])}
L=b.split('\n'); k=0
for i,l in enumerate(L):
    if re.match(r'\s*(chords:\[)?\{name:',l):
        s1,s2=S[k]; l2=re.sub(r'soloEcrit:\[.*?\]\],soloEcrit2:\[.*?\]\]\}','soloEcrit:'+J(s1)+',soloEcrit2:'+J(s2)+'}',l,count=1)
        assert l2!=l,k; L[i]=l2; k+=1
assert k==7; b='\n'.join(L)
b=rep(b,"puis, au premier tour, Solo (guitare en crunch) et synthé restent sous le Fa# : le Solo répète une petite phrase de trois notes, Si, Ré, Mi, dont seule la note du milieu change : Do# sur Fa# m7, Do sur Do maj7#11 ; le synthé se pose sur Do# puis sur Do. Au tour suivant, ils passent au-dessus du Fa# : la même petite phrase une octave plus haut, et le Solo monte jusqu'au Si m7 b9.",
 "puis le Solo (guitare claire) et le synthé se passent la parole d'un accord à l'autre, jamais ensemble. Au premier tour, sous le Fa#, la guitare lance une petite phrase de trois notes, Si, Ré, Mi, et le synthé lui répond en se posant sur Do# (Fa# m7) puis sur Do (Do maj7#11). Au tour suivant, au-dessus du Fa#, les rôles s'inversent : la guitare reprend la même petite phrase, Si, Do#, Mi puis Si, Do, Mi, et monte jusqu'au Si m7 b9.")
src=src[:i0]+b+src[i1:]
# ---------- Mi hindou ----------
i0,i1=block("rock-fadiese-hindou",'{id:"rock-timmons-triade-glisse"'); b=src[i0:i1]
V=["0-7-6-7-7-7","0-7-6-7-7-8","8-x-9-7-7-7","x-5-7-5-7-5","x-0-7-9-7-8","7-9-7-7-7-8","0-7-6-7-7-x"]
L=b.split('\n'); k=0
for i,l in enumerate(L):
    if re.match(r'\s*(chords:\[)?\{name:',l):
        l2=re.sub(r'voicing:"[^"]+"','voicing:"%s"'%V[k],l,count=1); assert l2!=l; L[i]=l2; k+=1
assert k==7; b='\n'.join(L)
b=rep(b,"Le geste : le Fa# ne bouge jamais, case 2 sur la corde de Mi aiguë. Sur le Mi 9, le doigt de la corde de La se lève et l'index s'aplatit sur la corde de Si case 1 : le Si monte à Do, la b6, la signature hindoue. Le Do maj9#11 monte en position 7, en drop : le même Fa# passe case 7 sur la corde de Si, et le Ré chante au-dessus. Puis Ré 7 et La m6 ; vers le Si m7 b9, un seul doigt passe de la corde de Ré à la corde de La.",
 "Le geste : toute la grille se joue autour de la case 7, et le Fa# ne bouge jamais : case 7 sur la corde de Si, sous tous les accords. Mi 9 : l'index case 6 sur la corde de Ré, l'annulaire couché case 7 sur les cordes de La, Sol, Si et Mi aiguë. Sur le Mi 9 b13, le petit doigt pose la case 8 sur la corde de Mi aiguë : le Si monte à Do, la b6, la signature hindoue. Do maj9#11 : un barré case 7 sur les trois cordes aiguës, le Do case 8 sur la grosse corde, le Si case 9 sur la corde de Ré. Ré 7 : la forme de La barrée case 5. La m6 : le La à vide, l'index case 7 sur les cordes de Ré et de Si, l'annulaire case 9 sur la corde de Sol, le majeur case 8 sur la corde de Mi aiguë. Si m7 b9 : le barré de Si m7 case 7, le majeur ajoute le Do case 8 en haut.")
b=rep(b,"puis, au premier tour, Solo (guitare en crunch) et synthé","puis, au premier tour, Solo (guitare claire) et synthé")
src=src[:i0]+b+src[i1:]
open(sys.argv[2],'w',encoding='utf-8').write(src)
# edits: changed lines
ol=orig.split('\n'); nl=src.split('\n'); assert len(ol)==len(nl)
ed=[{"old_text":a,"new_text":c} for a,c in zip(ol,nl) if a!=c]
json.dump(ed,open('e1493.json','w'),ensure_ascii=False); print(len(ed),"edits",sum(len(e['old_text']) for e in ed))
