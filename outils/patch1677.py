#!/usr/bin/env python3
"""v1677 — nouvelle grille Fusion / Néo-Soul « Le Sol qui ne bouge pas — néo-soul en Do mineur » (14/12).
Jérémy a envoyé une grille de Gemini (Cm9 F13 Ebmaj9 Dm7b5 Abmaj7#11 G7alt Cm11 Bb13sus4) et l'a fait arranger en néo-soul.
Choix de Jérémy : Fa m9 à la mesure 4 (à la place de Ré m7b5), grille dans l'essai.
Le mécanisme : un Sol4 (corde de Si, case 8) en haut de chaque accord, qui change de nom ; il ne monte qu'une fois,
d'une case (La♭, corde de Si case 9), sur Sol 7♭9. Toute la main entre les cases 6 et 11. Mesure 8 : Si♭ 13sus4 → Si♭ 13
(la quarte descend sur la tierce, corde de Sol 8 → 7). Feel laid-back, Fusion droite à 76.
Sax (Phrase) sur Do m11, Mi♭ maj7, La♭ maj7, Do m11 ; guitare (Solo) sur Fa 9, Fa m9, Sol 7♭9, Si♭ 13 : jamais ensemble.
Un motif de sax (trois croches qui montent, le Sol tenu) qui ne revient jamais pareil ; au 2e tour, tout change et la basse s'anime."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1676 · 14/12</div>', '>v1677 · 14/12</div>')
GRILLE = '''{id:"fus-sol-immobile-neosoul", lecons:{immobile:2}, nappeAccord:true, fondamentale:"nom", root:"C", scale:"C:1", voix:"guitar", guitare:"electric", feel:"laid", soloAuto:true, phraseAuto:true, phraseSon:"sax", phraseDb:3, soloDb:3, rythmeDb:13, basseSon:"fingerReel", basseHauteurReelle:true, basseDb:-2, basseHarmoniques:-16,   /* niveaux mesurés (bande téléphone) contre « La seule dominante » et « L'accent qui glisse » : rythmique devant, basse 4 dB dessous */   // v1677 — grille de Gemini arrangée en néo-soul : un Sol immobile (corde de Si, case 8) en haut des huit accords
name:"Le Sol qui ne bouge pas — néo-soul en Do mineur", tempo:76, groove:"fusionDroit",
desc:"Le geste : le Sol de la corde de Si, case 8, reste en haut des huit accords et change de nom à chaque fois : quinte de Do m11, 9 de Fa 9, tierce de Mi♭ maj7, 9 de Fa m9, 7 de La♭ maj7, 13 de Si♭ 13. Il ne monte qu'une fois, d'une case, sur Sol 7♭9 (il devient La♭), puis il retombe. Entre deux accords, glisse d'une case par en dessous. Sur Si♭ 13sus4, tire la case 8 sur la 7, corde de Sol : la quarte descend sur la tierce. Pour improviser : Do dorien sur Do m11 et Fa 9 ; Mi♭ majeur de Mi♭ maj7 à La♭ maj7 ; Do mineur harmonique sur Sol 7♭9 ; Si♭ mixolydien à la fin. Vise le Sol.",
phrase:[["C5",0.5,0.5],["D#5",1,0.5],["F5",1.5,0.5],["G5",2,1.5,"vib"],["A#5",9,0.5],["G#5",9.5,0.5],["G5",10,2,"vib"],["C5",16,1],["D#5",17,1],["G5",18,2,"vib"],["C5",25,0.5],["D#5",25.5,0.5],["F5",26,0.5],["G5",26.5,1.5,"vib"]],
phrase2:[["G5",0,1.5,"vib"],["F5",1.5,0.5],["D#5",2,0.5],["C5",2.5,1.5],["A#4",8,1],["D5",9,1],["D#5",10,1],["G5",11,1],["D#5",16,0.5],["D5",16.5,0.5],["C5",17,1],["G5",18,2,"vib"],["G5",24.5,3.5,"vib"]],
chords:[{name:"Cm11",beats:4,voicing:"8-8-8-8-8-x",scale:"C:1",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,4,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,7,0.5],[2,0,"x"],[2.5,10,0.5],[3,7,0.5],[3.5,4,0.5]]},
{name:"F9",beats:4,voicing:"x-8-7-8-8-x",scale:"F:4",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,-1,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,10,0.5],[2,7,1],[3,4,0.5],[3.5,-1,0.5]],soloEcrit:[[0.5,"F5",0.5],[1,"D#5",0.5],[1.5,"C5",0.5],[2,"A4",1,"vib"],[3,"G4",1]],soloEcrit2:[[0,"A4",0.5],[0.5,"C5",0.5],[1,"D#5",0.5],[1.5,"F5",0.5],[2,"G5",2,"vib"]]},
{name:"Ebmaj7",beats:4,voicing:"x-6-8-7-8-x",scale:"D#:0",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,1,0.5]],basseLigne2:[[0,0,1],[1,7,0.5],[1.5,11,0.5],[2,12,1],[3,7,0.5],[3.5,1,0.5]]},
{name:"Fm9",beats:4,voicing:"x-8-6-8-8-x",scale:"F:1",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,2,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,10,0.5],[2,7,0.5],[2.5,0,"x"],[3,3,0.5],[3.5,2,0.5]],soloEcrit:[[0.5,"G#4",0.5],[1,"C5",0.5],[1.5,"A#4",0.25],[1.75,"C5",0.25],[2,"D#5",1],[3,"G4",1]],soloEcrit2:[[0.5,"G5",0.5],[1,"F5",0.5],[1.5,"D#5",0.5],[2,"C5",0.5],[2.5,"G#4",0.5],[3,"G4",1]]},
{name:"Abmaj7",beats:4,voicing:"x-11-10-8-8-x",scale:"G#:3",basseLigne:[[0,0,2.5],[2.5,4,1],[3.5,0,0.5]],basseLigne2:[[0,0,1],[1,7,0.5],[1.5,12,0.5],[2,11,1],[3,4,0.5],[3.5,0,0.5]]},
{name:"G7b9",beats:4,voicing:"x-10-9-10-9-x",scale:"G:harmonicMinor:4",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,4,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,10,0.5],[2,8,0.5],[2.5,7,0.5],[3,5,0.5],[3.5,4,0.5]],soloEcrit:[[0.5,"B4",0.5],[1,"D5",0.5],[1.5,"F5",0.5],[2,"G#5",1,"vib"],[3,"G5",1]],soloEcrit2:[[0,"G4",0.5],[0.5,"B4",0.5],[1,"D5",0.5],[1.5,"F5",0.5],[2,"G#5",0.5],[2.5,"G5",0.5],[3,"F5",0.5],[3.5,"D#5",0.5]]},
{name:"Cm11",beats:4,voicing:"8-8-8-8-8-x",scale:"C:1",basseLigne:[[0,0,2.5],[2.5,7,1],[3.5,-1,0.5]],basseLigne2:[[0,0,1],[1,12,0.5],[1.5,7,0.5],[2,0,"x"],[2.5,10,0.5],[3,7,0.5],[3.5,-1,0.5]]},
{name:"Bb13sus4",beats:2,voicing:"6-x-6-8-8-x",scale:"A#:4",basseLigne:[[0,0,2]],basseLigne2:[[0,0,1],[1,7,0.5],[1.5,12,0.5]],soloEcrit:[[0.5,"D#5",0.5],[1,"F5",1]],soloEcrit2:[[0,"G#4",0.5],[0.5,"C5",0.5],[1,"D#5",1]]},
{name:"Bb13",beats:2,voicing:"6-x-6-7-8-x",scale:"A#:4",basseLigne:[[0,0,1.5],[1.5,1,0.5]],basseLigne2:[[0,0,1],[1,4,0.5],[1.5,1,0.5]],soloEcrit:[[0,"D5",1],[1,"G4",1]],soloEcrit2:[[0,"D5",0.5],[0.5,"F5",0.5],[1,"G5",1,"vib"]]}]}'''
rep('scale:"G#:4",basseLigne:[[0,0,1],[1,7,0.5],[1.5,6,0.5]],soloEcrit:[[0,"C5",0.5],[0.5,"D#5",0.5],[1,"F5",0.5],[1.5,"F#5",0.5]]}]}\n    ]},\n{ id:"beatles"',
    'scale:"G#:4",basseLigne:[[0,0,1],[1,7,0.5],[1.5,6,0.5]],soloEcrit:[[0,"C5",0.5],[0.5,"D#5",0.5],[1,"F5",0.5],[1.5,"F#5",0.5]]}]},\n' + GRILLE + '\n    ]},\n{ id:"beatles"')
rep('const NOUVEAUTES=[\n', 'const NOUVEAUTES=[\n["fus-sol-immobile-neosoul","nouvelle v1677 : le Sol qui ne bouge pas, néo-soul en Do mineur (la grille de Gemini arrangée)"],   // v1677\n')
open(F, 'w', encoding='utf-8', newline='').write(s)
print('OK', F)
