# v1523 : Solos écrits pour les 8 grilles Metal de style (Jérémy : néoclassique, bends lents, legato/tapping, trémolo ; harmonie à deux guitares ; un tour d'intro)
import sys, re, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
N = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def midi(n):
    m = re.match(r"([A-G]#?)(-?\d)$", n); return (int(m.group(2))+1)*12 + N.index(m.group(1))
def nom(m): return N[m%12] + str(m//12-1)
def tierce(note, gamme, dessous=False):
    """tierce diatonique au-dessus (ou en dessous) dans la gamme (liste de classes de hauteur)"""
    m = midi(note); pc = m % 12
    if pc in gamme:
        i = gamme.index(pc); j = (i-2) % 7 if dessous else (i+2) % 7
        d = (gamme[j]-pc) % 12
        return nom(m - (12-d) % 12 if dessous else m + d)
    return nom(m - 3 if dessous else m + 3)
def harmonise(ligne, gamme, dessous=False):
    out = []
    for e in ligne:
        out.append(e)
        h = list(e); h[1] = tierce(e[1], gamme, dessous)
        if midi(h[1]) > 88: h[1] = tierce(e[1], gamme, True)   # au-delà de la case 24 de la Mi aiguë : la deuxième guitare passe dessous
        out.append(h)
    return out
def pcs(*noms): return [N.index(x) for x in noms]
PHRYG_E = pcs("E","F","G","A","B","C","D")
AEOL_A  = pcs("A","B","C","D","E","F","G")
AEOL_E  = pcs("E","F#","G","A","B","C","D")
LOCR_E  = pcs("E","F","G","A","A#","C","D")
HARM_B  = pcs("B","C#","D","E","F#","G","A#")
HARM_A  = pcs("A","B","C","D","E","F","G#")
def js(l): return json.dumps(l, ensure_ascii=False, separators=(",", ":"))   # sans toucher aux espaces dans « tiré vib » (bug v1523-v1533)
def arpege(notes, temps):   # sextolets : monte 4 notes puis redescend, 6 par temps
    out = []; seq = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1]]
    for b in range(temps):
        for k, n in enumerate(seq): out.append([round(b + k/6, 3), n, round(1/6, 3)])
    return out

G = {}   # id -> (entete, [ (soloEcrit, soloEcrit2) par accord ])
# 1. Descente phrygienne — harmonie à deux guitares façon Maiden, au galop
A = [[[0,"E5",1],[1,"F5",.5],[1.5,"G5",.5],[2,"A5",1],[3,"G5",.5],[3.5,"F5",.5],[4,"E5",1],[5,"D5",.5],[5.5,"E5",.5],[6,"B4",2,"vib"]],
     [[0,"C5",1],[1,"A4",.5],[1.5,"C5",.5],[2,"F5",2,"tiré vib"]],
     [[0,"E5",.5],[.5,"D5",.5],[1,"C5",.5],[1.5,"B4",.5],[2,"E5",2,"vib"]]]
G["metal-heavy-phrygien"] = ("Solo : deux guitares à la tierce, façon Maiden ; seule au 1er tour, harmonisée au 2e", [(a, harmonise(a, PHRYG_E)) for a in A])
# 2. Doom — peu de notes, des bends qui pleurent ; au 2e tour, les deux guitares tirent ensemble
A = [[[0,"E5",3,"tiré vib"],[3,"D5",.5],[3.5,"C5",.5],[4,"A4",4,"vib"]],
     [[0,"D5",3,"tiré vib"],[3,"C5",.5],[3.5,"B4",.5],[4,"G4",3,"vib"],[7,"A4",1]],
     [[0,"C5",2,"tiré½ vib"],[2,"A4",1],[3,"G4",1],[4,"F5",4,"tiré vib"]],
     [[0,"E5",2,"vib"],[2,"D5",1,"lâché"],[3,"C5",1],[4,"B4",2,"tiré½ vib"],[6,"G#4",2,"vib"]]]
