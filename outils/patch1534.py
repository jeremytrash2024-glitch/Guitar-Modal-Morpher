# v1534 : quatre grilles nouvelles en Metal — deux Malmsteen, deux Megadeth (Jérémy : « dans les styles Malmsteen et Megadeth »)
import sys, re, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
N = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def midi(n): m = re.match(r"([A-G]#?)(-?\d)$", n); return (int(m.group(2))+1)*12 + N.index(m.group(1))
def nom(m): return N[m%12] + str(m//12-1)
def tierce(note, g, dessous=False):
    m = midi(note); pc = m % 12
    if pc in g:
        i = g.index(pc); j = (i-2) % 7 if dessous else (i+2) % 7; d = (g[j]-pc) % 12
        return nom(m - (12-d) % 12 if dessous else m + d)
    return nom(m - 3 if dessous else m + 3)
def harmonise(l, g):
    out = []
    for e in l:
        out.append(e); h = list(e); h[1] = tierce(e[1], g)
        if midi(h[1]) > 88: h[1] = tierce(e[1], g, True)
        out.append(h)
    return out
def pcs(*x): return [N.index(v) for v in x]
HARM_A = pcs("A","B","C","D","E","F","G#"); PHRYG_E = pcs("E","F","G","A","B","C","D"); AEOL_E = pcs("E","F#","G","A","B","C","D")
def js(l): return json.dumps(l, ensure_ascii=False, separators=(",", ":"))
def arpege(notes, temps):
    out = []; seq = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1]]
    for b in range(temps):
        for k, n in enumerate(seq): out.append([round(b + k/6, 3), n, round(1/6, 3)])
    return out
def course(notes, d0=0, pas=.25): return [[d0 + i*pas, n, pas] for i, n in enumerate(notes)]
def ch(nom_, beats, voi, sc, a, gamme): return '{name:"%s",beats:%g,voicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}' % (nom_, beats, voi, sc, js(a), js(harmonise(a, gamme)))
GALOP = '[[0,"a"],[.5,"c"],[.75,"c"],[1,"c"],[1.5,"c"],[1.75,"c"],[2,"a"],[2.5,"c"],[2.75,"c"],[3,"c"],[3.5,"c"],[3.75,"c"]]'
G = []
# ── 1. Malmsteen : la sensible et le diminué qui grimpe ─────────────────────────────────────
C = [ch("Am",4,"x-0-7-5-5-5","A:harmonicMinor:0", [[0,"E5",.5],[.5,"A5",.5],[1,"C6",.5],[1.5,"E6",.5]]+course(["D6","C6","B5","A5"],2)+[[3,"G#5",1,"vib"]], HARM_A),
     ch("Dm/F",4,"x-8-7-7-6-x","A:harmonicMinor:0", [[0,"D5",.5],[.5,"F5",.5],[1,"A5",.5],[1.5,"D6",.5]]+course(["C6","B5","A5","G#5"],2)+[[3,"A5",1,"vib"]], HARM_A),
     ch("E7",4,"0-x-6-7-5-x","A:harmonicMinor:4", course(["G#5","B5","D6","E6","D6","B5","G#5","F5","E5","F5","G#5","A5"])+[[3,"B5",1,"tiré vib"]], HARM_A),
     ch("Fdim7/E",2,"0-x-3-4-3-4","A:harmonicMinor:4", course(["F5","G#5","B5","D6"])+[[1,"B5",1,"vib"]], HARM_A),
     ch("G#dim7/E",2,"0-x-6-7-6-7","A:harmonicMinor:4", course(["G#4","B4","D5","F5"])+[[1,"G#5",1,"vib"]], HARM_A),
     ch("Bdim7/E",2,"0-x-9-10-9-10","A:harmonicMinor:4", course(["B4","D5","F5","G#5"])+[[1,"B5",1,"vib"]], HARM_A),
     ch("Ddim7/E",2,"0-x-12-13-12-13","A:harmonicMinor:4", course(["D5","F5","G#5","B5"])+[[1,"D6",1,"vib"]], HARM_A),
     ch("Am",4,"x-0-7-5-5-5","A:harmonicMinor:0", [[0,"C6",.5],[.5,"B5",.5],[1,"A5",3,"vib"]], HARM_A)]
