# v1577 — leçon 2 : « La tierce en dessous » (jz-tierce-dessous). II-V-I en Do, 8 mesures : Ré m7 (2) – Sol 7 (2) – Do 6/9 (4).
# Tour 1 : arpèges 6-R-3-5 (la tierce en dessous) ; tour 2 : 3-5-7-9 (la tierce au-dessus). Guitare et sax un accord chacun, 76.
# Choix de Jérémy (03/12) : dessous puis dessus, 8 mesures, Do 6/9 x-3-2-2-3-3 (la sixte dans l'accord), un accord chacun, 76.
# Moteur : nouveau champ d'accord arpJoue2 = l'arpège affiché aux tours impairs (_gridTourAudible).
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
OPEN=[40,45,50,55,59,64]
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
#  nom, temps, doigté, gamme, notes de l'accord, arpège dessous (tour 1), notes, arpège dessus (tour 2), notes
A=[("Dm7",8,"x-5-7-5-6-x","D:1","D F A C","Bm7b5","B D F A","Fmaj7","F A C E"),
   ("G7",8,"3-x-3-4-3-x","G:4","G B D F","Em7","E G B D","Bm7b5","B D F A"),
   ("C6/9",16,"x-3-2-2-3-3","C:0","C E A D G","Am7","A C E G","Em7","E G B D")]
for nm,b,v,s,cn,a1,n1,a2,n2 in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
    assert {m%12 for m in ms}==pcs(cn),(nm,sorted(m%12 for m in ms))
    fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3, nm
    r=NO[nm[0]]
    assert (NO[a1[0]]-r)%12 in (9,11), (nm,"dessous : la 6 (ou la 7 sur ii, Si sur Ré = 6)")
    assert (NO[a2[0]]-r)%12 in (3,4), (nm,"dessus : la tierce")
# [temps, note, durée, (vib)] — V1 = tour 1 (dessous), V2 = tour 2 (dessus)
V1={0:[[0,"B3",1],[1,"D4",.5],[1.5,"F4",.5],[2,"A4",2,"vib"],[4,"F4",.5],[4.5,"D4",.5],[5,"B3",1.5,"vib"],[6.5,"D4",.5],[7,"F4",1]],
    1:[[0,"E4",1.5,"vib"],[1.5,"G4",.5],[2,"B4",1],[3,"D5",1],[4,"B4",.5],[4.5,"G4",.5],[5,"E4",1],[6,"D4",2,"vib"]],
    2:[[0,"A3",1],[1,"C4",1],[2,"E4",1],[3,"G4",1],[4,"A4",2,"vib"],[6,"G4",.5],[6.5,"E4",.5],[7,"C4",1],[8,"E4",1.5,"vib"],[9.5,"G4",.5],[10,"A4",1],[11,"C5",1],[12,"A4",4,"vib"]]}
V2={0:[[0,"F4",1],[1,"A4",1],[2,"C5",1],[3,"E5",1.5,"vib"],[4.5,"C5",.5],[5,"A4",1],[6,"F4",2,"vib"]],
    1:[[0,"B3",.5],[.5,"D4",.5],[1,"F4",.5],[1.5,"A4",2.5,"vib"],[4,"F4",1],[5,"D4",1],[6,"F4",.5],[6.5,"A4",1.5]],
    2:[[0,"E4",1],[1,"G4",1],[2,"B4",1],[3,"D5",1],[4,"E5",2,"vib"],[6,"D5",.5],[6.5,"B4",.5],[7,"G4",1],[8,"B4",1.5,"vib"],[9.5,"D5",.5],[10,"E5",1],[11,"G5",1],[12,"D5",4,"vib"]]}
G1={0:V1[0],2:V1[2]}; S1={1:V1[1]}; G2={1:V2[1]}; S2={0:V2[0],2:V2[2]}   # un accord chacun, la main passe d'un instrument à l'autre
for V,col in ((V1,6),(V2,8)):
    for i,ev in V.items():
        nm,b=A[i][0],A[i][1]; ap=pcs(A[i][col]); r0=NO[A[i][col-1][0]]
        assert ev[0][0]==0 and mid(ev[0][1])%12==r0,(nm,"commence sur la fondamentale de l'arpège")
        for e in ev:
            assert mid(e[1])%12 in ap and e[0]+e[2]<=b,(nm,e)
            gtr=(V is V1 and i in G1) or (V is V2 and i in G2)
            assert (57<=mid(e[1])<=72) if gtr else (57<=mid(e[1])<=79),(nm,e)
        assert abs(sum(e[2] for e in ev)-b)<1e-9 and all(ev[k][0]+ev[k][2]==ev[k+1][0] for k in range(len(ev)-1)),(nm,"legato sans trou")
