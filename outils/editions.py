"""Éditions pour edit_version entre deux versions, par lignes (rapide), avec contexte élargi jusqu'à unicité.
Usage : python3 editions.py ancien.html nouveau.html sortie.json"""
import difflib, json, sys
a=open(sys.argv[1],encoding="utf-8").read(); b=open(sys.argv[2],encoding="utf-8").read()
la=a.split("\n"); lb=b.split("\n")
ops=[o for o in difflib.SequenceMatcher(None,la,lb,autojunk=False).get_opcodes() if o[0]!="equal"]
E=[]
for tag,i1,i2,j1,j2 in ops:
    c=0
    while True:
        lo=max(0,i1-c); hi=min(len(la),i2+c)
        o="\n".join(la[lo:hi]); n="\n".join(lb[j1-(i1-lo):j2+(hi-i2)])
        if o and a.count(o)==1: break
        c+=1
    E.append({"old_text":o,"new_text":n})
t=a
for e in E:
    assert t.count(e["old_text"])==1; t=t.replace(e["old_text"],e["new_text"])
print(len(E), t==b, [len(e["old_text"]) for e in E])
json.dump(E,open(sys.argv[3],"w"),ensure_ascii=False)
