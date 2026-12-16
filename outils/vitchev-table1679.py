import itertools, json
OUV=[40,45,50,55,59,64]  # Mi grave -> Mi aigu
NOM=["Do","Do#","Ré","Mib","Mi","Fa","Fa#","Sol","Lab","La","Sib","Si"]
# qualités : mode (degrés en demi-tons), étiquettes, règles
Q={
 "m7":   dict(mode=[0,2,3,5,7,9,10], lab={0:"1",2:"9",3:"b3",5:"11",7:"5",9:"13",10:"b7"}, bas={0,3,7,10,2}, guides={3,10}),
 "maj7": dict(mode=[0,2,4,5,7,9,11], lab={0:"1",2:"9",4:"3",5:"4",7:"5",9:"6",11:"7"}, bas={0,4,7,11,2,9}, guides={4,(11,9)}),
 "lyd":  dict(mode=[0,2,4,6,7,9,11], lab={0:"1",2:"9",4:"3",6:"#11",7:"5",9:"6",11:"7"}, bas={0,4,7,11,2,9}, guides={4,(11,9)}),
 "7":    dict(mode=[0,2,4,5,7,9,10], lab={0:"1",2:"9",4:"3",5:"4",7:"5",9:"13",10:"b7"}, bas={0,4,7,10,2,9}, guides={4,10}),
 "m7b5": dict(mode=[0,2,3,5,6,8,10], lab={0:"1",2:"9",3:"b3",5:"11",6:"b5",8:"b13",10:"b7"}, bas={0,3,6,10,2,5}, guides={3,10}),
}
# exceptions par degré en tête : (ensemble des voix graves permises, notes obligatoires)
EXC={("m7",9):({0,3,7,10,2},[{3}]),          # 13 : m6 permis (sans b7) ou m13
     ("maj7",5):({0,2,9},[{2},{9}]),          # 4 évitée : Ré m7 sur Do (pas de 3)
     ("7",5):({0,7,10,2},[{10}]),             # 4 : sus4 (pas de 3)
     ("m7b5",6):({0,3,10,2,5},[{3},{10}]),
}
def req(q,top):
    if (q,top) in EXC: return EXC[(q,top)]
    R=Q[q]; g=[]
    for x in R["guides"]:
        g.append(set(x) if isinstance(x,tuple) else {x})
    if q=="m7b5": g.append({6})
    return R["bas"], g
def candidats(q,top,cordes):
    bas,g=req(q,top); out=[]
    hautC=cordes[-1]
    for ft in range(1,25):
        if (OUV[hautC]+ft)%12!=top: continue
        for frs in itertools.product(range(max(1,ft-3),min(25,ft+4)),repeat=3):
            fr=list(frs)+[ft]
            if max(fr)-min(fr)>3: continue
            m=[OUV[c]+f for c,f in zip(cordes,fr)]
            if sorted(m)!=m or len(set(m))<4: continue
            pcs=[x%12 for x in m]
            if len(set(pcs))<4: continue
            if any(p not in bas for p in pcs[:3]): continue
            if any(p not in Q[q]["mode"] for p in pcs): continue
            if not all(any(p in s for p in pcs) for s in g): continue
            if any((b-a) in (1,13) for a,b in itertools.combinations(m,2)): continue
            if q=="m7" and top!=9 and 9 in pcs[:3]: continue  # la 13 seulement en tête
            out.append((fr,m))
    return out
def corridor(q,cordes):
    degs=Q[q]["mode"]
    C=[candidats(q,d,cordes) for d in degs]
    best=None
    # la note du dessus monte d'une octave : 1 -> b7, hauteur croissante ; programmation dynamique
    import math
    layers=[]
    for i,c in enumerate(C):
        layers.append(c)
    # dp
    prev={}
    for j,(fr,m) in enumerate(layers[0]):
        prev[j]=(0+ (max(fr)-min(fr))*0.5 + max(fr)*0.05,[j])
    for i in range(1,7):
        cur={}
        for j,(fr,m) in enumerate(layers[i]):
            bestc=None
            for k,(cost,path) in prev.items():
                fr0,m0=layers[i-1][k]
                if m[-1]<=m0[-1] or m[-1]-m0[-1]>4: continue
                mv=sum(abs(a-b) for a,b in zip(fr,fr0)) + 0.3*sum(1 for a,b in zip(m,m0) if a!=b)
                c=cost+mv+(max(fr)-min(fr))*0.5+max(fr)*0.05
                if bestc is None or c<bestc[0]: bestc=(c,path+[j])
            if bestc: cur[j]=bestc
        prev=cur
    c,path=min(prev.values())
    return [layers[i][j] for i,j in enumerate(path)],c
res={}
for q in Q:
    for nomset,cordes in (("aigu",[2,3,4,5]),("milieu",[1,2,3,4])):
        cor,c=corridor(q,cordes)
        res[q+"/"+nomset]=cor
        print(q,nomset,round(c,1))
        for (fr,m) in cor:
            v=["x"]*6
            for cc,f in zip(cordes,fr): v[cc]=str(f)
            print("   ","-".join(v)," ",[Q[q]["lab"][x%12] for x in m], [NOM[x%12] for x in m])
json.dump({k:[[f for f in fr] for fr,m in v] for k,v in res.items()},open("table.json","w"))
