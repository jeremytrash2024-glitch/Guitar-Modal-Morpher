import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1744 — fiche 📋, « depuis la sixte ? » (Jérémy, sur Le mineur à tiroirs) :
#   (1) la ligne dit le degré de la gamme, puis son nom sur l'accord : « bâti sur la 6 (13) », « bâti sur la b6 (b13) », « la 2 (9) »… ;
#   (2) un même accord dans deux gammes a ses deux rangées (La m7 éolien et La m7 phrygien : même arpège Fa maj7, la 3e rangée manquait).
rep('>v1743 · 20/12</div>','>v1744 · 20/12</div>')
rep('''arp.push({t:(d===0?"":"bâti sur la "+_sfDegSur(d, q.iv, a.name)+" ")+"→ "+degs.join(" · ")}); });''',
'''const dg=_sfDegSur(d, q.iv, a.name), dgG=({"b9":"b2","9":"2","#9":"#2","11":"4","#11":"#4","b13":"b6","13":"6"})[dg];   // v1744 : le degré de la gamme d'abord
arp.push({t:(d===0?"":"bâti sur la "+(dgG?dgG+" ("+dg+")":dg)+" ")+"→ "+degs.join(" · ")}); });''')
rep('''kd=c.name+"|"+c.voicing+"|"+arp;''','''kd=c.name+"|"+c.voicing+"|"+cle;   // v1744 : la gamme compte aussi''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
