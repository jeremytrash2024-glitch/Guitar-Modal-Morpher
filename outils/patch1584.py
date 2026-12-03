# v1584 — leçon 5 : « L'arpège qui marche » (jz-basse-marche). Grille de la leçon 4 (Mi m7 – La m7 – Ré 7 – Sol maj7 – Do maj7 – Si 7,
# 2 mesures chacun, doigtés de Jérémy), Jazz swing 100, contrebasse. La basse marche en noires :
#   tour 1 : mesure 1 R-3-5-3, mesure 2 R, deux notes de l'accord vers la suite, puis un demi-ton SOUS la fondamentale suivante ;
#   tour 2 : mesure 1 R-3-5-7, mesure 2 pareil mais l'approche arrive un demi-ton AU-DESSUS.
# Pas de Solo guitare ; sax en notes longues. Moteur : nouveau champ d'accord basseLigne2 (aux tours impairs).
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
NOMS=['Do','Do#','Ré','Ré#','Mi','Fa','Fa#','Sol','Sol#','La','La#','Si']
OPEN=[40,45,50,55,59,64]
pcs=lambda s:[(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()]
A=[("Em7","x-7-9-7-8-x","E:5","E G B D"),("Am7","5-x-5-5-5-x","A:1","A C E G"),("D7","x-5-7-5-7-x","D:4","D F# A C"),
   ("Gmaj7","x-x-5-7-7-7","G:0","G B D F#"),("Cmaj7","8-x-9-9-8-x","C:3","C E G B"),("B7","7-x-7-8-7-x","E:harmonicMinor:4","B D# F# A")]
for nm,v,s,cn in A:
    f=v.split('-'); ms=[OPEN[i]+int(x) for i,x in enumerate(f) if x!='x']; assert {m%12 for m in ms}==set(pcs(cn)),nm
base=lambda i:28+((pcs(A[i][3])[0]-4)%12)     # registre du moteur (_bassDepuisNom), rel 0
LO,HI=28,58                                    # Mi1 à La#2 (hauteur réelle)
def tours(dessus):
    R=[40]                                     # Mi m7 sur Mi2, au début de chaque tour
    for i in range(1,6):
        prev5=R[-1]; c=[m for m in (base(i),base(i)+12) if m+11<=HI] or [base(i)]; R.append(min(c,key=lambda m:abs(m-prev5)))
    lignes=[]
    for i in range(6):
        r=R[i]; iv=[(q-pcs(A[i][3])[0])%12 for q in pcs(A[i][3])]   # 0, 3e, 5te, 7e
        t3,t5,t7=r+iv[1],r+iv[2],r+iv[3]
        m1=[r,t3,t5,(t7 if dessus else t3)]
        cible=R[i+1] if i<5 else 40; ap=cible+(1 if dessus else -1)
        tons=sorted({r+k*12+x for k in (-1,0,1) for x in iv if LO<=r+k*12+x<=HI})
        best=None
        for x in tons:
            for y in tons:
                if x==r or y==r or y==x or y==ap: continue
                pas=[x-r,y-x,ap-y]
                if any(abs(s)>7 or s==0 for s in pas): continue
                demi_tours=sum(1 for k in range(2) if pas[k]*pas[k+1]<0)
                cout=sum(abs(s) for s in pas)+4*demi_tours
                if best is None or cout<best[0]: best=(cout,x,y)
        assert best,(i,r,ap)
        x,y=best[1],best[2]
        m2=[r,x,y,ap]
        lignes.append(m1+m2)
    return R,lignes
R1,L1=tours(False); R2,L2=tours(True)
for R,L,dessus in ((R1,L1,False),(R2,L2,True)):
    for i,l in enumerate(L):
        assert all(LO<=m<=HI for m in l),(i,l)
        ap=l[7]; nxt=R[i+1] if i<5 else 40
        assert ap-nxt==(1 if dessus else -1),(i,ap,nxt)
        tons={x%12 for x in pcs(A[i][3])}
        assert all(m%12 in tons for m in l[:7]),(i,l)
        assert (l[3]-l[0])%12 in ((10,11) if dessus else (3,4)),(i,l)
        for k in range(7): assert abs(l[k+1]-l[k])<=12,(i,l)
def basseLigne(i,l): return [[k,l[k]-base(i),1] for k in range(8)]
nomN=lambda m:NOMS[m%12]+str(m//12-1)
for L in (L1,L2): print(" | ".join(" ".join(nomN(m) for m in l) for l in L))
S1=[["G4",1,6.5],["G4",9,6.5],["F#4",17,6.5],["F#4",25,6.5],["E4",33,6.5],["D#4",41,6.5]]
S2=[["D5",1,6.5],["C5",9,6.5],["C5",17,6.5],["B4",25,6.5],["B4",33,6.5],["A4",41,6.5]]
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
SAX,BAS,RY=sys.argv[3],sys.argv[4],sys.argv[5]
ch=",\n".join('{name:"%s",beats:8,voicing:"%s",scale:"%s",basseLigne:%s,basseLigne2:%s}'%(nm,v,s,J(basseLigne(i,L1[i])),J(basseLigne(i,L2[i]))) for i,(nm,v,s,cn) in enumerate(A))
grille=('{id:"jz-basse-marche", fondamentale:"nom", soloAuto:false, phraseAuto:true, phraseSon:"sax", phraseDb:'+SAX+', basseSon:"uprightReel", basseHauteurReelle:true, basseDb:'+BAS+', basseHarmoniques:-6, rythmeDb:'+RY+', root:"E", scale:"E:5", lecons:{basses:3, cadences:1},   // v1584 — Jérémy (03/12), leçon d\'arpèges 5 sur 5 : grille de la leçon 4, R-3-5 + approche puis avec la 7, rythmique + sax, swing 100 (ses choix)\n'
 'name:"L\'arpège qui marche — à la basse",\n'
 'tempo:100, groove:"jazz",\n'
 'desc:"Le geste (basse) : une note par temps. Mesure 1 : fondamentale, tierce, quinte, tierce. Mesure 2 : la fondamentale, deux notes de l\'accord qui vont vers le suivant, et la 4e note tombe à un demi-ton de la fondamentale qui arrive. Au 1er tour, ce demi-ton est en dessous ; au 2e tour, la mesure 1 monte jusqu\'à la 7 et le demi-ton arrive par-dessus. Mi m7, La m7, Ré 7, Sol maj7, Do maj7, Si 7, deux mesures chacun. Pas de Solo : écoute la contrebasse, puis joue-la avec elle.",\n'
 'phrase:'+J(S1)+', phrase2:'+J(S2)+',\n'
 'chords:['+ch+']},\n')
a='{id:"jz-deux-noms-un-accord"'; rep(a,grille+a)
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["jz-basse-marche","nouvelle v1584 : l\'arpège qui marche, à la basse (leçon d\'arpèges)"],   // v1584\n')
# moteur : basseLigne2 aux tours impairs
rep('''function _gridBassEventsForBar(chord, o){
o=o||{};''','''function _gridBassEventsForBar(chord, o){
o=o||{};
if(chord && Array.isArray(chord.basseLigne2) && chord.basseLigne2.length && o.tour%2===1) chord=Object.assign({},chord,{basseLigne:chord.basseLigne2});   // v1584 : la ligne de basse du 2e tour''')
rep('''const evs=_gridBassEventsForBar(chord, {barIdx:g.bar, barBeats:g.beats, fifthUp:fifthUp,''','''const evs=_gridBassEventsForBar(chord, {tour:(gr && gr.chords && gr.chords.length) ? Math.floor(chordIdx/gr.chords.length)-(gr.intro|0) : 0, barIdx:g.bar, barBeats:g.beats, fifthUp:fifthUp,''')
rep('''const evs=pedaleJouee ? [] : _gridBassEventsForBar(chord, {barIdx:bar, barBeats:barBeats, fifthUp:fifthUp,''','''const evs=pedaleJouee ? [] : _gridBassEventsForBar(chord, {tour:(gr && gr.chords && gr.chords.length) ? Math.floor(chordIdx/gr.chords.length)-(gr.intro|0) : 0, barIdx:bar, barBeats:barBeats, fifthUp:fifthUp,''')
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1584.json','w'),ensure_ascii=False)
print("ok",len(E))
