#!/usr/bin/env python3
"""v1682 — « Le mineur à tiroirs » : nappe, basse, Solo et sax écrits (Jérémy : ils frottaient avec la note du haut,
la cachaient, étaient génériques et ne faisaient pas entendre les tiroirs ; choix : « laisser chanter le haut », toujours).
Nappe : La-Mi (Ré-La sur Ré m9) tenus, sans tierce ni tension. Basse : 1, 5 et 8, jamais la tierce. Sax au 1er tour,
guitare Solo au 2e : une note par tiroir, posée dans un trou du rythme, qui se résout d'un pas : Fa# → Mi (dorien),
Fa → Mi (éolien, Fa bref : il s'appuie sur le Mi du haut), Sib → La (phrygien), Si → La (Ré dorien). Nouveau champ d'accord nappeNotes (notes tenues de la nappe)."""
import sys
F = sys.argv[1] if len(sys.argv) > 1 else 'essai/complet.html'
s = open(F, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit('ERREUR : %d occurrence(s) pour %s' % (s.count(a), a[:90]))
    s = s.replace(a, b)
rep('>v1681 · 16/12</div>', '>v1682 · 16/12</div>')
# moteur : nappeNotes
rep('''const notes=(kv ? kv.gauche.concat(kv.droite) : [...voicingMidi].sort((a,b)=>a-b)).slice(0,4);
const t=barStart, dur=barBeats*beatSec*((gr && gr.nappeAccord)?0.97:1.1);''', '''const _nn=(gridChord && Array.isArray(gridChord.nappeNotes) && typeof _phraseMidi==="function") ? gridChord.nappeNotes.map(_phraseMidi).filter(m=>typeof m==="number") : null;   // v1682 : nappe écrite (notes tenues)
const notes=(_nn && _nn.length) ? _nn : (kv ? kv.gauche.concat(kv.droite) : [...voicingMidi].sort((a,b)=>a-b)).slice(0,4);
const t=barStart, dur=barBeats*beatSec*((gr && (gr.nappeAccord || _nn))?0.97:1.1);''')
rep('''  _routeNappeVoile=true; notes.slice(-2).forEach((m,i)=>voice(m+12, t+0.03+i*0.02, dur)); }   // v1153''', '''  if(!_nn){ _routeNappeVoile=true; notes.slice(-2).forEach((m,i)=>voice(m+12, t+0.03+i*0.02, dur)); } }   // v1153 ; v1682 : pas de voile sur une nappe écrite''')
# la grille
OLD='''{id:"fus-mineur-tiroirs-la", root:"A", scale:"A:1", feel:"droit", lecons:{immobile:2, modal:2, couleurs:2},
        name:"Le mineur à tiroirs — dorien, éolien, phrygien", tempo:94, groove:"funk",'''
NEW='''{id:"fus-mineur-tiroirs-la", root:"A", scale:"A:1", feel:"droit", lecons:{immobile:2, modal:2, couleurs:2}, phraseAuto:true, soloAuto:true,   /* v1682 : nappe, basse, Solo et sax écrits — ils laissent chanter le haut */
        phrase:[["F#4",2.5,1.5,"vib"],["E4",4,1.5],["F4",9,0.5],["E4",9.5,2],["A#4",13.5,1,"vib"],["A4",14.5,1.5],["B4",17,1.5,"vib"],["A4",18.5,1.5]],
        phrase2:[],
        name:"Le mineur à tiroirs — dorien, éolien, phrygien", tempo:94, groove:"funk",'''
rep(OLD, NEW)
rep("Pour improviser : La dorien, La éolien, La phrygien ; une seule note change à chaque tiroir.\",", "Pour improviser : La dorien, La éolien, La phrygien ; une seule note change à chaque tiroir. Le sax (1er tour) puis la guitare (2e tour) posent cette note et la font tomber d'un pas : Fa# → Mi, Fa → Mi, Sib → La, puis Si → La sur le Ré m9.\",")
rep('''        chords:[{name:"Am7",beats:8,decale:-0.5,feel:"pousse",voicing:"x-0-2-0-1-0",scale:"A:1"},
                {name:"Am7",beats:4,voicing:"x-0-2-0-1-0",scale:"A:5"},
                {name:"Am7",beats:4,feel:"laid",voicing:"x-0-2-0-1-0",scale:"A:2"},
                {name:"Dm9",beats:8,decale:-0.5,voicing:"x-5-3-5-5-x",scale:"D:1"}]},''',
'''        chords:[{name:"Am7",beats:8,decale:-0.5,feel:"pousse",voicing:"x-0-2-0-1-0",scale:"A:1",nappeNotes:["A2","E3"],basseLigne:[[0,0,1.5],[1.5,0,0.5],[3,7,0.5],[3.5,12,0.5],[4,0,1.5],[5.5,0,0.5],[7,-2,1]],soloEcrit:[],soloEcrit2:[[5.5,"E5",0.5],[6,"F#5",1.5,"vib"],[7.5,"E5",0.5]]},
                {name:"Am7",beats:4,voicing:"x-0-2-0-1-0",scale:"A:5",nappeNotes:["A2","E3"],basseLigne:[[0,0,1.5],[1.5,0,0.5],[3,7,1]],soloEcrit:[],soloEcrit2:[[1,"F5",0.5],[1.5,"E5",2]]},
                {name:"Am7",beats:4,feel:"laid",voicing:"x-0-2-0-1-0",scale:"A:2",nappeNotes:["A2","E3"],basseLigne:[[0,0,2],[3,-2,1]],soloEcrit:[],soloEcrit2:[[1.5,"A#4",1,"vib"],[2.5,"A4",1.5]]},
                {name:"Dm9",beats:8,decale:-0.5,voicing:"x-5-3-5-5-x",scale:"D:1",nappeNotes:["D3","A3"],basseLigne:[[0,0,1.5],[1.5,0,0.5],[3,7,1],[4,0,1.5],[5.5,0,0.5],[6,5,1],[7,7,1]],soloEcrit:[],soloEcrit2:[[1,"B4",1.5,"vib"],[2.5,"A4",1.5]]}]},''')
open(F, 'w', encoding='utf-8').write(s); print('OK v1682')