G.append(('{id:"metal-malmsteen-sensible", son:"crunch", riff:%s, soloAuto:true, intro:1, soloSon:"saturee", rythmeDb:RDB1, soloDb:SDB1,   /* v1534 — Malmsteen : cadence en mineur harmonique ; la même forme de diminué monte de 3 cases en 3 cases (3, 6, 9, 12) sur le Mi grave à vide qui ne bouge pas */ lecons:{cadences:2, voicings:1}, root:"A", scale:"A:harmonicMinor:0", name:"Malmsteen — le diminué qui grimpe sur le Mi", tempo:120, groove:"gallop",\n'
  'desc:"Le geste : après La m, Ré m/Fa et Mi7, la main prend UNE forme de diminué (0-x-3-4-3-4) et la monte de trois cases en trois cases — case 3, 6, 9, 12 — pendant que le Mi grave à vide sonne dessous. À écouter : la forme ne change jamais, et pourtant chaque cran remet la tension à neuf ; sur le Mi, c\'est un Mi7(b9) qui n\'en finit pas de vouloir retomber sur La. Le Sol# du mineur harmonique est la sensible qui tire vers La. Pour improviser : La mineur harmonique ; sur les diminués, l\'arpège du diminué (Fa, Sol#, Si, Ré).",\n'
  'chords:[' % GALOP + ",\n".join(C) + "]}"))
# ── 2. Malmsteen : ballade façon Bach, le La qui ne bouge pas ───────────────────────────────
C = [ch("Am",4,"x-0-7-5-5-5","A:5", arpege(["A4","C5","E5","A5"],3)+[[3,"A5",1,"vib"]], HARM_A),
     ch("Am/G",4,"3-x-x-5-5-5","A:5", arpege(["G4","C5","E5","A5"],3)+[[3,"G5",1,"vib"]], HARM_A),
     ch("D/F#",4,"2-x-x-2-3-5","A:dorian:0" if False else "A:5", arpege(["F#4","A4","D5","F#5"],3)+[[3,"A5",1,"vib"]], pcs("A","B","C","D","E","F#","G")),
     ch("Fmaj7",4,"x-8-7-5-5-5","A:5", arpege(["F4","A4","C5","E5"],3)+[[3,"A5",1,"tiré vib"]], HARM_A),
     ch("E7sus4",2,"0-x-7-7-5-5","A:harmonicMinor:4", [[0,"B5",.5],[.5,"A5",.5],[1,"E5",1,"vib"]], HARM_A),
     ch("E7",2,"0-x-6-7-5-4","A:harmonicMinor:4", course(["E6","D6","C6","B5","A5","G#5","F5","E5"]), HARM_A)]
G.append(('{id:"metal-malmsteen-bach", son:"crunch", riff:[[0,"p",2],[2,"a"],[2.5,"p",1.5]], soloAuto:true, intro:1, soloSon:"saturee", rythmeDb:RDB2, soloDb:SDB2,   /* v1534 — Malmsteen ballade : la basse descend comme chez Bach (La, Sol, Fa#, Fa, Mi) sous un La qui reste en haut (Mi aiguë case 5) ; il ne lâche qu\'à la fin pour le Sol# de Mi7 */ lecons:{cadences:2, voicings:1}, root:"A", scale:"A:5", name:"Malmsteen — la basse descend, le La reste", tempo:72, groove:"ballad",\n'
  'desc:"Le geste : le petit doigt garde le La sur la Mi aiguë, case 5, sur cinq accords ; dessous, la basse descend La – Sol – Fa# – Fa – Mi, comme une basse de Bach. Seul Mi7 lâche le La pour le Sol#, la sensible, qui rappelle La m. À écouter : la même note en haut change de rôle à chaque accord — fondamentale, neuvième, quinte, tierce, quarte suspendue. Le Solo arpège en sextolets, à la Malmsteen. Pour improviser : La éolien, Fa# sur Ré/Fa#, La mineur harmonique sur Mi7.",\n'
  'chords:[' + ",\n".join(C) + "]}"))
# ── 3. Megadeth : le Mi grave martèle, les accords montent dessus ───────────────────────────
C = [ch("Em",4,"0-x-5-4-5-x","E:2", [[0,"E5",.5,"tiré"],[.5,"G5",.5],[1,"A5",.5],[1.5,"A#5",.5],[2,"B5",2,"vib"]], PHRYG_E),
     ch("F/E",4,"0-x-7-5-6-x","E:2", [[0,"C6",.5],[.5,"A5",.5],[1,"F5",.5],[1.5,"E5",.5],[2,"F5",2,"tiré½ vib"]], PHRYG_E),
     ch("G/E",4,"0-x-5-4-3-x","E:2", [[0,"D6",.5],[.5,"B5",.5],[1,"G5",.5],[1.5,"E5",.5],[2,"G5",2,"tiré vib"]], PHRYG_E),
     ch("Bb/E",2,"0-x-8-7-6-x","E:2", [[0,"A#5",1,"vib"],[1,"F5",1]], PHRYG_E),
     ch("F/E",2,"0-x-7-5-6-x","E:2", [[0,"E5",2,"lâché vib"]], PHRYG_E)]
