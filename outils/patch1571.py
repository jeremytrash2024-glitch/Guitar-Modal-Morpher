# v1571 — solos réécrits à la main pour les trois autres grilles de la série (modèle : v1570, « c'est déjà beaucoup mieux »)
import sys, json, re
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:70],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
T=1/3; r3=lambda x:round(x,3)
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
G={}
# --- Le majeur devient mineur (ballade 72) : Dm9 G13 Cmaj7 Cm7 F7alt Bbmaj7 Em7b5 A7alt
G["jz-majeur-devient-mineur"]=dict(DEB=[0,4,8,12,16,20,24,28], niv=("phraseDb:5.5, soloDb:8.5","phraseDb:5, soloDb:8"),
 S1={0:[[1,"E4",0.5,"fantôme"],[1.5,"G4",0.5],[2,"B4",2,"glissé½ vib"]],
     2:[[0,"D5",0.25,"fantôme"],[0.25,"C#5",0.25,"fantôme"],[0.5,"B4",1.5,"fort vib"],[2.5,"A4",0.5],[3,"F#4",0.5],[3.5,"D4",0.5]],
     4:[[0,"C#5",0.25],[0.25,"A4",0.25],[0.5,"F#4",0.25],[0.75,"D#4",0.25],[1,"E4",0.25,"fantôme"],[1.25,"F#4",0.25],[1.5,"A4",0.5,"fort"],[2,"C#5",1.5,"glissé½ vib"]],
     6:[[0,"D4",T],[T,"A4",T,"fort"],[2*T,"F4",T],[1,"D4",T],[1+T,"C5",T,"fort"],[1+2*T,"F4",T],[2,"A4",2,"tiré½ vib"]]},
 S2={1:[[0.5,"F4",0.125],[0.625,"A4",0.125],[0.75,"C5",0.125],[0.875,"E5",1.625,"fort vib"],[3,"A4",0.5,"fantôme"],[3.5,"F4",0.5]],
     3:[[0,"A4",0.5,"fantôme"],[0.5,"A#4",3,"tiré½ vib"]],
     4:[[3.5,"D#4",0.5,"fantôme"]],
     5:[[0,"E4",1.5,"glissé½ vib"],[2,"G4",T],[2+T,"A4",T],[2+2*T,"C5",T],[3,"E5",1,"vib"]],
     7:[[0.5,"G4",0.5],[1,"A#4",0.5,"tiré½"],[1.5,"C#5",0.5],[2,"F5",0.5,"fort"],[2.5,"C#5",1.5,"glissé½ vib"]]},
 P1=[["A4",4.5,T],["C5",4.5+T,T],["E5",4.5+2*T,T,"fort"],["F5",5.5,1],["E5",6.5,1.5,"vib"],
     ["A#4",12,1.5,"fort vib"],["A4",13.5,0.5],["F4",14,0.5],["D4",14.5,0.5,"fantôme"],["F4",15,1],
     ["G#4",19.5,0.5,"fantôme"],["A4",20,2,"vib"],["E5",22.5,0.5],["C5",23,1],
     ["F5",28,T],["C#5",28+T,T],["A#4",28+2*T,T],["G4",29,0.5],["A#4",29.5,0.5],["C#5",30,2,"vib"]],
 P2=[["D5",0,0.5,"fort"],["B4",0.5,0.5],["G4",1,0.5],["E4",1.5,0.5],["C5",2,0.5,"fantôme"],["B4",2.5,1.5,"vib"],
     ["F#5",8.5,2,"vib"],["E5",10.5,0.5,"fantôme"],["D5",11,1],
     ["A#4",16.5,0.25],["G#4",16.75,0.25],["A4",17,1,"fort"],["C#5",18,0.5],["D#5",18.5,0.5],["F#5",19,0.5],
     ["A5",24,0.25],["F5",24.25,0.25],["D5",24.5,0.25],["C5",24.75,0.25],["A4",25,0.25],["F4",25.25,0.25],["D4",25.5,0.5],["F4",26,2,"vib"]])
