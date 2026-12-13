#!/usr/bin/env python3
"""v1665 — suite de v1664 : en gamme altérée, les noms de notes suivent les degrés de dominante.
Avant, la lettre suivait le rang dans la gamme : Sol altéré donnait Sol Lab Sib Dob Réb Mib Fa (le 3 écrit Dob).
Maintenant : R b9 #9 3 #11 b13 b7 → Sol Lab La# Si Do# Mib Fa."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1664 · 13/12</div>', '>v1665 · 13/12</div>')
rep('''const deg=formula.indexOf(semi);
if(deg>=0){
const L=_LETTRES[(li+deg)%7];''', '''const deg=formula.indexOf(semi);
if(deg>=0){
const _altSup = formula.join()==="0,1,3,4,6,8,10";   // v1664-1665 : altérée écrite en dominante (b9 #9 3 #11 b13 b7)
const L=_LETTRES[(li+(_altSup?[0,1,1,2,3,5,6][deg]:deg))%7];''')
open(F, 'w', encoding='utf-8').write(s); print('v1665 appliquée')
