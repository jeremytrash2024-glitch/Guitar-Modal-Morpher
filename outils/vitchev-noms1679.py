import json
exec(open(__file__.replace("vitchev-noms1679","vitchev-table1679")).read().split("res={}")[0])
T=json.load(open('table.json'))
CORD={"aigu":[2,3,4,5],"milieu":[1,2,3,4]}
def nom(q,S):
    if q=="m7":
        if 9 in S and 10 not in S: return "m6/9" if 2 in S else "m6"
        if 9 in S: return "m13"
        if 5 in S: return "m11"
        if 2 in S: return "m9"
        return "m7"
    if q in("maj7","lyd"):
        if 5 in S: return "SUS"
        if 6 in S: return "maj7♯11" if 11 in S else "6/9(♯11)" if 2 in S else "6(♯11)"
        if 11 in S:
            if 9 in S: return "maj13" if 2 in S else "maj7(13)"
            return "maj9" if 2 in S else "maj7"
        return "6/9" if 2 in S else "6"
    if q=="7":
        if 5 in S: return "9sus4" if 2 in S else "7sus4"
        if 9 in S: return "13"
        if 2 in S: return "9"
        return "7"
    if q=="m7b5":
        if 8 in S: return "m7♭5(♭13)"
        if 5 in S: return "m7♭5(11)"
        if 2 in S: return "m7♭5(9)"
        return "m7♭5"
out={}
for k,cor in T.items():
    q,s=k.split("/"); c=CORD[s]; L=[]
    for fr,d in zip(cor,Q[q]["mode"]):
        m=[OUV[x]+f for x,f in zip(c,fr)]; S={x%12 for x in m}
        assert m[-1]%12==d
        L.append({"f":fr,"top":d,"nom":nom(q,S)})
        print(k,fr,Q[q]["lab"][d],nom(q,S))
    out[k]=L
json.dump(out,open("table2.json","w"),ensure_ascii=False)
