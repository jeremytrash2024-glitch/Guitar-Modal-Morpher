# v1569 — quatre grilles Jazz « un accord change de rôle », Solo en arpèges de la 7e (7-9-11-13) ; choix de Jérémy (02/12) : les quatre, tempos variés
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
NM=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
OPEN=[40,45,50,55,59,64]
def pc(n):
    v=NO[n[0]]
    for c in n[1:]:
        if c=='#': v+=1
        if c=='b': v-=1
    return v%12
def racine(nom): return nom[:2] if len(nom)>1 and nom[1] in '#b' else nom[:1]
def qual(nom):
    q=nom[len(racine(nom)):]
    if 'm7b5' in q: return (3,6)
    if 'alt' in q or '#5' in q: return (4,8)
    if q.startswith('m') and not q.startswith('maj'): return (3,7)
    return (4,7)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
# motifs : (indice dans l'arpège 0-3, temps, durée[, vib])
TPL=[[(0,0,.5),(1,.5,.5),(2,1,.5),(3,1.5,2,1)],
     [(3,0,.5),(2,.5,.5),(1,1,.5),(0,1.5,2,1)],
     [(0,0,1),(2,1,1),(3,2,2,1)],
     [(1,.5,.5),(2,1,.5),(3,1.5,.5),(2,2,2,1)],
     [(3,0,1.5,1),(1,1.5,.5),(0,2,.5),(1,2.5,1.5,1)],
     [(2,0,.5),(0,.5,.5),(1,1,.5),(3,1.5,2.5,1)],
     [(0,.5,.5),(1,1,.5),(2,1.5,.5),(3,2,.5),(2,2.5,1.5,1)],
     [(3,0,.5),(1,.5,.5),(2,1,1),(0,2,2,1)]]
def empile(arp,lo,hi):
    ps=[]; x=47
    for n in arp:
        v=pc(n); x=x+1+((v-(x+1))%12); ps.append(x)
    best=min(range(-1,4),key=lambda k:max(0,lo-(ps[0]+12*k))+max(0,(ps[-1]+12*k)-hi))
    ps=[q+12*best for q in ps]; assert ps[0]>=lo-4 and ps[-1]<=hi+3,(arp,ps); return ps
