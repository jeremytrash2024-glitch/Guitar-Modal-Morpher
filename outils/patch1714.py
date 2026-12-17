#!/usr/bin/env python3
"""v1714 — le nom sous le manche dit l'arpège montré, pas seulement l'accord (Jérémy : « Sol min11 ? » — on lisait « Arpège de Sol m11 · 7e »
alors que le manche montrait Sol m7) : « Arpège de Sol m7 sur Sol m11 » ; en 11e : « Arpège de Sol m11 » ; en 9e : « Sol m9 sur Sol m11 »…"""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1713 · 17/12</div>', '>v1714 · 17/12</div>')
rep(''' const nom = d0>0 ? NN[(rc+base)%12]+Q+" depuis la "+({2:"3",4:"5",6:"7"}[d0]) : chord.name.split("/")[0]+" · "+_ARP_EXT_NOM[n];''',
''' const has=x=>Object.values(labels).includes(x);   // v1714 : le nom de l'arpège montré
 let qn; if(n===3) qn = has("b3")&&has("b5") ? "dim" : has("#5") ? "aug" : has("b3") ? "m" : "";
 else { const b7=has("b3")&&has("b5")&&has("b7") ? "m7b5" : has("b3")&&has("bb7") ? "dim7" : has("b3")&&has("7") ? "m(maj7)" : has("b3")&&has("b7") ? "m7" : has("3")&&has("7") ? "maj7" : has("3")&&has("b7") ? "7" : "";
   const ext=({5:"9",6:"11",7:"13"})[n]; let e2=ext;
   const alts=["b9","#9","#11","b13"].filter(a=>has(a)); if(ext==="11" && has("#11")) e2="9";
   qn = !ext ? b7 : b7==="m7" ? "m"+e2 : b7==="7" ? e2 : b7==="maj7" ? "maj"+e2 : b7==="m7b5" ? "m"+e2+"b5" : b7+"("+ext+")";
   if(ext && alts.length) qn+="("+alts.join(",")+")"; }
 const accN=chord.name.split("/")[0], arpN=NN[rc]+qn;
 const nom = d0>0 ? NN[(rc+base)%12]+Q+" depuis la "+({2:"3",4:"5",6:"7"}[d0]) : (arpN===accN ? arpN : arpN+" sur "+accN);''')
rep('''    const nom=(_an.nom==="arpège du mode") ? "Arpège du mode" : "Arpège de "+String(_an.nom).split("/")[0];''',
    '''    const nom=(_an.nom==="arpège du mode") ? "Arpège du mode" : "Arpège de "+String(_an.nom).split("/")[0].split(" ").map(t=>(/^[A-G][#b]?/.test(t) && typeof _accFr==="function") ? _accFr(t) : t).join(" ");   // v1714 : en français''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1714')
