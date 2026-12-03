# v1578 — jz-tierce-dessous refaite (Jérémy : « l'arpège n'est pas sur tous les accords, impossible de comparer ») :
# la guitare joue l'arpège sur les 3 accords à chaque tour (dessous au 1er, dessus au 2e) ; le sax tient des notes longues en fond (son choix).
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
A=[("Dm7",8,"x-5-7-5-6-x","D:1","D F A C","Bm7b5","B D F A","Fmaj7","F A C E"),
   ("G7",8,"3-x-3-4-3-x","G:4","G B D F","Em7","E G B D","Bm7b5","B D F A"),
   ("C6/9",16,"x-3-2-2-3-3","C:0","C E A D G","Am7","A C E G","Em7","E G B D")]
V1={0:[[0,"B3",1],[1,"D4",.5],[1.5,"F4",.5],[2,"A4",2,"vib"],[4,"F4",.5],[4.5,"D4",.5],[5,"B3",1.5,"vib"],[6.5,"D4",.5],[7,"F4",1]],
    1:[[0,"E4",1.5,"vib"],[1.5,"G4",.5],[2,"B4",1],[3,"G4",1],[4,"E4",.5],[4.5,"D4",.5],[5,"B3",1],[6,"D4",2,"vib"]],
    2:[[0,"A3",1],[1,"C4",1],[2,"E4",1],[3,"G4",1],[4,"A4",2,"vib"],[6,"G4",.5],[6.5,"E4",.5],[7,"C4",1],[8,"E4",1.5,"vib"],[9.5,"G4",.5],[10,"A4",1],[11,"C5",1],[12,"A4",4,"vib"]]}
V2={0:[[0,"F4",1],[1,"A4",1],[2,"C5",1],[3,"A4",1.5,"vib"],[4.5,"F4",.5],[5,"E4",1],[6,"F4",2,"vib"]],
    1:[[0,"B3",.5],[.5,"D4",.5],[1,"F4",.5],[1.5,"A4",2.5,"vib"],[4,"F4",1],[5,"D4",1],[6,"F4",.5],[6.5,"A4",1.5]],
    2:[[0,"E4",1],[1,"G4",1],[2,"B4",1],[3,"D4",1],[4,"E4",2,"vib"],[6,"D4",.5],[6.5,"B3",.5],[7,"G4",1],[8,"B4",1.5,"vib"],[9.5,"G4",.5],[10,"E4",1],[11,"B4",1],[12,"D4",4,"vib"]]}
for V,col in ((V1,6),(V2,8)):
    for i,ev in V.items():
        nm,b=A[i][0],A[i][1]; ap=pcs(A[i][col])
        assert ev[0][0]==0 and mid(ev[0][1])%12==NO[A[i][col-1][0]],(nm,"part de la fondamentale de l'arpège")
        for e in ev: assert mid(e[1])%12 in ap and 57<=mid(e[1])<=72,(nm,e)
        assert abs(sum(e[2] for e in ev)-b)<1e-9 and all(ev[k][0]+ev[k][2]==ev[k+1][0] for k in range(len(ev)-1)),(nm,"sans trou")
assert mid(V1[2][-1][1])%12==9 and mid(V2[2][-1][1])%12==2
vus=[json.dumps(ev) for V in (V1,V2) for ev in V.values()]; assert len(vus)==len(set(vus))
# sax en fond : notes longues. Tour 1 : Do → Si → La (la 7 de Ré m7, la tierce de Sol 7, la sixte de Do 6/9 : une ligne qui descend).
# Tour 2 : Fa tenu sur Ré m7 et Sol 7 (tierce puis 7e : la note ne bouge pas, son sens change), puis Mi sur Do 6/9.
S1=[["C5",1,6.5],["B4",9,6.5],["A4",17,14]]; S2=[["F4",1,6.5],["F4",9,6.5],["E4",17,14]]
for S in (S1,S2):
    for n,b0,du in S:
        i=0 if b0<8 else 1 if b0<16 else 2; assert mid(n)%12 in pcs(A[i][4]) and 57<=mid(n)<=79,(n,b0)
def basse(i):
    r=NO[A[i][0][0]]; nr=NO[A[(i+1)%3][0][0]]; dlt=(nr-r)%12; dlt=dlt-12 if dlt>6 else dlt; ap=12+dlt-1; b=A[i][1]; out=[]
    for m in range(b//4): out+=[[4*m,12,2],[4*m+2,19,2]] if m<b//4-1 else [[4*m,12,2],[4*m+2,19,1],[4*m+3,ap,1]]
    return out
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",arpJoue:"%s",arpJoue2:"%s",position:4,beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:%s}'%(nm,a1,a2,b,v,s,J(basse(i)),J(V1[i]),J(V2[i])) for i,(nm,b,v,s,cn,a1,n1,a2,n2) in enumerate(A))
grille=('{id:"jz-tierce-dessous", fondamentale:"nom", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:-1, soloDb:8.5, basseDb:-2.5, rythmeDb:15,   /* v1578 : sax en fond (phraseDb 5,5 → −1) */ root:"C", scale:"C:0", lecons:{voicings:2, harmonique:3},   // v1577 — Jérémy (03/12), leçon 2 sur 5 ; v1578 : la guitare joue les 3 accords à chaque tour, sax en fond (son choix)\n'
 'name:"La tierce en dessous — puis au-dessus",\n'
 'tempo:76, groove:"jazz",\n'
 'desc:"Le geste : Ré m7, Sol 7, Do 6/9 ; la main ne quitte pas les cases 2 à 7. La guitare joue l\'arpège sur les trois accords. Au 1er tour, il part une tierce sous la fondamentale (6-R-3-5) : Si m7♭5, Mi m7, La m7. C\'est doux, et la sixte se pose à la fin. Au 2e tour, il part une tierce au-dessus (3-5-7-9) : Fa maj7, Si m7♭5, Mi m7, et on finit sur la 9. Le sax tient des notes longues en fond. Pour improviser : choisis ton côté à chaque accord, dessous pour adoucir, dessus pour ouvrir.",\n'
 'phrase:'+J(S1)+', phrase2:'+J(S2)+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-tierce-dessous"'; b='{id:"jz-deux-noms-un-accord"'
assert t.count(a)==1; i=t.index(a); j=t.index(b,i); old=t[i:j]
E.append({'old_text':old,'new_text':grille}); t=t[:i]+grille+t[j:]
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1578.json','w'),ensure_ascii=False)
print("ok",len(E))
