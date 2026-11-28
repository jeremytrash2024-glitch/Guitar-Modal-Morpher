import sys,json
H=open(sys.argv[1],encoding='utf-8').read(); E=[]
def rep(o,n):
    global H
    assert H.count(o)==1,(H.count(o),o[:80]); E.append({"old_text":o,"new_text":n}); i=H.index(o); H=H[:i]+n+H[i+len(o):]
rep('''const _tonR=_gridGuitarTone, _tonS=_soloTon(); try{ _gridGuitarTone=_tonS; _pedSource="solo";''',
'''const _tonR=_gridGuitarTone, _tonS=_soloTon(), _crR=_gridCrunch; try{ _gridGuitarTone=_tonS; if(gr && gr.soloSon) _gridCrunch=(gr.soloSon==="saturee"); _pedSource="solo";''')   # v1489
rep('''finally{ _gridGuitarTone=_tonR; _pedSource="rythme"; _geste=null; } /* v1299 : le Solo joue sa guitare */''',
'''finally{ _gridGuitarTone=_tonR; _gridCrunch=_crR; _pedSource="rythme"; _geste=null; } /* v1299 : le Solo joue sa guitare ; v1489 : soloSon:"saturee"|"claire" lui donne son propre son (Jérémy : « le solo se confond avec la rythmique ») */''')
D=json.loads(sys.argv[3])
for gid,(sb,ss) in D.items():
    o='{id:"%s", phraseDb:6, '%gid; assert H.count(o)==1
    rep(o,'{id:"%s", soloSon:"%s", phraseDb:6, '%(gid,ss))
    import re
    k=H.index('{id:"%s"'%gid); m=re.search(r'soloDb:-?\d+',H[k:k+300]); o=H[k:k+m.end()]
    rep(o, o[:-len(m.group(0))]+'soloDb:%d'%sb)
open(sys.argv[2],'w',encoding='utf-8').write(H); json.dump(E,open('e1489.json','w'),ensure_ascii=False); print(len(E))
