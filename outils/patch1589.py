# v1589 — jz-basse-immobile : la basse bouge autour du La (Jérémy : « elle devrait bouger »). Le La reste sur le 1 de chaque mesure ;
# entre deux, la quinte, l'octave et des notes de l'accord qui sonne. Plus de champ pedale : basseLigne écrite, hauteur réelle.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read(); E=[]
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
mid=lambda x:(int(x[-1])+1)*12+NO[x[0]]+(1 if '#' in x else 0)
pcs=lambda s:{(NO[n[0]]+(1 if '#' in n else 0))%12 for n in s.split()}
L={"Am7":("A C E G",[("A1",2),("E2",1),("A2",1),("A1",1.5),("E2",.5),("G2",1),("E2",1)]),
   "Bm7":("B D F# A",[("A1",2),("F#2",1),("A2",1),("A1",1.5),("F#2",.5),("B2",1),("A2",1)]),
   "Cmaj7":("C E G B",[("A1",2),("E2",1),("G2",1),("A1",1.5),("E2",.5),("B2",1),("G2",1)]),
   "D7":("D F# A C",[("A1",2),("F#2",1),("A2",1),("A1",1.5),("F#2",.5),("A2",1),("C3",1)]),
   "Em7":("E G B D",[("A1",2),("E2",1),("G2",1),("A1",1.5),("E2",.5),("B2",1),("D3",1)]),
   "F#m7b5":("F# A C E",[("A1",2),("E2",1),("F#2",1),("A1",1.5),("E2",.5),("F#2",1),("E2",1)]),
   "Gmaj7":("G B D F#",[("A1",2),("D2",1),("F#2",1),("A1",1.5),("D2",.5),("G2",1),("E2",1)])}
for nm,(cn,l) in L.items():
    assert abs(sum(d for _,d in l)-8)<1e-9
    b=0
    for n,d in l:
        assert mid(n)%12 in pcs(cn)|{9,4},(nm,n)   # notes de l'accord, ou le La et sa quinte
        if b in (0,4): assert n=="A1",(nm,b,n)   # le La sur le 1 de chaque mesure
        b+=d
base=lambda nm:28+(((NO[nm[0]]+(1 if len(nm)>1 and nm[1]=='#' else 0))-4)%12)
def ligne(nm):
    out=[]; b=0
    for n,d in L[nm][1]: out.append([b,mid(n)-base(nm),d]); b+=d
    return out
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
def rep(o,n):
    global t
    assert t.count(o)==1,(o[:80],t.count(o)); E.append({'old_text':o,'new_text':n}); t=t.replace(o,n)
rep('{id:"jz-basse-immobile", nappeAccord:true, choeurLarge:true, pedale:"A",','{id:"jz-basse-immobile", nappeAccord:true, choeurLarge:true, fondamentale:"nom", basseHauteurReelle:true,')
i=t.index('{id:"jz-basse-immobile"'); j=t.index('\n{id:"',i)
for nm in L:
    o='{name:"%s",position:'%nm
    k=t.index(o,i); assert k<j
    pos_end=t.index(',beats:8,',k)
    seg=t[k:pos_end]; n=seg+',basseLigne:'+J(ligne(nm))
    t=t[:k]+n+t[pos_end:]; E.append({'old_text':seg+',beats:8,voicing:','new_text':n+',beats:8,voicing:'})
    j=t.index('\n{id:"',i)
open(sys.argv[2],'w',encoding='utf-8').write(t); json.dump(E,open('/home/claude/w/edits1589.json','w'),ensure_ascii=False); print("ok",len(E))
for nm in L: print(nm,ligne(nm))
