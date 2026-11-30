# v1536 : les 4 grilles Malmsteen/Megadeth — folk en arpèges + étouffés saturés ; gammes corrigées (le 1er champ = tonique du mode) ; Ré/Fa# jouable
import sys, re, json
src, dst, rdb, chug = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
s = open(src, encoding="utf-8").read()
def js(l): return json.dumps(l, ensure_ascii=False, separators=(",", ":"))
def grille(i):
    k = s.index('{id:"%s"' % i); e = s.index("}]}", s.index("chords:[", k)) + 3; return k, e
R = {}
R["metal-malmsteen-sensible"] = [[b+h, "f", .5, r] for b in range(4) for h, r in ((0, [0,2,1,3][b]), (.5, [2,3,1,2][b]))] + [[b+h, "c"] for b in range(4) for h in (.5, .75)]
R["metal-malmsteen-bach"] = [[k*.5, "f", 1, r] for k, r in enumerate([0,1,2,3,2,1,2,3])]
R["metal-megadeth-mi"] = [[b+h, "f", .5, r] for b in range(4) for h, r in ((0, [1,2,3,2][b]), (.5, [3,2,1,2][b]))] + [[b+h, "c"] for b in range(4) for h in ((.5, .75) if b in (0, 2) else (0, .5, .75))]
R["metal-megadeth-kiko"] = [[k*.5, "f", 1, r] for k, r in enumerate([0,1,2,3,2,1,2,3])] + [[2.5, "c"], [2.75, "c"]]
for i, rf in R.items():
    k, e = grille(i); g = s[k:e]
    g = g.replace('son:"crunch", ', "", 1)
    g = re.sub(r"riff:\[\[.*?\]\], ", "riff:%s, chugGain:%s, " % (js(sorted(rf, key=lambda x: x[0])), chug), g, 1)
    g = re.sub(r"(chugGain:[0-9.]+), chugGain:[0-9.]+", r"\1", g)   # ancien chugGain de Megadeth-mi
    g = re.sub(r"rythmeDb:-?[0-9.]+", "rythmeDb:%s" % rdb, g, 1)
    if i == "metal-malmsteen-sensible":
        for n in ("E7", "Fdim7/E", "G#dim7/E", "Bdim7/E", "Ddim7/E"):
            g = g.replace('{name:"%s",beats:' % n, '{name:"%s",beats:' % n)  # repère
        g = g.replace('scale:"A:harmonicMinor:4"', 'scale:"E:harmonicMinor:4"')
    if i == "metal-malmsteen-bach":
        g = g.replace('voicing:"2-x-x-2-3-5",scale:"A:5"', 'voicing:"2-x-0-2-3-2",scale:"A:1"', 1)
        g = g.replace('scale:"A:harmonicMinor:4"', 'scale:"E:harmonicMinor:4"')
        g = g.replace("le petit doigt garde le La sur la Mi aiguë, case 5, sur cinq accords", "le petit doigt garde le La sur la Mi aiguë, case 5, sur La m, La m/Sol et Fa maj7 (Ré/Fa# le lâche un instant : 2-x-0-2-3-2, Ré à vide au milieu)")
    if i == "metal-megadeth-mi":
        g = g.replace('{name:"Bb/E",beats:2,voicing:"0-x-8-7-6-x",scale:"E:2"', '{name:"Bb/E",beats:2,voicing:"0-x-8-7-6-x",scale:"E:6"', 1)
    if i == "metal-megadeth-kiko":
        g = g.replace('voicing:"5-x-5-5-7-x",scale:"E:3"', 'voicing:"5-x-5-5-7-x",scale:"A:1"', 1)
        g = g.replace('scale:"E:harmonicMinor:4"', 'scale:"B:harmonicMinor:4"', 1)
    g = g.replace('/* v1534 —', '/* v1536 : folk en arpèges + étouffés saturés (Jérémy) ; gammes corrigées — v1534 —', 1)
    s = s[:k] + g + s[e:]
for i in R: s = s.replace('["%s","nouvelle v1534' % i, '["%s","refaite v1536 : folk en arpèges' % i, 1)
open(dst, "w", encoding="utf-8").write(s); print("ok")
