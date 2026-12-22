import sys,json
# appel : python3 outils/patch1776.py -7 12.6 -1 -1.5  (rythmeDb, basseDbSynth, soloDb, phraseDb mesurés)
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1776 — « Sortir d'un demi-ton » refaite sur la recette de « La forme à deux noms » (v1775, Jérémy : « oui, c'est bien mieux »).
# Le même instrument joue une phrase, la même une case plus haut, puis la résout ; basse et guitare ne bougent jamais. Rôles échangés au 2e tour.
rep('>v1775 · 22/12</div>','>v1776 · 22/12</div>')
rep('const NOUVEAUTES=[\n','const NOUVEAUTES=[\n["fus-side-slip-la","v1776 : sortir d\'un demi-ton refaite — nylon qui coupe net, basse, sax et Solo écrits (Fusion)"],   // v1776\n')
NT=["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def up(L):
    o=[]
    for n in L:
        k=NT.index(n[1][:-1])+1; o.append([n[0],NT[k%12]+str(int(n[1][-1])+k//12)]+n[2:])
    return o
def court(L,d): return L[:-1]+[[L[-1][0],L[-1][1],d]]   # dehors, la dernière note est plus courte : on revient
V="vib"
P=[[.5,"E5",.5],[1,"G5",.5],[1.5,"F#5",.5],[2,"C#5",1.5],[3.5,"E5",.5],[4,"B4",2,V]]
Pr=[[0,"C#5",1],[1,"E5",.5],[1.5,"A5",1.5,V],[3,"G5",.5],[3.5,"F#5",.5],[4,"E5",2.5,V]]
Q=[[.5,"A5",.5],[1,"G5",.5],[1.5,"E5",.5],[2,"D5",1.5],[3.5,"C5",.5],[4,"A4",2,V]]
Qr=[[0,"A4",1],[1,"C5",.5],[1.5,"E5",1.5,V],[3,"D5",.5],[3.5,"C5",.5],[4,"E5",2.5,V]]
X=[[.5,"D5",.5],[1,"F5",.5],[1.5,"G#5",1],[2.5,"G5",.5],[3,"F5",1],[4,"D5",.5],[4.5,"C5",.5],[5,"A#4",1]]
Z=[[0,"A4",1],[1,"D5",.5],[1.5,"E5",1.5,V],[3,"G5",.5],[3.5,"E5",.5],[4,"D5",2.5,V]]
P2=[[0,"C#5",.5],[.5,"E5",.5],[1,"G5",1],[2,"F#5",.25],[2.25,"G5",.25],[2.5,"E5",1.5,V],[4,"C#5",.5],[4.5,"B4",.5],[5,"A4",1.5]]
P2r=[[0,"A4",.5],[.5,"B4",.5],[1,"C#5",.5],[1.5,"E5",.5],[2,"A5",2,V],[4,"G5",.5],[4.5,"E5",.5],[5,"C#5",2,V]]
Q2=[[.5,"D5",.5],[1,"E5",.5],[1.5,"G5",1.5],[3,"E5",.5],[3.5,"D5",.5],[4,"C5",2,V]]
Q2r=[[0,"D5",.5],[.5,"E5",.5],[1,"A5",2,V],[3,"G5",.5],[3.5,"E5",.5],[4,"D5",2.5,V]]
X2=[[.5,"F5",.5],[1,"G#5",.5],[1.5,"A#5",1],[2.5,"G#5",.5],[3,"G5",.5],[3.5,"F5",.5],[4,"D5",1],[5,"C5",1]]
Z2=[[0,"C5",.5],[.5,"D5",.5],[1,"E5",1.5,V],[2.5,"G5",.5],[3,"A5",1],[4,"E5",2.5,V]]
T1=[P,court(up(P),1.5),Pr, Q,court(up(Q),1.5),Qr, X,Z]; T2=[P2,court(up(P2),1),P2r, Q2,court(up(Q2),1.5),Q2r, X2,Z2]
SAX1={0,1,2,6}   # 1er tour : sax sur le La 7 (et la dernière sortie), guitare sur le Ré m9 ; 2e tour : l'inverse
A=("A7","5-x-5-6-5-x"); D=("Dm9","x-5-3-5-5-x")
CH=[(A,"A:4",0,-1),(A,"A#:4",1,-1),(A,"A:4",0,4),(D,"D:1",0,-1),(D,"D#:1",1,-1),(D,"D:1",0,-4),(A,"A#:4",1,4),(D,"D:1",0,-4)]
j=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
ph=[];ph2=[];out=[]
for i,((nom,v),sc,sl,app) in enumerate(CH):
    dec=lambda L:[[8*i+n[0],n] for n in L]
    if i in SAX1: ph+=[[n[1],8*i+n[0]]+n[2:] for n in T1[i]]; s1=[]; s2=T2[i]
    else: ph2+=[[n[1],8*i+n[0]]+n[2:] for n in T2[i]]; s1=T1[i]; s2=[]
    b1=[[0,0,.75],[1.75,0,.5],[2.5,7,1.25],[4,0,.75],[5.75,0,.5],[6.5,7,1.25]]
    b2=[[0,0,.5],[.75,12,.25],[1.75,0,.5],[2.5,7,.5],[3,10,.5],[4,0,.5],[4.75,12,.25],[5.75,0,.5],[6.5,7,.5],[7,10,.5],[7.5,app,.5]]
    out.append('{name:"%s",beats:8,voicing:"%s",scale:"%s",%sbasseLigne:%s,basseLigne2:%s,soloEcrit:%s,soloEcrit2:%s}'%(nom,v,sc,'slip:1,' if sl else '',j(b1),j(b2),j(s1),j(s2)))
a=s.index('{id:"fus-side-slip-la"'); b=s.index('{id:"fus-side-slip-la-bas"')
s=s[:a]+'''{id:"fus-side-slip-la", coupsNets:{sec:0.13, tient:2.25, temps:0.64}, root:"A", scale:"A:4", lecons:{immobile:2, dominantes:4, frottements:4}, feel:"droit", fondamentale:"nom", voix:"nylon", nappeAccord:true, phraseAuto:true, soloAuto:true, phraseSon:"sax", soloGuitare:"electric", soloSon:"claire", rythmeDb:%s, basseDbSynth:%s, soloDb:%s, phraseDb:%s,   /* v1776 : refaite dans le son de « La forme à deux noms » (v1775) ; sur les accords slip, la phrase d'avant une case plus haut */
name:"Sortir d'un demi-ton — side-slipping en La", tempo:96, groove:"funkFusion",
desc:"Le geste : La 7, puis Ré m9 ; la main et la basse ne sortent jamais. C'est la mélodie qui sort : une phrase, la même une case plus haut, puis elle revient se poser. Pour improviser : fais pareil avec ta phrase, La mixolydien puis Sib mixolydien, Ré dorien puis Mib dorien, et reviens d'une case sur une note de l'accord.",
phrase:%s,
phrase2:%s,
chords:['''%(*sys.argv[1:5],j(ph),j(ph2))+',\n'.join(out)+']},\n'+s[b:]
open(p,'w',encoding='utf-8').write(s); print("ok")