G.append(('{id:"metal-megadeth-mi", son:"crunch", riff:%s, chugGain:CHUG3, soloAuto:true, intro:1, soloSon:"saturee", rythmeDb:RDB3, soloDb:SDB3,   /* v1534 — Megadeth, côté Mustaine : le Mi grave à vide martèle au galop (étouffés), les accords montent dessus — Mi m, Fa, Sol, puis Sib, le triton */ lecons:{modal:2, voicings:1}, root:"E", scale:"E:2", name:"Megadeth — le Mi martèle, les accords montent", tempo:160, groove:"gallop",\n'
  'desc:"Le geste : le Mi grave à vide ne s\'arrête jamais — étouffé au galop, une croche et deux doubles ; la main gauche pose des accords sur les cordes Ré, Sol, Si : Mi m, Fa, Sol, puis Sib, et retombe sur Fa. À écouter : Fa contre Mi, le demi-ton du phrygien, et Sib contre Mi, le triton — la note du diable, la signature thrash. Pour improviser : Mi phrygien, avec le Sib comme note de passage (blue note du thrash).",\n'
  'chords:[' % GALOP + ",\n".join(C) + "]}"))
# ── 4. Megadeth : Kiko et Friedman — le Fa# suspendu ────────────────────────────────────────
C = [ch("Em9",4,"x-7-5-7-7-x","E:5", [[0,"B5",1,"tiré vib"],[1,"A5",.5],[1.5,"G5",.5],[2,"F#5",1,"vib"],[3,"E5",.5],[3.5,"D5",.5]], AEOL_E),
     ch("Cmaj7#11",4,"8-x-9-9-7-x","E:5", [[0,"E5",.5],[.5,"F#5",.5],[1,"G5",.5],[1.5,"B5",.5],[2,"D6",1,"tiré½"],[3,"B5",1,"vib"]], AEOL_E),
     ch("Am13",4,"5-x-5-5-7-x","E:3", course(["C6","B5","A5","F#5"])+[[1,"E5",.5],[1.5,"F#5",.5],[2,"A5",2,"vib"]], AEOL_E),
     ch("B7",4,"7-x-7-8-7-x","E:harmonicMinor:4", [[0,"D#6",1,"tiré vib"],[1,"C6",.5],[1.5,"B5",.5],[2,"A5",.5],[2.5,"F#5",.5],[3,"D#5",1,"vib"]], pcs("E","F#","G","A","B","C","D#"))]
G.append(('{id:"metal-megadeth-kiko", son:"crunch", riff:[[0,"p",1.5],[1.5,"a"],[2.5,"m"],[2.75,"m"],[3,"p",1]], soloAuto:true, intro:1, soloSon:"saturee", rythmeDb:RDB4, soloDb:SDB4,   /* v1534 — Megadeth, côté Kiko Loureiro et Marty Friedman : le Fa# reste en haut (Si case 7) sur quatre accords riches ; Solo en bends japonisants (Friedman) et en dorien (Kiko) */ lecons:{modal:2, voicings:2}, root:"E", scale:"E:5", name:"Megadeth — Kiko et Friedman, le Fa# suspendu", tempo:96, groove:"ballad",\n'
  'desc:"Le geste : le Fa# reste sous le petit doigt, corde de Si case 7, sur Mi m9, Do maj7#11, La m13 et Si7 ; la main glisse d\'une position à l\'autre autour de lui. À écouter : la même note est la neuvième de Mi m, la quarte augmentée de Do (la couleur lydienne de Kiko), la sixte de La m (le dorien brésilien) et la quinte de Si7. Le Solo tire les notes à la Friedman, en bends lents presque japonais. Pour improviser : Mi éolien, Fa# et Do# sur La m13 (dorien), Ré# sur Si7.",\n'
  'chords:[' + ",\n".join(C) + "]}"))
# insertion après Haendel
k = s.index('{id:"metal-haendel-ballade"'); e = s.index("}]}", s.index("chords:[", k)) + 3
assert s[e] == ",", repr(s[e:e+5])
s = s[:e] + ",\n" + ",\n".join(G) + s[e:]
for a, b in zip(["RDB1","SDB1","RDB2","SDB2","RDB3","SDB3","CHUG3","RDB4","SDB4"], sys.argv[3:12]): s = s.replace(a, b)
nv = "const NOUVEAUTES=[\n"
s = s.replace(nv, nv + '["metal-malmsteen-sensible","nouvelle v1534 (Malmsteen)"],\n["metal-malmsteen-bach","nouvelle v1534 (Malmsteen)"],\n["metal-megadeth-mi","nouvelle v1534 (Megadeth)"],\n["metal-megadeth-kiko","nouvelle v1534 (Megadeth)"],\n   // v1534 — Malmsteen et Megadeth\n', 1)
open(dst, "w", encoding="utf-8").write(s)
print("ok")