B = [[[0,"A5",4,"tiré vib"],[4,"G5",2],[6,"E5",2,"vib"]],
     [[0,"G5",4,"vib"],[4,"F5",2],[6,"D5",2]],
     [[0,"F5",4,"tiré vib"],[4,"E5",2],[6,"C5",2]],
     [[0,"E5",4,"vib"],[4,"D5",2],[6,"B4",2,"vib"]]]
Bh = [harmonise(b, AEOL_A) for b in B]
Bh[3] = [[0,"E5",4,"vib"],[0,"G#5",4,"vib"],[4,"D5",2],[4,"F5",2],[6,"G#4",2,"vib"],[6,"B4",2,"vib"]]   # la sensible Sol# ramène vers La
G["metal-doom-descente"] = ("Solo : bends lents et vibrato, peu de notes ; au 2e tour les deux guitares tirent ensemble, à la tierce", list(zip(A, Bh)))
# 3. Polymétrie — legato en groupes de 3 doubles croches (3 contre 4, comme le riff) ; 2e tour en tapping (sextolets), atterrissages à deux voix
A = [[[0,"E5",.25],[.25,"F#5",.25],[.5,"G5",.25],[.75,"E5",.25],[1,"F#5",.25],[1.25,"G5",.25],[1.5,"B5",1,"vib"],[2.5,"A5",.25],[2.75,"B5",.25],[3,"D6",.25],[3.25,"A5",.25],[3.5,"B5",.25],[3.75,"D6",.25],[4,"E6",2,"tiré vib"],[6,"D6",.25],[6.25,"B5",.25],[6.5,"A5",.25],[6.75,"G5",.25],[7,"F#5",.25],[7.25,"E5",.25],[7.5,"D5",.5]],
     [[0,"D5",.25],[.25,"G5",.25],[.5,"B5",.25],[.75,"D6",.25],[1,"B5",.25],[1.25,"G5",.25],[1.5,"D5",.25],[1.75,"G5",.25],[2,"B5",2,"vib"]],
     [[0,"C#5",.25],[.25,"F#5",.25],[.5,"A5",.25],[.75,"C#6",.25],[1,"A5",.25],[1.25,"F#5",.25],[1.5,"C#5",.25],[1.75,"F#5",.25],[2,"F#5",2,"tiré vib"]]]
B = [arpege(["E4","G4","B4","E5"],2)+[[2,"F#5",2,"vib"],[2,"D5",2,"vib"]]+[[4+e[0],e[1],e[2]] for e in arpege(["F#4","B4","D5","F#5"],2)]+[[6,"E5",2,"vib"],[6,"B4",2,"vib"]],
     arpege(["G4","B4","D5","G5"],2)+[[2,"F#5",2,"tiré vib"],[2,"D5",2,"tiré vib"]],
     arpege(["F#4","A4","C#5","F#5"],2)+[[2,"E5",2,"vib"],[2,"C#5",2,"vib"]]]
G["metal-djent-poly"] = ("Solo : legato en groupes de 3 (trois contre quatre, comme le riff) ; 2e tour en tapping, atterrissages à deux voix", list(zip(A, B)))
# 4. Djent locrien — legato qui tourne autour du triton Mi–Sib ; 2e tour à deux guitares dans le mode
A = [[[0,"E5",1,"vib"],[1,"F5",.25],[1.25,"G5",.25],[1.5,"A5",.25],[1.75,"A#5",.25],[2,"C6",1,"tiré vib"],[3,"A#5",.25],[3.25,"A5",.25],[3.5,"G5",.25],[3.75,"F5",.25],[4,"E5",.25],[4.25,"F5",.25],[4.5,"E5",.25],[4.75,"D5",.25],[5,"E5",1,"vib"],[6,"A#4",2,"vib"]],
     [[0,"F5",.25],[.25,"D5",.25],[.5,"A#4",.25],[.75,"D5",.25],[1,"F5",.25],[1.25,"A#5",.25],[1.5,"D6",.25],[1.75,"C6",.25],[2,"E6",2,"lâché vib"]],
     [[0,"C6",.5],[.5,"A#5",.5],[1,"A5",.5],[1.5,"G5",.5],[2,"F5",1,"vib"],[3,"E5",.5],[3.5,"F5",.5]]]
