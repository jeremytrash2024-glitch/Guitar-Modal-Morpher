#!/usr/bin/env python3
"""v1698 — 3e grille en quartes (Jérémy) : So What pleine (3 quartes + une tierce en haut, 5 notes), l'accord et son voisin d'un ton,
puis une quarte plus haut : Ré m11 ↔ Mi m11 (Ré dorien), Sol m11 ↔ La m11 (Sol dorien). Le motif du sax monte d'une quarte avec la main."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1697 · 16/12</div>', '>v1698 · 17/12</div>')
B1 = '[[0,0,1.5],[1.5,7,0.5],[2,0,1],[3,7,1]]'
def b2(app): return '[[0,0,1],[1,7,0.5],[1.5,10,0.5],[2,12,1],[3,7,0.5],[3.5,%d,0.5]]' % app
V = {"Dm11":"x-5-5-5-6-5","Em11":"x-7-7-7-8-7","Gm11":"x-10-10-10-11-10","Am11":"x-12-12-12-13-12"}
SC = {"Dm11":"D:1","Em11":"D:1","Gm11":"G:1","Am11":"G:1"}
seq = [("Dm11",1,'[[0.5,"A5",0.5],[1,"G5",0.5],[1.5,"F5",0.5],[2,"D5",2,"vib"]]'),
       ("Em11",-1,'[[1,"E5",0.5],[1.5,"G5",0.5],[2,"A5",2,"vib"]]'),
       ("Dm11",1,'[[0.5,"C5",0.5],[1,"D5",0.5],[1.5,"F5",0.5],[2,"A5",2,"vib"]]'),
       ("Em11",2,'[[1,"G5",0.5],[1.5,"E5",0.5],[2,"B4",2]]'),
       ("Gm11",1,'[[0.5,"D6",0.5],[1,"C6",0.5],[1.5,"A#5",0.5],[2,"G5",2,"vib"]]'),
       ("Am11",-1,'[[1,"A5",0.5],[1.5,"C6",0.5],[2,"D6",2,"vib"]]'),
       ("Gm11",1,'[[0.5,"F5",0.5],[1,"G5",0.5],[1.5,"A#5",0.5],[2,"D6",2,"vib"]]'),
       ("Am11",4,'[[1,"C6",0.5],[1.5,"A5",0.5],[2,"E5",2]]')]
chords = ',\n                '.join('{name:"%s",beats:4,voicing:"%s",scale:"%s",basseLigne:%s,basseLigne2:%s,soloEcrit:[],soloEcrit2:%s}' % (n, V[n], SC[n], B1, b2(a), so) for n, a, so in seq)
G = '''
{id:"fus-quartes-sowhat", root:"D", scale:"D:1", feel:"droit", fondamentale:"nom", phraseAuto:true, soloAuto:true,   /* v1698 — So What, l'accord et son voisin, puis une quarte plus haut (Jérémy) */
        name:"So What en quartes — Ré dorien, puis une quarte plus haut", tempo:96, groove:"fusionDroit",
        desc:"Le geste : une seule forme, trois quartes et une tierce en haut ; elle glisse d'un ton et revient, puis saute d'une quarte (case 5 → case 10) et recommence. Pour improviser : Ré dorien, puis Sol dorien. Le motif du sax monte d'une quarte avec la main ; au 2e tour, la guitare répond plus haut.",
        phrase:[["D5",1,0.5],["F5",1.5,0.5],["G5",2,1.5,"vib"],["E5",5,1],["D5",6,1.5],["C5",9,0.5],["D5",9.5,0.5],["F5",10,1.5,"vib"],["G5",13,0.5],["E5",13.5,0.5],["D5",14,1.5],
                ["G4",17,0.5],["A#4",17.5,0.5],["C5",18,1.5,"vib"],["A4",21,1],["G4",22,1.5],["F4",25,0.5],["G4",25.5,0.5],["A#4",26,1.5,"vib"],["C5",29,0.5],["A4",29.5,0.5],["G4",30,1.5]],
        phrase2:[],
        chords:[''' + chords + ''']}'''
fin = '[[1,"E5",0.5],[1.5,"C#5",2.5,"vib"]]}]}\n    ]},'
rep(fin, fin[:-len('\n    ]},')] + ',' + G + '\n    ]},')
rep('const NOUVEAUTES=[\n', 'const NOUVEAUTES=[\n["fus-quartes-sowhat","nouvelle v1698 : So What en quartes, Ré dorien puis une quarte plus haut (Fusion)"],   // v1698\n')
open(F, 'w', encoding='utf-8').write(s); print('OK v1698')
