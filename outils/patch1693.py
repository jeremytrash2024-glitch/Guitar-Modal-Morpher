#!/usr/bin/env python3
"""v1693 — nouvelle grille Fusion « Quatre notes, quatre basses » (fus-quartes-basse), choix de Jérémy :
quartes Mi La Ré Sol immobiles, la basse change le sens (La m11, Do 6/9, Si♭ maj7#11, Ré 9sus4), Fusion droite 92.
Forme pleine x-7-7-7-8-x, petite forme x-x-x-9-10-10 sur le Do seulement (sur le Si♭, elle mettait le Mi juste sous le Fa du sax)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1692 · 16/12</div>', '>v1693 · 16/12</div>')
PLEINE, PETITE = 'x-7-7-7-8-x', 'x-x-x-9-10-10'
G = '''
{id:"fus-quartes-basse", root:"A", scale:"A:1", feel:"droit", fondamentale:"nom", phraseAuto:true, soloAuto:true,   /* v1693 — quartes immobiles, la basse change le sens (Jérémy) */
        name:"Quatre notes, quatre basses — les quartes qui changent de sens", tempo:92, groove:"fusionDroit",
        desc:"Le geste : la main garde les mêmes quatre notes, Mi La Ré Sol, du début à la fin ; sur le Do, elle monte de deux cases pour la petite forme. C'est la basse qui change le sens : La, Do, Si♭, Ré. Pour improviser : La dorien, Do lydien, Si♭ lydien (Fa# devient Fa, Si devient Si♭), Ré mixolydien. Le sax au 1er tour, la guitare au 2e : écoute le Fa# du Do qui devient Fa sur le Si♭.",
        phrase:[["E5",2,1],["D5",3,0.5],["C5",3.5,0.5],["B4",4,2,"vib"],["F#5",10.5,1.5,"vib"],["E5",12,1],["D5",13,1],["F5",18.5,1.5,"vib"],["E5",20,0.5],["D5",20.5,1.5],["C5",26.5,1,"vib"],["B4",27.5,0.5],["A4",28,2]],
        phrase2:[],
        chords:[{name:"Am11",beats:8,voicing:"PLEINE",scale:"A:1",nappeNotes:["A2","E3"],basseLigne:[[0,0,3],[3,7,1],[4,0,2.5],[6.5,7,1],[7.5,2,0.5]],basseLigne2:[[0,0,1.5],[1.5,7,0.5],[2,12,1],[3,10,1],[4,0,1.5],[5.5,7,0.5],[6,12,0.5],[6.5,10,0.5],[7,7,0.5],[7.5,2,0.5]],soloEcrit:[],soloEcrit2:[[1,"A4",0.5],[1.5,"C5",0.5],[2,"E5",1.5,"vib"],[3.5,"D5",0.5],[4,"C5",2]]},
                {name:"C6/9",beats:8,voicing:"PETITE",scale:"C:3",nappeNotes:["C3","G3"],basseLigne:[[0,0,3],[3,7,1],[4,0,2.5],[6.5,7,1],[7.5,-1,0.5]],basseLigne2:[[0,0,1.5],[1.5,7,0.5],[2,12,1],[3,9,1],[4,0,1.5],[5.5,7,0.5],[6,12,0.5],[6.5,9,0.5],[7,7,0.5],[7.5,-1,0.5]],soloEcrit:[],soloEcrit2:[[1.5,"G5",0.5],[2,"F#5",2,"vib"],[4,"E5",0.5],[4.5,"D5",1.5]]},
                {name:"Bbmaj7#11",beats:8,voicing:"PLEINE",scale:"A#:3",nappeNotes:["A#2","D3"],basseLigne:[[0,0,3],[3,12,1],[4,0,2.5],[6.5,12,1],[7.5,2,0.5]],basseLigne2:[[0,0,1.5],[1.5,12,0.5],[2,4,1],[3,12,1],[4,0,1.5],[5.5,12,0.5],[6,4,0.5],[6.5,12,0.5],[7,4,0.5],[7.5,2,0.5]],soloEcrit:[],soloEcrit2:[[1.5,"G5",0.5],[2,"F5",2,"vib"],[4,"E5",0.5],[4.5,"D5",1.5]]},
                {name:"D9sus4",beats:8,voicing:"PLEINE",scale:"D:4",nappeNotes:["D3","A3"],basseLigne:[[0,0,3],[3,7,1],[4,0,2.5],[6.5,7,1],[7.5,-3,0.5]],basseLigne2:[[0,0,1.5],[1.5,7,0.5],[2,12,1],[3,10,1],[4,0,1.5],[5.5,7,0.5],[6,12,0.5],[6.5,10,0.5],[7,7,0.5],[7.5,-3,0.5]],soloEcrit:[],soloEcrit2:[[1,"E5",0.5],[1.5,"D5",0.5],[2,"C5",1.5,"vib"],[3.5,"B4",0.5],[4,"A4",2]]}]}'''.replace('"PLEINE"', '"%s"' % PLEINE).replace('"PETITE"', '"%s"' % PETITE)
fin = 'soloEcrit2:[[0,"G#4",0.5],[0.5,"C5",0.5],[1,"D5",1],[2,"F5",1],[3,"G5",1,"vib"]]}]}\n    ]},'
rep(fin, fin[:-len('\n    ]},')] + ',' + G + '\n    ]},')
rep('const NOUVEAUTES=[\n', 'const NOUVEAUTES=[\n["fus-quartes-basse","nouvelle v1693 : quatre notes, quatre basses — les quartes qui changent de sens (Fusion)"],   // v1693\n')
open(F, 'w', encoding='utf-8').write(s); print('OK v1693')
