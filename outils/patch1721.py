import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
rep('''const ivAff=()=>{ if(!pose()) return iv(); const o=decal(), k=x=>{ const d=ARP_DL[degre(x)]; return d===undefined?9:ARP_EMP[d]; };
  const B=iv().slice().sort((a,b)=>k(a)-k(b)).slice(0,4);''',
'''const coeur=()=>{ const k=x=>{ const d=ARP_DL[degre(x)]; return d===undefined?9:ARP_EMP[d]; }; return iv().slice().sort((a,b)=>k(a)-k(b)).slice(0,4).sort((a,b)=>a-b); };   // v1721
function qual4(B){ const j=B.join(); const F={"0,3,6,9":"dim7","0,3,6":"dim","0,4,8":"aug","0,4,7":""}[j]; if(F!==undefined) return F ? " "+F : "";   // v1721 : le nom des 4 notes gardées
  const q=nomAuto(B); return q==="maj" ? "" : " "+q; }
const ivAff=()=>{ if(!pose()) return iv(); const o=decal();
  const B=coeur();''')
rep('''const nm = pose() ? epeler(d0,"lab")+tn+" sur "+ARP_FR[note]''','''const nm = pose() ? epeler(d0,"lab")+(estPerso(type)?qual4(coeur()):tn)+" sur "+ARP_FR[note]''')
rep('>v1720 · 18/12</div>','>v1721 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
