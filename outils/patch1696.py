#!/usr/bin/env python3
"""v1696 — 2e grille en quartes (Jérémy : « la forme glisse, la basse reste », en lydien et plus haut) :
fus-quartes-glissent, basse en pédale de Mi, la pile de quartes monte dans Mi lydien de la case 7 à la case 16 puis redescend."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1695 · 16/12</div>', '>v1696 · 16/12</div>')
B1 = '[[0,0,2.5],[2.5,0,0.5],[3,12,1]]'
B2 = '[[0,0,1],[1,12,0.5],[1.5,0,0.5],[2,0,1],[3,12,0.5],[3.5,0,0.5]]'
def ac(nom, v, solo):
    return '{name:"%s",beats:4,voicing:"%s",scale:"E:3",nappeNotes:["E2","B2"],basseLigne:%s,basseLigne2:%s,soloEcrit:[],soloEcrit2:%s}' % (nom, v, B1, B2, solo)
D = [("Emaj7#11","x-7-8-8-9-x"),("Eadd9(#11)","x-9-9-9-11-x"),("E6/9","x-11-11-11-12-x"),("Emaj13(#11)","x-13-13-13-14-x"),("Emaj7#11","x-14-14-15-16-x")]
ordre = [0,1,2,3,4,3,2,1]
solos = ['[[1,"G#5",0.5],[1.5,"F#5",0.5],[2,"D#5",2,"vib"]]', '[[1,"E5",0.5],[1.5,"F#5",0.5],[2,"G#5",2]]', '[[1.5,"F#5",0.5],[2,"G#5",2,"vib"]]',
         '[[1,"G#5",0.5],[1.5,"A#5",2.5,"vib"]]', '[[1,"A#5",0.5],[1.5,"C#6",2.5,"vib"]]', '[[1,"A#5",0.5],[1.5,"G#5",2]]',
         '[[1,"F#5",0.5],[1.5,"E5",0.5],[2,"D#5",2]]', '[[1,"E5",0.5],[1.5,"C#5",2.5,"vib"]]']
chords = ',\n                '.join(ac(D[k][0], D[k][1], solos[i]) for i, k in enumerate(ordre))
G = '''
{id:"fus-quartes-glissent", root:"E", scale:"E:3", feel:"droit", fondamentale:"nom", phraseAuto:true, soloAuto:true,   /* v1696 — la basse tient le Mi, les quartes montent en lydien (Jérémy) */
        name:"Le Mi ne bouge pas — les quartes montent en lydien", tempo:84, groove:"fusionDroit",
        desc:"Le geste : la basse tient le Mi du début à la fin ; la main monte la même pile de quartes de la case 7 à la case 16, une mesure par marche, puis redescend. Pour improviser : Mi lydien partout ; écoute le La# (la #11) qui flotte au-dessus du Mi. Le sax au 1er tour, la guitare au 2e, qui monte jusqu'en haut avec les accords.",
        phrase:[["F#4",1,0.5],["G#4",1.5,1.5,"vib"],["E5",5,1],["C#5",6,1.5],["D#5",9.5,2,"vib"],["F#5",13,1],["G#5",14,1.5,"vib"],["G#5",16.5,1],["F#5",17.5,2,"vib"],["D#5",21,1],["C#5",22,1.5],["E5",25,1],["D#5",26,0.5],["C#5",26.5,1.5],["F#4",29,0.5],["G#4",29.5,2,"vib"]],
        phrase2:[],
        chords:[''' + chords + ''']}'''
fin = '[[1,"E5",0.5],[1.5,"D5",0.5],[2,"C5",1.5,"vib"],[3.5,"B4",0.5],[4,"A4",2]]}]}\n    ]},'
rep(fin, fin[:-len('\n    ]},')] + ',' + G + '\n    ]},')
rep('const NOUVEAUTES=[\n', 'const NOUVEAUTES=[\n["fus-quartes-glissent","nouvelle v1696 : le Mi ne bouge pas, les quartes montent en lydien (Fusion)"],   // v1696\n')
open(F, 'w', encoding='utf-8').write(s); print('OK v1696')