# --- Trois paliers (bossa 124) : Am7 D9 Gmaj7 G7alt Cmaj7 C7alt Fmaj7 E7alt
G["jz-trois-paliers-role"]=dict(DEB=[0,4,8,12,16,20,24,28], niv=("phraseDb:5.5, soloDb:8","phraseDb:5, soloDb:6.5"),
 S1={0:[[0,"G4",0.75],[0.75,"B4",0.75,"fort"],[1.5,"D5",1,"vib"],[3,"F#4",0.5,"fantôme"],[3.5,"G4",0.5]],
     2:[[0,"F#4",0.125],[0.125,"A4",0.125],[0.25,"C#5",0.125],[0.375,"E5",1.125,"fort vib"],[2,"C#5",0.5],[2.5,"A4",1,"vib"]],
     4:[[0,"D4",T],[T,"A4",T,"fort"],[2*T,"F#4",T],[1,"D4",T],[1+T,"B4",T,"fort"],[1+2*T,"F#4",T],[2,"A4",1.5,"vib"]],
     6:[[0,"D5",0.25],[0.25,"B4",0.25],[0.5,"G4",0.25],[0.75,"E4",0.25],[1,"D4",0.5,"fantôme"],[1.5,"B4",2,"glissé½ vib"]]},
 S2={0:[[3.5,"D#4",0.5,"fantôme"]],
     1:[[0,"E4",1,"fort"],[1,"G4",T],[1+T,"B4",T],[1+2*T,"C5",T],[2,"E5",1.5,"vib"]],
     3:[[0,"F#4",0.5,"fantôme"],[0.5,"F4",3,"fort vib"]],
     4:[[3.5,"B4",0.5,"fantôme"]],
     5:[[0,"A#4",1.5,"tiré½ vib"],[2,"G#4",0.5],[2.5,"E4",0.5],[3,"C#4",1,"fantôme"]],
     7:[[0.5,"C5",0.125],[0.625,"G#4",0.125],[0.75,"F4",0.125],[0.875,"D4",0.125],[1,"D#4",0.5,"fantôme"],[1.5,"F4",0.5],[2,"G#4",2,"glissé½ vib"]]},
 P1=[["E5",4.5,1],["C5",5.5,0.5],["B4",6,0.5,"fantôme"],["C5",6.5,1.5,"vib"],
     ["E4",11.5,0.5,"fantôme"],["F4",12,1,"fort"],["G#4",13,0.5],["B4",13.5,0.5],["D#5",14,1.5,"vib"],
     ["B4",19.5,0.5,"fantôme"],["A#4",20,1,"fort"],["C#5",21,0.5],["E5",21.5,0.5],["G#5",22,1.5,"vib"],
     ["A4",28,0.5],["G4",28.5,0.5,"fantôme"],["G#4",29,1,"fort"],["C5",30,0.5],["D5",30.5,0.5],["F5",31,1]],
 P2=[["F#5",0,1.5,"vib"],["D5",1.5,0.5],["B4",2,0.5,"fantôme"],["G4",2.5,1]],
)
G["jz-trois-paliers-role"]["P2"]+= [["C#5",8.5,0.5],["E5",9,0.5],["F#5",9.5,1.5,"fort vib"],["E5",11,0.5,"fantôme"],["C#5",11.5,0.5],
     ["A5",16,0.25],["F#5",16.25,0.25],["D5",16.5,0.25],["B4",16.75,0.25],["A4",17,0.5],["B4",17.5,2,"vib"],
     ["E5",24,1,"fort"],["D5",25,0.5],["B4",25.5,0.5],["G4",26,0.5,"fantôme"],["B4",26.5,1.5,"vib"]]
