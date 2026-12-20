import sys
p='essai/complet.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: sys.exit(f"ancre x{c} (attendu {n}) : {a[:80]}")
    s=s.replace(a,b)
# v1745 — fiche 📋 : les pastilles de l'arpège disent les degrés sur l'accord (Jérémy, choix : « degrés sur l'accord ») :
#   Fa# m7♭5 sur La m7 = 13 · R · b3 · 5, couleurs de rôle de l'accord (R or, 3/b3 bleu, 5 vert, 7/b7 rouge, tensions en encre).
rep('>v1744 · 20/12</div>','>v1745 · 20/12</div>')
rep('''const r=_ficheRole(iv, ivA); N.push({s:st, f, pc, lab:r.lab, fill:r.coul}); }
return _sfManche("L'arpège : "+_accFr(g.arp), "les mêmes cases que l'accord", cad, _sfChemin(N), L.arp, h, "sf-arp"); }''',
'''const a0=g.accords[0], q=a0 ? _sfAcc(a0) : null;   // v1745 : degrés lus sur l'accord de la rangée
if(q){ const ivC=((pc-q.root)%12+12)%12, lb=_sfDegSur(ivC, q.iv, a0.name), rc={coul:({R:FICHE_ROLES.un,"3":FICHE_ROLES.tierce,b3:FICHE_ROLES.tierce,"5":FICHE_ROLES.quinte,b5:FICHE_ROLES.quinte,"#5":FICHE_ROLES.quinte,"7":FICHE_ROLES.sept,b7:FICHE_ROLES.sept})[lb]||FICHE_ENCRE};   // tensions (9, 11, 13, b13…) en encre
N.push({s:st, f, pc, lab:lb, fill:rc.coul}); }
else { const r=_ficheRole(iv, ivA); N.push({s:st, f, pc, lab:r.lab, fill:r.coul}); } }
return _sfManche("L'arpège : "+_accFr(g.arp), "mêmes cases · degrés sur "+(g.accords[0]?_accFr(g.accords[0].name):"l'accord"), cad, _sfChemin(N), L.arp, h, "sf-arp"); }''')
rep('''_ficheTexte(lg, xl, M+18, "arpège", 3, {fill:"#5b6270"}); xl+=16;''','''_ficheTexte(lg, xl, M+18, "sur l'accord", 3, {fill:"#5b6270"}); xl+=20;   // v1745''')
open(p,'w',encoding='utf-8').write(s)
print("ok")
