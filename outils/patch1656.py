#!/usr/bin/env python3
"""v1656 — nouvelle grille de style Jazz « Montée jazz — le Si descend sur le La » (13/12), tirée de la Couleur modale du même nom,
choix de Jérémy : ballade jazz en Do à 72, 8 mesures qui se répondent (au 1er tour la Phrase pose l'idée, au 2e le Solo répond
et s'attarde sur Dom6), basse écrite qui mène à l'accord suivant. Doigtés validés par Jérémy (v1653 → v1655, fiches d'accords).
Ajoutée en fin de famille Jazz et en tête des Nouveautés."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1655 · 13/12</div>', '>v1656 · 13/12</div>')
GRILLE = '''{id:"jz-montee-jazz", soloAuto:true, phraseAuto:true, phraseDb:-1, soloDb:7, basseSon:"uprightReel", basseDb:12, basseHarmoniques:-4, rythmeDb:6, preset:"ballade", lecons:{couleurs:2, voicings:2}, root:"C", scale:"C:melodicMinor:0",   /* v1656 : tirée de la Couleur modale « Montée jazz » ; ballade à 72 en Do, 8 mesures : la Phrase au 1er tour, le Solo répond au 2e */
phrase:[["D5",0,0.5],["F5",0.5,0.5],["A5",1,2,"vib"],["G5",3,1],["F5",4,1],["D#5",5,1.5,"vib"],["D5",6.5,0.5],["B4",7,1],["C5",8,0.5],["D#5",8.5,0.5],["G5",9,1],["B5",10,2,"vib"],["A5",12,3,"vib"],["G5",15,1]],
name:"Montée jazz — le Si descend sur le La", tempo:72, groove:"jazz",
desc:"Le geste : Ré m7, Sol 7, puis Do m(maj7) et Do m6 en case 8 : un seul doigt descend, le Si (corde de Ré, case 9) sur le La (case 7). Au 1er tour la Phrase pose l'idée, au 2e le Solo répond et s'attarde sur Do m6. Pour improviser : Do mineur mélodique du début à la fin.",
chords:[{name:"Dm7",beats:4,voicing:"x-5-7-5-6-x",scale:"D:melodicMinor:1",basseLigne:[[0,0,2],[2,3,1],[3,6,1]],soloEcrit:[]},
{name:"G7",beats:4,voicing:"10-x-9-10-8-x",scale:"G:melodicMinor:4",basseLigne:[[0,0,2],[2,-5,1],[3,-6,1]],soloEcrit:[]},
{name:"CmMaj7",beats:4,voicing:"8-10-9-8-8-8",scale:"C:melodicMinor:0",basseLigne:[[0,0,2],[2,3,1],[3,2,1]],soloEcrit:[]},
{name:"Cm6",beats:4,voicing:"8-x-7-8-8-x",scale:"C:melodicMinor:0",basseLigne:[[0,0,2],[2,9,1],[3,1,1]],soloEcrit:[]},
{name:"Dm7",beats:2,voicing:"x-5-7-5-6-x",scale:"D:melodicMinor:1",basseLigne:[[0,0,1],[1,6,1]],soloEcrit:[[0,"A4",0.5],[0.5,"C5",0.5],[1,"F5",1]]},
{name:"G7",beats:2,voicing:"10-x-9-10-8-x",scale:"G:melodicMinor:4",basseLigne:[[0,0,1],[1,-6,1]],soloEcrit:[[0,"D#5",0.5],[0.5,"D5",0.5],[1,"B4",1]]},
{name:"CmMaj7",beats:4,voicing:"8-10-9-8-8-8",scale:"C:melodicMinor:0",basseLigne:[[0,0,2],[2,-1,2]],soloEcrit:[[0,"C5",1],[1,"G4",0.5],[1.5,"C5",0.5],[2,"B4",2,"vib"]]},
{name:"Cm6",beats:8,voicing:"8-x-7-8-8-x",scale:"C:melodicMinor:0",basseLigne:[[0,-3,2],[2,0,2],[4,7,2],[6,0,2]],soloEcrit:[[0,"A4",3,"vib"],[3.5,"G4",0.5],[4,"D#4",0.5],[4.5,"G4",0.5],[5,"C5",3,"vib"]]}]}'''
rep('voicing:"x-6-5-4-4-x",scale:"A:harmonicMajor:1"}]}\n]},\n{ id:"funk"',
    'voicing:"x-6-5-4-4-x",scale:"A:harmonicMajor:1"}]},\n' + GRILLE + '\n]},\n{ id:"funk"')
rep('const NOUVEAUTES=[\n', 'const NOUVEAUTES=[\n["jz-montee-jazz","nouvelle v1656 : Montée jazz, le Si descend sur le La (la Couleur modale devient une grille)"],   // v1656\n')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