# --- Le triton qui change de nom (swing 100) : Dm9 G13 Cmaj7 Db7#9 Gbmaj7 G13 Cmaj7(8)
G["jz-triton-change-de-nom"]=dict(DEB=[0,4,8,12,16,20,24], niv=("phraseDb:5.5, soloDb:8","phraseDb:5, soloDb:7"),
 S1={0:[[0.5,"C4",0.5,"fantôme"],[1,"E4",0.5],[1.5,"G4",0.5],[2,"B4",1,"fort"],[3,"A4",T],[3+T,"G4",T],[3+2*T,"E4",T]],
     2:[[0,"B3",T],[T,"F#4",T,"fort"],[2*T,"D4",T],[1,"B3",T],[1+T,"A4",T,"fort"],[1+2*T,"D4",T],[2,"B4",1.5,"glissé½ vib"]],
     4:[[0,"D#5",0.25],[0.25,"C5",0.25],[0.5,"G#4",0.25],[0.75,"F4",0.25],[1,"D#4",0.5],[1.5,"F4",2,"tiré½ vib"]],
     6:[[0,"B4",2,"glissé½ vib"],[2.5,"A4",0.5,"fantôme"],[3,"F#4",1,"vib"]]},
 S2={1:[[0.5,"F4",0.125],[0.625,"A4",0.125],[0.75,"C5",0.125],[0.875,"E5",1.625,"fort vib"],[2.5,"C5",0.5,"fantôme"],[3,"A4",1]],
     3:[[0,"F4",3.5,"tiré½ vib"]],
     4:[[3.5,"G4",0.5,"fantôme"]],
     5:[[0,"F4",T],[T,"A4",T],[2*T,"C5",T],[1,"E5",1,"fort"],[2,"A4",0.5],[2.5,"F4",1.5,"glissé½ vib"]],
     6:[[4.5,"D4",0.5],[5,"F#4",0.5],[5.5,"A4",0.5],[6,"B4",2,"glissé½ vib"]]},
 P1=[["F4",4,1,"fort"],["B4",5,1,"vib"],["A4",6,0.5],["E5",6.5,1.5,"vib"],
     ["C5",11.5,0.5,"fantôme"],["B4",12,1,"fort"],["A4",13,0.5],["F4",13.5,0.5],["D4",14,0.5,"fantôme"],["F4",14.5,1.5,"vib"],
     ["F#4",19.5,0.5,"fantôme"],["F4",20,1],["A4",21,0.5],["C5",21.5,0.5,"fantôme"],["E5",22,2,"fort vib"],
     ["D5",28.5,T],["F#5",28.5+T,T],["A5",28.5+2*T,T],["F#5",29.5,2,"vib"],["D5",31.5,0.5,"fantôme"]],
 P2=[["E5",0,1.5,"vib"],["C5",1.5,0.5],["B4",2,0.5,"fantôme"],["G4",2.5,1.5],
     ["A4",8,0.5],["B4",8.5,0.5],["D5",9,0.5],["F#5",9.5,2,"fort vib"],["D5",11.5,0.5,"fantôme"],
     ["F#4",16,0.25],["E4",16.25,0.25],["F4",16.5,1,"fort"],["G#4",17.5,0.5],["C5",18,0.5],["D#5",18.5,1],
     ["A5",24,0.25],["F#5",24.25,0.25],["D5",24.5,0.25],["B4",24.75,0.25],["A4",25,0.5],["B4",25.5,2.5,"vib"]])
def nettoie(L,glob=False): return [[e[0],r3(e[1]),r3(e[2])]+e[3:] if glob else [r3(e[0]),e[1],r3(e[2])]+e[3:] for e in L]
for gid,g in G.items():
    i=t.index('{id:"%s"'%gid); j=t.index('\n{id:',i+5); blk=t[i:j]
    noms=re.findall(r'\{name:"([^"]+)"[^\n]*?beats:(\d+)',blk); n=len(noms)
    DEB=[0]; 
    for nm,b in noms[:-1]: DEB.append(DEB[-1]+int(b))
    tot=DEB[-1]+int(noms[-1][1]); assert tot==32,(gid,tot)
    for S,P in ((g["S1"],g["P1"]),(g["S2"],g["P2"])):
        occg=[(DEB[c]+e[0],DEB[c]+e[0]+e[2]) for c,L in S.items() for e in L]
        for c,L in S.items():
            for e in L: assert e[0]+e[2]<=int(noms[c][1])+1e-6,(gid,c,e)
        for a,b in occg:
            for e in P:
                c0,d0=e[1],e[1]+e[2]; assert d0<=32+1e-6,(gid,e)
                assert b<=c0+1e-6 or d0<=a+1e-6,(gid,"ensemble",a,b,e)
    nb=re.sub(r'\nphrase:\[.*?\], phrase2:\[.*?\],\n', lambda m:'\nphrase:'+J(nettoie(g["P1"],1))+', phrase2:'+J(nettoie(g["P2"],1))+',\n', blk, count=1, flags=re.S)
    k=[0]
    def sub(m):
        c=k[0]; k[0]+=1; return 'soloEcrit:'+J(nettoie(g["S1"].get(c,[])))+',soloEcrit2:'+J(nettoie(g["S2"].get(c,[])))+'}'
    nb=re.sub(r'soloEcrit:\[.*?\],soloEcrit2:\[.*?\]\}(?=\]?\}?,?(?:\n|$))',sub,nb); assert k[0]==n,(gid,k[0],n)
    a,b=g["niv"]; assert nb.count(a)==1,(gid,a); nb=nb.replace(a,b)
    nb=nb.replace('Solo en arpèges de la 7e (choix de Jérémy, 02/12)','Solo en arpèges de la 7e ; v1571 : solos réécrits à la main comme v1570',1)
    rep(blk,nb)
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1571.json','w'),ensure_ascii=False); print("ok",len(E))
