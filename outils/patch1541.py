# v1541 — grille Jazz « Les arpèges en cinq niveaux » : Mi m7, Do maj7, La m7, Si 7 ; un tour de rythmique, puis 5 passages, un niveau par passage.
import sys, json
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def js(l): return json.dumps(l, ensure_ascii=False, separators=(",",":"))
A={  # nom: (doigté, gamme, basse)
 "Em7":("x-7-9-7-8-x","E:5",[[0,12,1],[1,15,1],[2,19,1],[3,9,1]]),
 "Cmaj7":("8-x-9-9-8-x","C:3",[[0,12,1],[1,16,1],[2,19,1],[3,10,1]]),
 "Am7":("5-x-5-5-5-x","A:1",[[0,12,1],[1,15,1],[2,19,1],[3,13,1]]),
 "B7":("7-x-7-8-7-x","B:harmonicMinor:4",[[0,12,1],[1,16,1],[2,19,1],[3,18,1]]),
}
ORDRE=["Em7","Cmaj7","Am7","B7"]
def noires(ns): return [[i,n,1] for i,n in enumerate(ns)]
def croches(ns): return [[i*0.5,n,0.5] for i,n in enumerate(ns)]
N={
 1:[noires("E4 G4 B4 D5".split()), noires("C4 E4 G4 B4".split()), noires("A3 C4 E4 G4".split()), noires("B3 D#4 F#4 A4".split())],
 2:[croches("B4 D5 E5 G5 E5 D5 B4 G4".split()), croches("G4 E4 C4 B3 C4 E4 G4 B4".split()), croches("C5 A4 G4 E4 G4 A4 C5 E5".split()), croches("D#5 B4 A4 F#4 A4 B4 D#5 F#5".split())],
 3:[croches("G5 E5 D5 B4 G4 B4 D5 B4".split()), croches("C5 B4 G4 E4 G4 B4 E5 B4".split()), croches("A4 C5 E5 G5 E5 G5 E5 C5".split()), croches("B4 A4 F#4 D#4 F#4 A4 B4 A4".split())],
 4:[croches("G4 B4 D5 D#5 E5 D5 B4 A#4".split()), croches("B4 G4 E4 D#4 E4 G4 B4 C#5".split()), croches("C5 A4 E4 F4 E4 G4 C5 D5".split()), croches("D#5 B4 A4 A#4 B4 A4 F#4 D#4".split())],
 5:[croches("E4 F#4 G4 B4 D5 E5 D5 B4".split()), croches("C5 B4 A4 G4 E4 G4 B4 G#4".split()), croches("A4 B4 C5 E5 G5 F#5 E5 D5".split()),
    [[0,"D#5",0.5],[0.5,"C5",0.5],[1,"B4",0.5],[1.5,"A4",0.5],[2,"F#4",0.5],[2.5,"D#4",0.5],[3,"E4",1,"vib"]]],
}
# notes longues : la dernière du niveau 1 et le haut de chaque montée gardent un peu de vibrato
N[1][3][-1]=[3,"A4",1,"vib"]
chords=[]
for passage in range(6):
    for k,nom in enumerate(ORDRE):
        v,sc,bl=A[nom]
        c='{name:"%s",beats:4,voicing:"%s",scale:"%s",basseLigne:%s,soloEcrit:%s}'%(nom,v,sc,js(bl),js(N[passage][k] if passage else []))
        chords.append(c)
grille=('{id:"jz-arpeges-cinq-niveaux", soloAuto:true, soloDb:8.5, basseDb:-3, rythmeDb:13, root:"E", scale:"E:5", lecons:{cadences:2, voicings:2, harmonique:2},   // v1541 — Jérémy, d\'après « 5 níveis de arpejos » : un tour de rythmique, puis le Solo monte d\'un niveau à chaque passage\n'
 'name:"Les arpèges en cinq niveaux",\ntempo:80, groove:"jazz",\n'
 'desc:"Le geste : Mi m7, Do maj7, La m7, Si 7, six fois. D\'abord la rythmique seule, puis un niveau par passage : partir de la fondamentale, rejoindre la note la plus proche, mêler triades et motifs, approcher d\'un demi-ton, motifs mélodiques. Pour improviser : l\'arpège de chaque accord ; sur Si 7, le Do et le Ré#.",\n'
 'chords:['+",\n".join(chords)+']},\n')
anc='{id:"jz-deux-noms-un-accord"'
assert t.count(anc)==1; t=t.replace(anc, grille+anc)
anc2='const NOUVEAUTES=[\n'
assert t.count(anc2)==1; t=t.replace(anc2, anc2+'["jz-arpeges-cinq-niveaux","nouvelle v1541 : les arpèges en cinq niveaux"],   // v1541\n')
open(sys.argv[2],'w',encoding='utf-8').write(t)
print('ok', len(chords))