assert mid(V1[2][-1][1])%12==9 and mid(V2[2][-1][1])%12==2   # finit sur la sixte (La) puis sur la 9 (Ré)
vus=[json.dumps(ev) for V in (V1,V2) for ev in V.values()]; assert len(vus)==len(set(vus))
DEB=[0,8,16]
glob=lambda d:[[e[1],DEB[k]+e[0],e[2]]+e[3:] for k in sorted(d) for e in d[k]]
def basse(i):
    r=NO[A[i][0][0]]; nr=NO[A[(i+1)%3][0][0]]; dlt=(nr-r)%12; dlt=dlt-12 if dlt>6 else dlt; ap=12+dlt-1; b=A[i][1]; out=[]
    for m in range(b//4): out+=[[4*m,12,2],[4*m+2,19,2]] if m<b//4-1 else [[4*m,12,2],[4*m+2,19,1],[4*m+3,ap,1]]
    return out
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
ch=",\n".join('{name:"%s",arpJoue:"%s",arpJoue2:"%s",position:4,beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:%s}'%(nm,a1,a2,b,v,s,J(basse(i)),J(G1.get(i,[])),J(G2.get(i,[]))) for i,(nm,b,v,s,cn,a1,n1,a2,n2) in enumerate(A))
grille=('{id:"jz-tierce-dessous", fondamentale:"nom", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:5.5, soloDb:8.5, basseDb:-2.5, rythmeDb:15,   /* v1577 : réglages de jz-arpege-atterrit (guitare et sax un accord chacun) */ root:"C", scale:"C:0", lecons:{voicings:2, harmonique:3},   // v1577 — Jérémy (03/12), leçon 2 sur 5 : dessous puis dessus, 8 mesures, Do 6/9, un accord chacun, 76 (ses choix)\n'
 'name:"La tierce en dessous — puis au-dessus",\n'
 'tempo:76, groove:"jazz",\n'
 'desc:"Le geste : Ré m7, Sol 7, Do 6/9 ; la main ne quitte pas les cases 2 à 7. Au 1er tour, chaque arpège part une tierce sous la fondamentale (6-R-3-5) : Si m7♭5 sur Ré m7, Mi m7 sur Sol 7, La m7 sur Do 6/9. C\'est doux, et la sixte se pose à la fin. Au 2e tour, il part une tierce au-dessus (3-5-7-9) : Fa maj7, Si m7♭5, Mi m7, et on finit sur la 9. Le même Si m7♭5 sert deux fois, sous Ré m7 puis sur Sol 7. Guitare et sax un accord chacun. Pour improviser : choisis ton côté à chaque accord, dessous pour adoucir, dessus pour ouvrir.",\n'
 'phrase:'+J(glob(S1))+', phrase2:'+J(glob(S2))+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-deux-noms-un-accord"'; rep(a,grille+a)
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["jz-tierce-dessous","nouvelle v1577 : la tierce en dessous, puis au-dessus (leçon d\'arpèges)"],   // v1577\n')
# moteur : arpJoue2 aux tours impairs
rep('let _gridAudibleIdx=0, _gridReprise=null;','let _gridAudibleIdx=0, _gridReprise=null; var _gridTourAudible=0;   // v1577 : tour en cours (arpJoue2 aux tours impairs)')
rep('_gridAudibleIdx=chordIdx % gr.chords.length;   // point de reprise pour la pause','_gridAudibleIdx=chordIdx % gr.chords.length;   // point de reprise pour la pause\n_gridTourAudible=Math.floor(chordIdx/gr.chords.length)-(gr.intro|0);   // v1577')
rep('''if(chord && chord.arpJoue){ try{   // v1553''','''if(chord && chord.arpJoue2 && typeof _gridPlayOn!=="undefined" && _gridPlayOn && _gridTourAudible%2===1) chord=Object.assign({},chord,{arpJoue:chord.arpJoue2});   // v1577 : au 2e tour, l'arpège du 2e tour (leçon « La tierce en dessous »)
if(chord && chord.arpJoue){ try{   // v1553''')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1577.json','w'),ensure_ascii=False)
print("ok",len(E))
