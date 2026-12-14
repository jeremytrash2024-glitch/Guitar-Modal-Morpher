#!/usr/bin/env python3
"""v1678 — « néo-soul en Do mineur » (grille v1677) : retour aux accords de Gemini, noms corrigés (14/12).
Jérémy préfère les doigtés de Gemini (« ça commence par un barré comme j'aime pas trop, et vu que ça part de là le reste suit »),
mesure 4 comprise (Ré m7♭5, choisi par Jérémy). Noms corrigés : G7alt → G7(b9,b13) (3-x-3-4-4-4 n'a pas de #9) ;
Bb13sus4 → Bb13 (6-x-6-7-8-8 a le Ré, la tierce). Si♭ 13 reprend sa mesure entière.
Solo, sax et basse réécrits là où ils ne collaient plus : sur les temps, une note de l'accord ; basse qui mène au Ré et au La♭ ; sous Sol 7(♭9,♭13), pas de Ré à la basse (il frotterait contre le Mi♭ de l'accord)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1677 · 14/12</div>', '>v1678 · 14/12</div>')
i = s.index('{id:"fus-sol-immobile-neosoul"'); j = s.index(']}]}', i) + 4
ancien = s[i:j]
GRILLE = '''{id:"fus-sol-immobile-neosoul", lecons:{couleurs:2}, nappeAccord:true, fondamentale:"nom", root:"C", scale:"C:1", voix:"guitar", guitare:"electric", feel:"laid", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:3, soloDb:3, rythmeDb:13, basseSon:"fingerReel", basseHauteurReelle:true, basseDb:-2, basseHarmoniques:-16,   // v1677 — grille de Gemini arrangée en néo-soul ; v1678 : retour aux doigtés de Gemini, noms corrigés (Jérémy)
name:"La grille de Gemini — néo-soul en Do mineur", tempo:76, groove:"fusionDroit",
desc:"Le geste : huit accords riches de Gemini, entre les cases 1 et 8, sans corde à vide. Do m9 et Fa 13 en bas du manche, puis la main monte : Mi♭ maj9, Ré m7♭5, La♭ maj7#11, redescend pour Sol 7(♭9,♭13), et finit en case 6-8 sur Do m11 et Si♭ 13. Entre deux accords, glisse d'une case par en dessous. Pour improviser : Do dorien sur Do m9 et Fa 13 ; Mi♭ majeur de Mi♭ maj9 à Ré m7♭5 ; La♭ lydien ; Do mineur harmonique sur Sol 7 ; Do dorien et Si♭ mixolydien à la fin.",
phrase:[["C5",0.5,0.5],["D#5",1,0.5],["F5",1.5,0.5],["G5",2,1.5,"vib"],["A#5",9,0.5],["G#5",9.5,0.5],["G5",10,2,"vib"],["C5",16,1],["D#5",17,1],["G5",18,2,"vib"],["C5",25,0.5],["D#5",25.5,0.5],["F5",26,0.5],["G5",26.5,1.5,"vib"]],
phrase2:[["G5",0,1.5,"vib"],["F5",1.5,0.5],["D#5",2,0.5],["C5",2.5,1.5],["A#4",8,1],["D5",9,1],["D#5",10,1],["G5",11,1],["D#5",16,0.5],["D5",16.5,0.5],["C5",17,1],["G5",18,2,"vib"],["G5",24.5,3.5,"vib"]],
chords:[{name:"Cm9",beats:4,voicing:"x-3-1-3-3-3",scale:"C:1",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,4,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,7,0.5],[2,0,"x"],[2.5,10,0.5],[3,7,0.5],[3.5,4,0.5]]},
{name:"F13",beats:4,voicing:"1-x-1-2-3-3",scale:"F:4",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,-1,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,10,0.5],[2,7,1],[3,4,0.5],[3.5,-1,0.5]],soloEcrit:[[0.5,"F5",0.5],[1,"D#5",0.5],[1.5,"C5",0.5],[2,"A4",1,"vib"],[3,"G4",1]],soloEcrit2:[[0,"A4",0.5],[0.5,"C5",0.5],[1,"D#5",0.5],[1.5,"F5",0.5],[2,"G5",2,"vib"]]},
{name:"Ebmaj9",beats:4,voicing:"x-6-5-7-6-x",scale:"D#:0",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,0,0.5]],basseLigne2:[[0,0,1],[1,7,0.5],[1.5,11,0.5],[2,12,1],[3,7,0.5],[3.5,12,0.5]]},
{name:"Dm7b5",beats:4,voicing:"x-5-6-5-6-x",scale:"D:6",basseLigne:[[0,0,2.5],[2.5,3,1],[3.5,5,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,10,0.5],[2,6,0.5],[2.5,0,"x"],[3,3,0.5],[3.5,5,0.5]],soloEcrit:[[0.5,"G#4",0.5],[1,"C5",0.5],[1.5,"A#4",0.25],[1.75,"C5",0.25],[2,"F5",1],[3,"G#4",1]],soloEcrit2:[[0.5,"G5",0.5],[1,"F5",0.5],[1.5,"D#5",0.5],[2,"C5",0.5],[2.5,"A#4",0.5],[3,"G#4",1]]},
{name:"Abmaj7#11",beats:4,voicing:"4-x-5-5-3-x",scale:"G#:3",basseLigne:[[0,0,2.5],[2.5,4,1],[3.5,0,0.5]],basseLigne2:[[0,0,1],[1,7,0.5],[1.5,12,0.5],[2,11,1],[3,4,0.5],[3.5,0,0.5]]},
{name:"G7(b9,b13)",beats:4,voicing:"3-x-3-4-4-4",scale:"G:harmonicMinor:4",basseLigne:[[0,0,2.5],[2.5,10,1],[3.5,4,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,10,0.5],[2,8,0.5],[2.5,10,0.5],[3,8,0.5],[3.5,4,0.5]],soloEcrit:[[0.5,"B4",0.5],[1,"F5",0.5],[1.5,"D#5",0.5],[2,"G#5",1,"vib"],[3,"G5",1]],soloEcrit2:[[0,"G4",0.5],[0.5,"B4",0.5],[1,"F5",0.5],[1.5,"D#5",0.5],[2,"G#5",0.5],[2.5,"G5",0.5],[3,"F5",0.5],[3.5,"D#5",0.5]]},
{name:"Cm11",beats:4,voicing:"8-x-8-8-6-8",scale:"C:1",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,-1,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,7,0.5],[2,0,"x"],[2.5,10,0.5],[3,7,0.5],[3.5,-1,0.5]]},
{name:"Bb13",beats:4,voicing:"6-x-6-7-8-8",scale:"A#:4",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,1,0.5]],basseLigne2:[[0,0,1],[1,7,0.5],[1.5,12,0.5],[2,4,1],[3,7,0.5],[3.5,1,0.5]],soloEcrit:[[0.5,"D#5",0.5],[1,"F5",1],[2,"D5",1],[3,"G4",1]],soloEcrit2:[[0,"G#4",0.5],[0.5,"C5",0.5],[1,"D5",1],[2,"F5",1],[3,"G5",1,"vib"]]}]}'''
rep(ancien, GRILLE)
rep('["fus-sol-immobile-neosoul","nouvelle v1677 : le Sol qui ne bouge pas, néo-soul en Do mineur (la grille de Gemini arrangée)"],   // v1677',
    '["fus-sol-immobile-neosoul","v1678 : la grille de Gemini, néo-soul en Do mineur (ses accords, noms corrigés)"],   // v1677 ; v1678 : accords de Gemini')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
