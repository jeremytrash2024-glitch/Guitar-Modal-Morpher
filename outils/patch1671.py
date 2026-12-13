#!/usr/bin/env python3
"""v1671 — « Deux notes changent de pays » : démêler (Jérémy : koto et shamisen, koto et guitare se mélangent, trop de monde ;
choix : registres séparés). Chacun son étage et son moment :
 - koto une octave plus haut (Mi 5 – Mi 6), au-dessus de tout ; la guitare reste en dessous (Mi 3 – La 4) ;
 - la flûte ne chante que sur les accords byzantins (Mi(b9), La m(maj7), Mi maj7), là où arrivent Sol# et Ré# ;
 - le shamisen (Solo écrit) ne répond que sur les accords japonais, dans les silences de la flûte."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1670 · 13/12</div>', '>v1671 · 13/12</div>')
i = s.find('{id:"prog-byzantin-koto"'); j = s.find('\n]},', i); g = s[i:j]
def r(a, b, n=1):
    global g
    if g.count(a) != n: sys.exit('ERREUR grille : %d occurrence(s) pour %s' % (g.count(a), a[:90]))
    g = g.replace(a, b, 1) if n == 1 else g.replace(a, b)
r('kotoMotif:[[0,"E4",0.9],[0.5,"B4",0.5],[1,"C5",0.6],[1.5,"B4",0.45],[2,"A4",0.55],[3,"E5",0.75],[3.5,"C5",0.45],[4,"B4",0.5],[4.5,"F4",0.45]],',
  'kotoMotif:[[0,"E5",0.9],[0.5,"B5",0.5],[1,"C6",0.6],[1.5,"B5",0.45],[2,"A5",0.55],[3,"E6",0.75],[3.5,"C6",0.45],[4,"B5",0.5],[4.5,"F5",0.45]],   // v1671 : une octave plus haut, au-dessus de la guitare et du shamisen')
r('kotoMotif2:[[0,"E4",0.9],[0.5,"A4",0.5],[1,"B4",0.6],[1.5,"C5",0.45],[2,"B4",0.55],[3,"F5",0.75],[3.5,"E5",0.5],[4,"C5",0.5],[4.5,"B4",0.45]],',
  'kotoMotif2:[[0,"E5",0.9],[0.5,"A5",0.5],[1,"B5",0.6],[1.5,"C6",0.45],[2,"B5",0.55],[3,"E6",0.75],[3.5,"C6",0.5],[4,"B5",0.5],[4.5,"A5",0.45]],')
r('phrase:[["B4",0,2],["C5",2,1],["B4",3,1.5],["G#4",5,3],["F4",8,1.5],["E5",10,2],["C5",12,2.5],["B4",15,4],["A4",20,2],["C5",22,1],["E5",23,1.5],["G#4",25,4],["D#5",30,2.5],["B4",32.5,1],["G#4",33.5,1.5],["F4",35,2],["E4",37,2.5]],',
  'phrase:[["B4",5,0.75],["G#4",5.75,2.75],["F4",8.5,1.5],["C5",25,1],["G#4",26,3.5],["D#5",30,2.5],["B4",32.5,1],["G#4",33.5,1.5]],   // v1671 : la flûte seulement sur les accords byzantins, elle porte le Sol# et le Ré#')
r('Le shamisen joue sur les accords japonais, la guitare sur les accords byzantins.',
  'Chacun son étage et son moment : le koto en haut, la guitare en bas ; le shamisen répond sur les accords japonais, la flûte chante sur les accords byzantins.')
E0 = '{name:"Esus4(b9)",beats:5,voicing:"x-x-2-2-0-1",scale:"E:japanese:5",basseLigne:[[0,0,2.5],[3,0,1],[4,12,1]]}'
if g.count(E0) != 2: sys.exit('ERREUR Esus4')
k = g.find(E0); g = g[:k] + E0[:-1] + ',soloEcrit:[[0,"E5",1],[1,"F5",0.5],[1.5,"E5",0.5],[2,"C5",1],[3,"B4",1.5,"vib"]]}' + g[k+len(E0):]
k = g.rfind(E0); g = g[:k] + E0[:-1] + ',soloEcrit:[[0,"E5",0.5],[0.5,"C5",0.5],[1,"B4",1],[2,"A4",1],[3,"E4",2,"vib"]]}' + g[k+len(E0):]
r('basseLigne:[[0,-1,2.5],[3,-1,1],[4,11,1]]},\n                {name:"Fmaj7#11"',
  'basseLigne:[[0,-1,2.5],[3,-1,1],[4,11,1]],soloEcrit:[[0,"A4",0.5],[0.5,"C5",0.5],[1,"E5",1.5,"vib"],[3,"C5",0.5],[3.5,"B4",1]]},\n                {name:"Fmaj7#11"')
r('{name:"Fmaj7#11",beats:5,voicing:"x-8-9-9-10-x",scale:"E:japanese:5",basseLigne:[[0,-1,2.5],[3,-1,1],[4,11,1]]}',
  '{name:"Fmaj7#11",beats:5,voicing:"x-8-9-9-10-x",scale:"E:japanese:5",basseLigne:[[0,-1,2.5],[3,-1,1],[4,11,1]],soloEcrit:[[0,"B4",1.5,"vib"],[2,"A4",0.5],[2.5,"B4",0.5],[3,"C5",1.5]]}')
r('{name:"Am",beats:5,voicing:"x-0-7-5-5-5",scale:"E:japanese:5",basseLigne:[[0,-5,2.5],[3,-5,1],[4,7,1]]}',
  '{name:"Am",beats:5,voicing:"x-0-7-5-5-5",scale:"E:japanese:5",basseLigne:[[0,-5,2.5],[3,-5,1],[4,7,1]],soloEcrit:[[0,"A4",1],[1,"B4",0.5],[1.5,"C5",0.5],[2,"E5",2,"vib"]]}')
r('kotoDb:4,', 'kotoDb:6,   /* v1671 : +2, le koto en haut sonne plus court (−30,4 dB RMS au lieu de −26,3) */')
s = s[:i] + g + s[j:]
open(F, 'w', encoding='utf-8').write(s); print('v1671 appliquée')