B = [[[0,"E5",2,"vib"],[2,"F5",1],[3,"G5",1],[4,"A#5",2,"tiré vib"],[6,"A5",1],[7,"G5",1]],
     [[0,"F5",2,"vib"],[2,"D5",2]],
     [[0,"A5",2,"vib"],[2,"G5",1],[3,"F5",1]]]
G["metal-djent-locrien"] = ("Solo : legato qui tourne autour du triton Mi–Sib ; 2e tour à deux guitares, à la tierce dans le mode locrien", [(a, harmonise(b, LOCR_E)) for a, b in zip(A, B)])
# 5. Blast — trémolo picking sur une mélodie lente ; 2e tour, deuxième guitare une tierce dessous
A = [[[0,"B5",4,"trémolo"],[4,"G5",2,"trémolo"],[6,"A5",2,"trémolo"]],
     [[0,"G5",4,"trémolo"],[4,"E5",2,"trémolo"],[6,"F#5",2,"trémolo"]],
     [[0,"E5",4,"trémolo"],[4,"C5",2,"trémolo"],[6,"D5",2,"trémolo"]],
     [[0,"D#5",4,"trémolo"],[4,"F#5",2,"trémolo"],[6,"B4",2,"trémolo"]]]
Bh = [harmonise(a, AEOL_E, dessous=True) for a in A[:3]] + [[[0,"D#5",4,"trémolo"],[0,"B4",4,"trémolo"],[4,"F#5",2,"trémolo"],[4,"D#5",2,"trémolo"],[6,"B4",2,"trémolo"],[6,"F#4",2,"trémolo"]]]
G["metal-black-blast"] = ("Solo : trémolo picking sur une mélodie lente, à la black metal ; 2e tour à deux guitares, la seconde une tierce dessous", list(zip(A, Bh)))
# 6. Croche volée — lead au galop (croche + deux doubles), harmonisé au 2e tour
A = [[[0,"E5",.5],[.5,"E5",.25],[.75,"F5",.25],[1,"G5",.5],[1.5,"G5",.25],[1.75,"A5",.25],[2,"B5",2,"vib"],[4,"A5",.5],[4.5,"G5",.25],[4.75,"F5",.25],[5,"E5",.5],[5.5,"D5",.25],[5.75,"E5",.25],[6,"B4",2,"vib"]],
     [[0,"C5",.5],[.5,"C5",.25],[.75,"D5",.25],[1,"F5",.5],[1.5,"E5",.25],[1.75,"D5",.25],[2,"C5",2,"tiré vib"]],
     [[0,"B4",.5],[.5,"C5",.25],[.75,"B4",.25],[1,"A4",.5],[1.5,"G4",.25],[1.75,"A4",.25],[2,"E5",2,"vib"]],
     [[0,"D5",.5],[.5,"D5",.25],[.75,"E5",.25],[1,"F5",.5],[1.5,"G5",.25],[1.75,"A5",.25],[2,"B5",2,"tiré vib"]],
     [[0,"E6",2,"vib"],[2,"D6",.5],[2.5,"C6",.25],[2.75,"B5",.25],[3,"A5",.5],[3.5,"G5",.25],[3.75,"F5",.25],[4,"E5",2,"vib"],[6,"F5",1,"tiré½"],[7,"E5",1]],
     [[0,"G5",.5],[.5,"G5",.25],[.75,"A5",.25],[1,"C6",1,"vib"],[2,"B5",.5],[2.5,"A5",.5],[3,"G5",1]],
     [[0,"A5",.5],[.5,"A5",.25],[.75,"B5",.25],[1,"D6",1,"vib"],[2,"C6",.5],[2.5,"B5",.5],[3,"A5",1]],
     [[0,"B5",.5],[.5,"G5",.5],[1,"F5",.5],[1.5,"E5",2,"vib"]]]