def motif(arp,ti,lo,hi,evite):
    ps=empile(arp,lo,hi); m=[list(e) for e in TPL[ti]]
    if m[-1][0] in evite: m[-1][0]=3 if (3 not in evite and m[-2][0]!=3) else 1
    return [(NM[ps[e[0]]%12]+str(ps[e[0]]//12-1),e[1],e[2])+(("vib",) if len(e)>3 else ()) for e in m]
def basse(i,ch,style):
    nom,b=ch[i][0],ch[i][1]; r=pc(racine(nom)); nr=pc(racine(ch[(i+1)%len(ch)][0])); d=(nr-r)%12; d=d-12 if d>6 else d
    tq,fq=qual(nom); app=12+d-1
    if style=="bossa": L=[[0,12,1.5],[1.5,12+fq,.5],[2,12+fq,2]]
    elif style=="ballade": L=[[0,12,2],[2,12+fq,1],[3,app,1]]
    else: L=[[0,12,1],[1,12+tq,1],[2,12+fq,1],[3,app,1]]
    if b==8:
        if style=="swing": L=[[0,12,1],[1,12+tq,1],[2,12+fq,1],[3,12+tq+5 if tq==4 else 22,1],[4,24,1],[5,12+fq,1],[6,12+tq,1],[7,app,1]]
        else: L=[[e[0],e[1],e[2]] for e in L]+[[e[0]+4,e[1] if e[0]<3 else e[1],e[2]] for e in (L if style=="bossa" else [[0,12,2],[2,12+fq,1],[3,app,1]])]
        if style=="ballade": L[2]=[3,12+fq,1]
    return L
GR=[
 dict(id="jz-majeur-devient-mineur", name="Le majeur devient mineur — Do maj7 → Do m7", tempo=72, groove="jazz", style="ballade", root="C", scale="C:0",
  desc="Le geste : II-V-I en Do, puis Do maj7 devient Do m7 — la tierce et la 7e descendent d'un demi-ton, et Do m7 devient le II d'un II-V-I en Si♭. Em7♭5 et A7alt te ramènent au début. Pour improviser, un arpège sur la 7e de chaque accord (7-9-11-13) : Dm9 → Cmaj7, G13 → Fmaj7, Cmaj7 → Bm7, Cm7 → B♭maj7, F7alt → E♭m7♭5, B♭maj7 → Am7, Em7♭5 → Dm7, A7alt → Gm7♭5.",
  ch=[("Dm9",4,"x-5-3-5-5-x","D:1","D F C E","Cmaj7","C E G B",()),
      ("G13",4,"3-x-3-4-5-x","G:4","G F B E","Fmaj7","F A C E",(2,)),
      ("Cmaj7",4,"x-3-5-4-5-x","C:3","C G B E","Bm7","B D F# A",()),
      ("Cm7",4,"x-3-5-3-4-x","C:1","C G A# D#","Bbmaj7","A# D F A",()),
      ("F7alt",4,"x-6-7-6-7-x","F:melodicMinor:6","D# A C# F#","Ebm7b5","D# F# A C#",()),
      ("Bbmaj7",4,"6-x-7-7-6-x","Bb:3","A# A D F","Am7","A C E G",()),
      ("Em7b5",4,"x-7-8-7-8-x","E:6","E A# D G","Dm7","D F A C",()),
      ("A7alt",4,"x-x-5-6-6-6","A:melodicMinor:6","G C# F A#","Gm7b5","G A# C# F",())]),
 dict(id="jz-dominante-trompeuse", name="La dominante qui ne résout pas — E7 → Fa", tempo=112, groove="jazz", style="swing", root="A", scale="A:1",
  desc="Le geste : Mi 7 annonce La mineur… et tombe sur Fa maj7 : le Sol# monte au La, la main glisse d'une case. Au deuxième passage, Mi 7 résout vraiment sur La m9. Pour improviser, un arpège sur la 7e de chaque accord (7-9-11-13) : Bm7♭5 → Am7, E7alt → Dm7♭5, Fmaj7 → Em7, Dm7 → Cmaj7, Am9 → Gmaj7.",
  ch=[("Bm7b5",4,"7-x-7-7-6-x","B:6","B A D F","Am7","A C E G",()),
      ("E7alt",4,"x-7-6-7-8-x","E:melodicMinor:6","E G# D G","Dm7b5","D F G# C",()),
      ("Fmaj7",4,"x-8-10-9-10-x","F:3","F C E A","Em7","E G B D",()),
      ("Dm7",4,"10-x-10-10-10-x","D:1","D C F A","Cmaj7","C E G B",()),
      ("Bm7b5",4,"7-x-7-7-6-x","B:6","B A D F","Am7","A C E G",()),
      ("E7alt",4,"x-7-6-7-8-x","E:melodicMinor:6","E G# D G","Dm7b5","D F G# C",()),
      ("Am9",8,"5-x-5-5-5-7","A:1","A G C E B","Gmaj7","G B D F#",())]),
 dict(id="jz-trois-paliers-role", name="Trois paliers — chaque tonique devient dominante", tempo=124, groove="bossa", style="bossa", root="G", scale="G:0",
  desc="Le geste : Sol maj7 devient Sol 7 (le Fa# descend au Fa) et t'emmène en Do ; Do maj7 devient Do 7 (le Si descend au Si♭) et t'emmène en Fa ; Mi 7 te ramène au début. Pour improviser, un arpège sur la 7e de chaque accord (7-9-11-13) : Am7 → Gmaj7, D9 → Cmaj7, Gmaj7 → F#m7, G7alt → Fm7♭5, Cmaj7 → Bm7, C7alt → B♭m7♭5, Fmaj7 → Em7, E7alt → Dm7♭5.",
  ch=[("Am7",4,"5-x-5-5-5-x","A:1","A G C E","Gmaj7","G B D F#",()),
      ("D9",4,"x-5-4-5-5-5","D:4","D F# C E A","Cmaj7","C E G B",(2,)),
      ("Gmaj7",4,"3-x-4-4-3-x","G:3","G F# B D","F#m7","F# A C# E",()),
      ("G7alt",4,"x-x-3-4-4-4","G:melodicMinor:6","F B D# G#","Fm7b5","F G# B D#",()),
      ("Cmaj7",4,"x-3-5-4-5-x","C:3","C G B E","Bm7","B D F# A",()),
      ("C7alt",4,"x-3-2-3-4-x","C:melodicMinor:6","C E A# D#","Bbm7b5","A# C# E G#",()),
      ("Fmaj7",4,"x-x-3-5-5-5","F:3","F C E A","Em7","E G B D",()),
      ("E7alt",4,"x-5-6-5-6-x","E:melodicMinor:6","D G# C F","Dm7b5","D F G# C",())]),
 dict(id="jz-triton-change-de-nom", name="Le triton qui change de nom — G13 = D♭7#9", tempo=100, groove="jazz", style="swing", root="C", scale="C:0",
  desc="Le geste : les trois doigts du haut (Fa Si Mi) ne bougent pas ; avec Sol en basse c'est G13, avec Ré♭ en basse c'est D♭7#9. Le même triton mène à Do… puis à Sol♭, et G13 te ramène à la maison. Pour improviser, un arpège sur la 7e de chaque accord (7-9-11-13) : Dm9 → Cmaj7, G13 → Fmaj7, Cmaj7 → Bm7, D♭7#9 → Bm7♭5, G♭maj7 → Fm7.",
  ch=[("Dm9",4,"x-5-3-5-5-x","D:1","D F C E","Cmaj7","C E G B",()),
      ("G13",4,"3-x-3-4-5-x","G:4","G F B E","Fmaj7","F A C E",(2,)),
      ("Cmaj7",4,"x-3-5-4-5-x","C:3","C G B E","Bm7","B D F# A",()),
      ("Db7#9",4,"x-4-3-4-5-x","Db:melodicMinor:6","C# F B E","Bm7b5","B D F A",()),
      ("Gbmaj7",4,"2-x-3-3-2-x","Gb:3","F# F A# C#","Fm7","F G# C D#",()),
      ("G13",4,"3-x-3-4-5-x","G:4","G F B E","Fmaj7","F A C E",(2,)),
      ("Cmaj7",8,"x-3-5-4-5-x","C:3","C G B E","Bm7","B D F# A",())])]
GR[0]["tempo"]=72
NIV={"ballade":dict(phraseDb=5.5,soloDb=8.5,basseDb=-2.5,rythmeDb=15),"swing":dict(phraseDb=5.5,soloDb=8,basseDb=-3.5,rythmeDb=15),"bossa":dict(phraseDb=5.5,soloDb=8,basseDb=-3.5,rythmeDb=19)}
if len(sys.argv)>3: NIV.update(json.loads(open(sys.argv[3]).read()))
blocs=[]; vus=set()
for gi,g in enumerate(GR):
    ch=g["ch"]
    for nm,b,v,s,cn,aj,an,ev in ch:
        f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']
        assert {m%12 for m in ms}=={pc(x) for x in cn.split()},(g["id"],nm,sorted(m%12 for m in ms))
        fr=[int(x) for x in f if x!='x']; assert max(fr)-min(fr)<=3 and min(fr)>1,(g["id"],nm)
        tq,fq=qual(nm); r=pc(racine(nm)); a=[pc(x) for x in an.split()]
        assert (a[0]-r)%12 in (10,11),(nm,"l'arpège part de la 7e")
    mes=[]
    for i,c in enumerate(ch): mes+= [(i,0)] if c[1]==4 else [(i,0),(i,4)]
    assert len(mes)==8
    solo1={i:[] for i in range(len(ch))}; solo2={i:[] for i in range(len(ch))}; ph1=[]; ph2=[]
    deb=[sum(c[1] for c in ch[:i]) for i in range(len(ch))]
    for k,(i,off) in enumerate(mes):
        arp=ch[i][6].split(); ev=ch[i][7]
        for tour in (0,1):
            guit=(k%2==0)==(tour==0); ti=(k*3+tour*7+gi)%8
            m=motif(arp,ti,59 if guit else 64,77 if guit else 79,ev)
            key=J(m)+str(gi)+str(k); 
            if guit: (solo1 if tour==0 else solo2)[i]+= [[e[1]+off,e[0],e[2]]+list(e[3:]) for e in m]
            else: (ph1 if tour==0 else ph2).extend([[e[0],deb[i]+off+e[1],e[2]]+list(e[3:]) for e in m])
    # aucun motif répété dans une grille
    rel=lambda L:J([[e[0]-L[0][0]]+e[1:] for e in L])
    allm=[]
    for d in (solo1,solo2):
        for i in d:
            if not d[i]: continue
            for off in (0,4):
                part=[e for e in d[i] if off<=e[0]<off+4]
                if part: allm.append(rel(part))
    assert len(allm)==len(set(allm)),g['id']
    chs=",\n".join('{name:"%s",arpJoue:"%s",position:5,beats:%d,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s,soloEcrit2:%s}'%(nm,aj,b,v,s,J(basse(i,ch,g["style"])),J(solo1[i]),J(solo2[i])) for i,(nm,b,v,s,cn,aj,an,ev) in enumerate(ch))
    n=NIV[g["style"]]
    blocs.append('{id:"%s", fondamentale:"nom", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:%s, soloDb:%s, basseDb:%s, rythmeDb:%s, root:"%s", scale:"%s", lecons:{voicings:2, harmonique:3, immobile:1},   // v1569 — série « un accord change de rôle », Solo en arpèges de la 7e (choix de Jérémy, 02/12)\nname:"%s",\ntempo:%d, groove:"%s",\ndesc:"%s",\nphrase:%s, phrase2:%s,\nchords:[%s]},\n'%(g["id"],n["phraseDb"],n["soloDb"],n["basseDb"],n["rythmeDb"],g["root"],g["scale"],g["name"],g["tempo"],g["groove"],g["desc"].replace('"','\\"'),J(ph1),J(ph2),chs))
grille="".join(blocs)
a='{id:"jz-deux-noms-un-accord"'; assert t.count('\n'+a)==1
i=t.index('\n'+a)+1; prev=t[i-80:i]; t=t[:i]+grille+t[i:]; E.append({'old_text':prev+a,'new_text':prev+grille+a})
a2='const NOUVEAUTES=[\n'; ln=''.join('["%s","nouvelle v1569 : %s"],   // v1569\n'%(g["id"],g["name"].split(" — ")[0].lower()) for g in GR)
assert t.count(a2)==1; t=t.replace(a2,a2+ln,1); E.insert(0,{'old_text':a2,'new_text':a2+ln})
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1569.json','w'),ensure_ascii=False)
print("ok",len(E))
