#!/usr/bin/env python3
"""v1695 — Rafales : le manche entier tient dans l'écran (Jérémy : « les notes jouées ne sont pas celles affichées » — le manche
débordait à droite et cachait les notes du haut de la rafale), et les notes s'écrivent dans le mode (Sol#, pas La♭, en La ionien)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1694 · 16/12</div>', '>v1695 · 16/12</div>')
rep('''let g=`<svg xmlns="http://www.w3.org/2000/svg" width="${larg}" height="${haut}" viewBox="0 0 ${larg} ${haut}">`;''',
    '''let g=`<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 ${larg} ${haut}" preserveAspectRatio="xMidYMid meet" style="max-width:${Math.round(larg*1.25)}px">`;   // v1695 : tout le manche dans l'écran, sans défilement''')
rep('#rfManche{background:#000;border-radius:12px;padding:6px 2px;overflow-x:auto;}', '#rfManche{background:#000;border-radius:12px;padding:6px 2px;overflow:hidden;}')
# orthographe : une lettre par degré (Sol#, pas La♭)
rep('''function modeIv(m){''', '''const LET=["Do","Ré","Mi","Fa","Sol","La","Si"], LETPC=[0,2,4,5,7,9,11];
function epeler(pc, k, o){   // v1695 : le degré k porte la lettre de la tonique + k (comme une gamme écrite)
 const t=NOMS[NOTES.indexOf(o.ton)], l0=LET.findIndex(x=>t.startsWith(x)), L=(l0+k)%7;
 let d=((pc-LETPC[L])%12+12)%12; if(d>6) d-=12;
 return d===0?LET[L]: d===1?LET[L]+"#": d===-1?LET[L]+"♭": NOMS[pc];
}
function modeIv(m){''')
rep('''out.push({midi, corde:c, fret:midi-OUV[c], deg:k, iv:iv[k], nom:NOMS[midi%12], lab:degNom(iv[k], o.mode)});''',
    '''out.push({midi, corde:c, fret:midi-OUV[c], deg:k, iv:iv[k], nom:epeler(midi%12, k, o), lab:degNom(iv[k], o.mode)});''')
rep('''$("rfPos").textContent="Départ sur le "+degNom(modeIv(RF.mode)[RF.pos], RF.mode)+" · "+NOMS[(tonPc+modeIv(RF.mode)[RF.pos])%12];''',
    '''$("rfPos").textContent="Départ sur le "+degNom(modeIv(RF.mode)[RF.pos], RF.mode)+" · "+epeler((tonPc+modeIv(RF.mode)[RF.pos])%12, RF.pos, RF);''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1695')