G["metal-croche-volee"] = ("Solo : lead au galop (une croche, deux doubles) ; 2e tour à deux guitares à la tierce, le 7/8 compris", [(a, harmonise(a, PHRYG_E)) for a in A])
# 7. Haendel — néoclassique : 1re moitié chantée et tirée, 2e moitié en arpèges sextolets ; 2e tour à deux guitares
M = [[[0,"E5",1.5,"vib"],[1.5,"D5",.5],[2,"C5",1],[3,"B4",.5],[3.5,"C5",.5]],
     [[0,"A5",1.5,"tiré vib"],[1.5,"G5",.5],[2,"F5",1],[3,"E5",.5],[3.5,"F5",.5]],
     [[0,"D5",1.5,"vib"],[1.5,"C5",.5],[2,"B4",1],[3,"A4",.5],[3.5,"B4",.5]],
     [[0,"G5",1.5,"tiré vib"],[1.5,"F5",.5],[2,"E5",1],[3,"D5",.5],[3.5,"E5",.5]],
     [[0,"C5",1.5,"vib"],[1.5,"B4",.5],[2,"A4",1],[3,"G4",.5],[3.5,"A4",.5]],
     [[0,"F5",1.5,"tiré vib"],[1.5,"E5",.5],[2,"D5",1],[3,"C5",.5],[3.5,"D5",.5]],
     [[0,"B4",.5],[.5,"C5",.5],[1,"D5",.5],[1.5,"E5",.5]],
     [[0,"G#5",2,"tiré½ vib"]],
     [[0,"A5",4,"vib"]]]
ARP = [["A4","C5","E5","A5"],["D5","F5","A5","C6"],["G4","B4","D5","G5"],["C5","E5","G5","B5"],["F4","A4","C5","F5"],["D5","F5","A5","D6"]]
M2 = [arpege(t,3)+[[3,t[3],1,"vib"]] for t in ARP]
M2 += [arpege(["E5","A5","B5","E6"],1)+[[1,"E6",1,"vib"]],
       [[k*.25,n,.25] for k,n in enumerate(["D6","C6","B5","A5","G#5","F5","E5","D5"])],
       [[0,"C5",.5],[.5,"E5",.5],[1,"A5",3,"vib"]]]
L = M + M2
Lh = [harmonise(x, HARM_A if i in (6,7,15,16) else AEOL_A) for i, x in enumerate(L)]
G["metal-haendel-ballade"] = ("Solo néoclassique : 1re moitié chantée, avec des bends ; 2e moitié en arpèges sextolets et en gamme harmonique sur Mi ; 2e tour à deux guitares", list(zip(L, Lh)))
# 8. Grieg — néoclassique au galop, mineur harmonique sur Fa# ; la reprise accélérée à deux guitares
M = [[[0,"B4",.5],[.5,"C#5",.5],[1,"D5",.5],[1.5,"E5",.5],[2,"F#5",.5],[2.5,"D5",.5],[3,"F#5",1],[4,"E5",.5],[4.5,"C#5",.5],[5,"E5",1],[6,"D5",.5],[6.5,"B4",.5],[7,"D5",1],[8,"B4",.5],[8.5,"C#5",.5],[9,"D5",.5],[9.5,"E5",.5],[10,"F#5",.5],[10.5,"D5",.5],[11,"F#5",.5],[11.5,"B5",.5]],
     [[0,"A5",.5],[.5,"F#5",.5],[1,"D5",.5],[1.5,"F#5",.5],[2,"A5",2,"vib"]],
     [[0,"A#5",2,"tiré½ vib"],[2,"C#6",.5],[2.5,"B5",.5],[3,"A#5",.5],[3.5,"G5",.5],[4,"F#5",2,"vib"],[6,"E5",.5],[6.5,"F#5",.5],[7,"G5",.5],[7.5,"A#5",.5],[8,"C#6",2,"vib"]] + [[10+k*.25,n,.25] for k,n in enumerate(["C#6","B5","A#5","G5","F#5","E5","D5","C#5"])] + [[12,"A#4",2,"vib"],[14,"C#5",.5],[14.5,"E5",.5],[15,"F#5",1]]]
