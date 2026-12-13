#!/usr/bin/env python3
"""v1658 — « Montée jazz » : un 2e tour qui ne répète pas le 1er (choix de Jérémy).
Tour 1 (inchangé) : la Phrase (sax) pose la question mesures 1-4, le Solo (guitare) répond mesures 5-8.
Tour 2 : rôles inversés, autres notes. Le Solo ouvre mesures 1-4 (soloEcrit2 sur les accords 1-4 ; [] sur 5-8),
le sax répond mesures 5-8 (phrase2, temps 16-32) et finit sur Do tenu. Le Si → La reste dans les deux.
Description corrigée (l'ancienne disait « au 1er tour la Phrase, au 2e le Solo » : faux, c'était la même moitié de tour)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1657 · 13/12</div>', '>v1658 · 13/12</div>')
i = s.rfind('{', 0, s.find('id:"jz-montee-jazz"')); d = 0; j = i
while True:
    d += {'{': 1, '}': -1}.get(s[j], 0); j += 1
    if d == 0: break
g = s[i:j]
def grep(a, b):
    global g
    if g.count(a) != 1: sys.exit('ERREUR grille : %d × %s' % (g.count(a), a[:70]))
    g = g.replace(a, b)
# phrase2 : le sax répond au 2e tour, mesures 5-8
grep('["A5",12,3,"vib"],["G5",15,1]],\n',
 '["A5",12,3,"vib"],["G5",15,1]],\n'
 'phrase2:[["D5",16,0.5],["F5",16.5,0.5],["A5",17,1,"vib"],["G5",18,0.5],["F5",18.5,0.5],["D#5",19,1,"vib"],["G5",20,1],["D#5",21,0.5],["D5",21.5,0.5],["B4",22,2,"vib"],["A4",24,1.5,"vib"],["C5",25.5,0.5],["D#5",26,0.5],["G5",26.5,0.5],["A5",27,2,"vib"],["G5",29,1],["C5",30,2,"vib"]],   /* v1658 : au 2e tour le sax répond (mesures 5-8), finit sur Do */\n')
# soloEcrit2 : le Solo ouvre au 2e tour (accords 1-4) ; se tait sur 5-8
S2 = ['[[0.5,"A4",0.5],[1,"C5",0.5],[1.5,"F5",1.5,"vib"],[3,"D5",0.5],[3.5,"C5",0.5]]',
      '[[0,"B4",1],[1,"D5",0.5],[1.5,"F5",0.5],[2,"D#5",1.5,"vib"],[3.5,"D5",0.5]]',
      '[[0,"D#5",0.5],[0.5,"D5",0.5],[1,"C5",1],[2,"B4",2,"vib"]]',
      '[[0,"A4",1.5,"vib"],[1.5,"C5",0.5],[2,"D#5",1],[3,"G5",1]]']
parts = g.split('soloEcrit:')
if len(parts) != 9: sys.exit('ERREUR : %d soloEcrit' % (len(parts) - 1))
g = parts[0] + ''.join(('soloEcrit2:%s,soloEcrit:' % (S2[k] if k < 4 else '[]')) + parts[k + 1] for k in range(8))
grep('desc:"Le geste : Ré m7, Sol 7, puis Do m(maj7) et Do m6 en case 8 : un seul doigt descend, le Si (corde de Ré, case 9) sur le La (case 7). Au 1er tour la Phrase pose l\'idée, au 2e le Solo répond et s\'attarde sur Do m6. Pour improviser : Do mineur mélodique du début à la fin."',
     'desc:"Le geste : Ré m7, Sol 7, puis Do m(maj7) et Do m6 en case 8 : seule la corde de Ré bouge, le Si (case 9) descend sur le La (case 7). Au 1er tour, le sax pose la question et la guitare répond ; au 2e, la guitare ouvre et le sax répond, avec d\'autres notes. Pour improviser : Do mineur mélodique du début à la fin."')
s = s[:i] + g + s[j:]
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
