import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1727 (Jérémy : « un arpège, pas une gamme ») : posé = l'arpège de 4 notes de la gamme, seul, en bleu ; plus de base affichée
rep('''const ivAff=()=>{ if(!pose()) return iv(); return [...new Set(iv().concat(supIv()))].sort((a,b)=>a-b); };''','''const ivAff=()=>{ if(!pose()) return iv(); return supIv().slice().sort((a,b)=>a-b); };   // v1727 : l'arpège posé seul (4 notes)''')
rep('''const pale=pose() && n.b && !n.o, fl=n.o?"#f08a24":"#4d82e8",''','''const pale=false, fl="#4d82e8",   /* v1727 : un seul arpège, en bleu */''')
rep('''    const nm = pose() ? "🔵 "+nom+" + 🟠 "+epeler(d0,"lab")+qual4(supIv().map(x=>(x-d0+12)%12).sort((a,b)=>a-b)) : depOn() ? nom+" depuis la "+dep : nom;   // v1725''','''    const nm = pose() ? epeler(d0,"lab")+qual4(supIv().map(x=>(x-d0+12)%12).sort((a,b)=>a-b))+" sur "+nom : depOn() ? nom+" depuis la "+dep : nom;   // v1727 : « Fa maj7 sur Ré m7 »''')
rep('''  const seq = pose() ? ligne(liste(n=>n.b),null).concat([null],ligne(liste(n=>n.o),depart()))   // v1725 : la base, un silence, puis l'arpège orange
                     : ligne(liste(()=>true), depOn()?depart():null);''','''  const seq = ligne(liste(()=>true), depOn()?depart():null);   // v1727 : l'arpège affiché, seul''')
rep('>v1726 · 18/12</div>','>v1727 · 18/12</div>')
open(p,'w',encoding='utf-8').write(s); print("ok")