Mh = [harmonise(x, HARM_B) for x in M]
G["metal-grieg-roi"] = ("Solo néoclassique en mineur harmonique (La# sur Fa#) ; la reprise accélérée à deux guitares", [(M[0], Mh[0]), (M[1], Mh[1]), (M[2], Mh[2]), (Mh[0], Mh[0]), (Mh[1], Mh[1]), (Mh[2], Mh[2])])

for gid, (doc, solos) in G.items():
    k = s.index('{id:"'+gid+'"'); c = s.index("chords:[", k); e = s.index("}]}", c) + 3
    blk = s[k:e]
    blk = blk.replace('{id:"'+gid+'",', '{id:"'+gid+'", soloAuto:true, intro:1, soloSon:"saturee",   /* v1523 — '+doc+' */', 1)
    chs = list(re.finditer(r'\{name:"[^"]+",beats:[\d.]+,', blk))
    assert len(chs) == len(solos), (gid, len(chs), len(solos))
    for m, (a, b) in reversed(list(zip(chs, solos))):
        fin = blk.index("}", m.end())
        assert "soloEcrit" not in blk[m.start():fin]
        blk = blk[:fin] + ',soloEcrit:' + js(a) + ',soloEcrit2:' + js(b) + blk[fin:]
    s = s[:k] + blk + s[e:]
V={"metal-heavy-phrygien":(10,4),"metal-doom-descente":(5.5,9.5),"metal-djent-poly":(9.5,4),"metal-djent-locrien":(9,4.5),"metal-black-blast":(9.5,-1.5),"metal-croche-volee":(7.5,2.5),"metal-haendel-ballade":(9.5,6),"metal-grieg-roi":(7.5,3)}
for g,(r,so) in V.items():   # rythmique ≈ −25 dB, Solo ≈ −23 dB (bande tél., mesurés)
    o='{id:"'+g+'", soloAuto:true, intro:1, soloSon:"saturee",'
    assert s.count(o)==1; s=s.replace(o,'{id:"'+g+'", rythmeChug:true, soloAuto:true, intro:1, soloSon:"saturee", rythmeDb:%g, soloDb:%g,'%(r,so))
o='const lvl=(vel||1)*0.6; // chug atténué : laisse passer l\'harmonie'
assert s.count(o)==1
s=s.replace(o,'const lvl=(vel||1)*0.6*((typeof _activeGrid!=="undefined" && _activeGrid && _activeGrid.rythmeChug && typeof _activeGrid.rythmeDb==="number") ? Math.pow(10,_activeGrid.rythmeDb/20) : 1); // chug atténué : laisse passer l\'harmonie ; v1523 : sur une grille marquée rythmeChug, rythmeDb règle aussi le chug')
# trémolo : pas plus de ~13 coups par seconde (à 172 BPM, 8 coups par temps ferait 23/s)
o = "p=bs/8,"; assert s.count(o) == 1; s = s.replace(o, "p=Math.max(bs/8,0.075),   /* v1523 : plafond ≈ 13 coups/s (Blast à 172 BPM) */")
nv = "const NOUVEAUTES=[\n"
lignes = "".join('["%s","v1523 (Solo écrit, deux guitares)"],\n' % g for g in G)
s = s.replace(nv, nv + lignes + "   // v1523 — Solos Metal, lot 1 (8 grilles de style)\n", 1)
open(dst, "w", encoding="utf-8").write(s)
print("ok")
