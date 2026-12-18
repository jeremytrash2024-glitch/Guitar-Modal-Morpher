import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
rep('''const ivAff=()=>{ if(!pose()) return iv(); const o=decal(); return iv().map(x=>(x+o)%12).sort((a,b)=>a-b); };''',
'''const ARP_EMP={0:0,2:1,4:2,6:3,1:4,3:5,5:6};   // v1720 : ordre d'empilement en tierces (R 3 5 7, puis 9 11 13)
const ivAff=()=>{ if(!pose()) return iv(); const o=decal(), k=x=>{ const d=ARP_DL[degre(x)]; return d===undefined?9:ARP_EMP[d]; };
  const B=iv().slice().sort((a,b)=>k(a)-k(b)).slice(0,4);   // v1720 : posé sur un degré, un arpège de 4 notes au plus (Jérémy : « trop de notes pour un arpège »)
  return B.map(x=>(x+o)%12).sort((a,b)=>a-b); };''')
rep('>v1719 · 18/12</div>','>v1720 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
