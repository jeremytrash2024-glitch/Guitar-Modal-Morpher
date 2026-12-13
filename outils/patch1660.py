#!/usr/bin/env python3
"""v1660 — « Montée jazz » : Solo et Phrase réécrits, plus originaux (Jérémy a pris les quatre idées) :
rythme décalé (départs à contretemps, notes qui enjambent la barre), grands intervalles (6tes, 7es), une cellule qui mute
(note voisine d'un demi-ton à contretemps → note de l'accord → grand saut : à l'endroit, à l'envers, allongée, resserrée),
approches chromatiques (seulement à contretemps, une croche, résolues d'un demi-ton vers la note suivante).
Règles tenues : sur les temps forts, une note de l'accord ou sa couleur ; jamais une note à un demi-ton de la basse qui sonne ;
le Ré#/♭13 de Sol 7 jamais tenu sur le temps ; sax sous La#5 (ses échantillons aigus baissent en tenue) ; le Si → La gardé.
Tour 1 : sax mesures 1-4 (phrase), guitare 5-8 (soloEcrit). Tour 2 : guitare 1-4 (soloEcrit2), sax 5-8 (phrase2)."""
import sys, re
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('>v1659 · 13/12</div>', '>v1660 · 13/12</div>')
i = s.rfind('{', 0, s.find('id:"jz-montee-jazz"')); d = 0; j = i
while True:
    d += {'{': 1, '}': -1}.get(s[j], 0); j += 1
    if d == 0: break
g = s[i:j]
P1 = '[["E4",0.5,0.5],["F4",1,0.5],["D5",1.5,1.5,"vib"],["C5",3,0.5],["B4",3.5,1],["F#4",4.5,0.5],["G4",5,0.5],["F5",5.5,1.5,"vib"],["D#5",7,0.5],["F5",7.5,0.5],["D#5",8,0.5],["A#4",8.5,0.5],["B4",9,1],["G5",10,1.5,"vib"],["G#5",11.5,0.5],["A5",12,2.5,"vib"],["G5",14.5,0.5],["D#5",15,1]]'
P2 = '[["F4",16,0.5],["D5",16.5,0.5],["C5",17,0.5],["F#4",17.5,0.5],["G4",18,0.5],["F5",18.5,1,"vib"],["D#5",19.5,0.5],["D#5",20,0.5],["A#4",20.5,0.5],["B4",21,1],["G5",22,1.5,"vib"],["D5",23.5,0.5],["D#5",24,1],["C5",25,0.5],["G#4",25.5,0.5],["A4",26,1.5,"vib"],["C5",27.5,0.5],["G5",28,1],["D#5",29,0.5],["D5",29.5,0.5],["C5",30,2,"vib"]]'
g2 = re.sub(r'\nphrase:\[\[.*?\]\],\n', '\nphrase:' + P1 + ',   /* v1660 : réécrite (rythme décalé, grands sauts, cellule qui mute, approches chromatiques) */\n', g, count=1, flags=re.S)
g2 = re.sub(r'\nphrase2:\[\[.*?\]\],', '\nphrase2:' + P2 + ',', g2, count=1, flags=re.S)
if g2 == g: sys.exit('ERREUR phrase')
g = g2
S1 = ['[]', '[]', '[]', '[]',
      '[[0,"A5",0.5],[0.5,"F5",0.5],[1,"C5",0.5],[1.5,"F#4",0.5]]',
      '[[0,"G4",0.5],[0.5,"F5",1,"vib"],[1.5,"D#5",0.5]]',
      '[[0,"D5",0.5],[0.5,"A#4",0.5],[1,"B4",1],[2,"G5",1.5,"vib"],[3.5,"D5",0.5]]',
      '[[0,"D#5",1.5,"vib"],[1.5,"C5",0.5],[2,"A4",1.5],[3.5,"B4",0.5],[4,"C5",0.5],[4.5,"G4",0.5],[5,"D#5",0.5],[5.5,"D5",0.5],[6,"C5",2,"vib"]]']
S2 = ['[[1.5,"G#4",0.5],[2,"A4",1],[3,"F5",1,"vib"]]',
      '[[0.5,"A#4",0.5],[1,"B4",1],[2,"G5",1],[3,"D#5",0.5],[3.5,"F5",0.5]]',
      '[[0,"D#5",1.5,"vib"],[1.5,"D5",0.5],[2,"B4",1],[3,"G5",0.5],[3.5,"G#5",0.5]]',
      '[[0,"A5",1.5,"vib"],[1.5,"D#5",0.5],[2,"C5",1],[3,"D#5",1]]',
      '[]', '[]', '[]', '[]']
parts = re.split(r'soloEcrit2:\[.*?\]\],soloEcrit:\[.*?\]\]\}|soloEcrit2:\[\],soloEcrit:\[.*?\]\]\}|soloEcrit2:\[.*?\]\],soloEcrit:\[\]\}|soloEcrit2:\[\],soloEcrit:\[\]\}', g)
if len(parts) != 9: sys.exit('ERREUR : %d accords' % (len(parts) - 1))
g = parts[0] + ''.join('soloEcrit2:%s,soloEcrit:%s}' % (S2[k], S1[k]) + parts[k + 1] for k in range(8))
s = s[:i] + g + s[j:]
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
