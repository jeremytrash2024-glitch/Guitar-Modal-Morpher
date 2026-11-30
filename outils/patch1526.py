# v1526 : les 7 Échelles Metal (Jérémy : garder la descente commune mais l'animer ; folk + saturée ; même phrase, mode changé ; la note du mode tenue en haut des accords)
import sys, re, json, importlib.util
sp = importlib.util.spec_from_file_location("vt", "/home/claude/gmm/outils/voix-tenue.py"); vt = importlib.util.module_from_spec(sp); sp.loader.exec_module(vt)
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
N = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def nom(m): return N[m%12] + str(m//12-1)
Q = {"m7":"0 3 7 10","7":"0 4 7 10","maj7":"0 4 7 11","m7b5":"0 3 6 10","mmaj7":"0 3 7 11","aug":"0 4 8","maj7#5":"0 4 8 11","m6":"0 3 7 9","dim7":"0 3 6 9"}
# grille : (note du mode, mode en demi-tons depuis La, [(accord, fondamentale, qualité, nom pour le passage)])
G = {
 "metal-echelle-phrygien":      ("A#", [0,1,3,5,7,8,10],  [("Am7","A","m7"),("Gm7","G","m7"),("Fmaj7","F","maj7"),("Em7b5","E","m7b5")]),
 "metal-echelle-locrien":       ("D#", [0,1,3,5,6,8,10],  [("Am7b5","A","m7b5"),("Gm7","G","m7"),("F7","F","7"),("Ebmaj7","D#","maj7")]),
 "metal-echmel-dorien-b2":      ("F#", [0,1,3,5,7,9,10],  [("Am7","A","m7"),("Gm(maj7)","G","mmaj7"),("F#m7b5","F#","m7b5"),("Em7b5","E","m7b5")]),
 "metal-echmel-locrien-2":      ("B",  [0,2,3,5,6,8,10],  [("Am7b5","A","m7b5"),("G7","G","7"),("F7","F","7"),("Ebaug","D#","aug")]),
 "metal-echharm-phrygien-dom":  ("C#", [0,1,4,5,7,8,10],  [("A7","A","7"),("Gm7","G","m7"),("Fmaj7#5","F","maj7#5"),("Em7b5","E","m7b5")]),
 "metal-echhmaj-phrygien-b4":   ("C#", [0,1,3,4,7,8,10],  [("Am7","A","m7"),("Gm7b5","G","m7b5"),("Fmaj7","F","maj7"),("Edim7","E","dim7")]),
 "metal-echhong-ultraphrygien": ("F#", [0,1,3,4,7,8,9],   [("Am6","A","m6"),("Gbmaj7","F#","maj7"),("Fmaj7","F","maj7"),("F#7/E","F#","7")]),
}
NOMBASSE = {"A":"A","G":"G","F":"F","E":"E","F#":"F#","D#":"Eb"}
# la même phrase pour les 7 modes, en degrés (degré, octave) : chaque bloc tient un degré différent — la 2de, la 3ce, la 5te, la 7e —, donc la note du mode finit toujours par être tenue
PH = [([[0,(4,0),1],[1,(5,0),.5],[1.5,(4,0),.5],[2,(3,0),1],[3,(2,0),1],[4,(1,0),2,"vib"]], [[0,(0,0),1],[1,(1,0),1]]),
      ([[0,(6,-1),1],[1,(0,0),.5],[1.5,(1,0),.5],[2,(2,0),2,"vib"],[4,(3,0),1],[5,(2,0),1]], [[0,(1,0),1],[1,(0,0),1]]),
      ([[0,(5,-1),1],[1,(0,0),.5],[1.5,(2,0),.5],[2,(4,0),2,"tiré vib"],[4,(5,0),1],[5,(4,0),1]], [[0,(3,0),1],[1,(2,0),1]]),
      ([[0,(4,-1),1],[1,(5,-1),.5],[1.5,(6,-1),.5],[2,(0,0),1],[3,(6,-1),1],[4,(6,-1),2,"vib"]], [[0,(5,-1),1],[1,(6,-1),1]])]
def real(ph, mode, tierce=False):
    out = []
    for e in ph:
        d, o = e[1]; m = 69 + mode[d] + 12*o
        out.append([e[0], nom(m)] + e[2:])
        if tierce:
            d2 = (d+2) % 7; o2 = o + (1 if d+2 >= 7 else 0); out.append([e[0], nom(69 + mode[d2] + 12*o2)] + e[2:])
    return out
def js(l): return json.dumps(l, ensure_ascii=False, separators=(",", ":"))   # sans toucher aux espaces dans « tiré vib » (bug v1523-v1533)
RIFF = '[[0,"f",2,0],[.5,"f",2,1],[1,"f",2,2],[1.5,"f",2,3],[2,"f",2,1],[2.5,"f",2,2],[3,"f",2,3],[3.5,"f",2,2],[0,"c"],[.75,"c"],[2,"c"],[2.75,"c"]]'
rapport = []
for gid, (mnote, mode, chs) in G.items():
    k = s.index('{id:"'+gid+'"'); c = s.index("chords:[", k); e = s.index("}]}", c) + 3
    anciens = re.findall(r'\{name:"[^{}]*\}', s[c:e]); assert len(anciens) == 4, gid
    scales = [re.search(r'scale:"([^"]+)"', a).group(1) for a in anciens]
    roots = ["E" if cn == "F#7/E" else r for cn, r, _ in chs]   # la basse réelle de chaque accord
    nouv = []
    for i, ((cn, r, q), sc) in enumerate(zip(chs, scales)):
        rr = N.index(r); tons = [(rr+int(x)) % 12 for x in Q[q].split()]
        pb = N.index("E") if cn == "F#7/E" else rr
        nxt = roots[i+1] if i < 3 else "A"
        res = vt.cherche(pb, N.index(nxt), tons, N.index(mnote)); assert res, (gid, cn)
        v1, v2 = res; rapport.append((gid, cn, v1, v2))
        base = cn.split("/")[0]
        a1, a2 = PH[i]
        nouv.append('{name:"%s",beats:6,voicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}' % (cn, v1, sc, js(real(a1, mode)), js(real(a1, mode, True))))
        nouv.append('{name:"%s/%s",beats:2,voicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}' % (base, NOMBASSE[nxt], v2, sc, js(real(a2, mode)), js(real(a2, mode, True))))
    h = s[k:c]
    h = re.sub(r'\s*rythmeDb:-?[\d.]+,', '', h, count=1)
    h = h.replace('{id:"'+gid+'",', '{id:"'+gid+'", riff:'+RIFF+', chugGain:CHUG, rythmeDb:RDB, soloDb:SDB, soloAuto:true, intro:1, soloSon:"saturee",   /* v1526 — la descente commune La–Sol–Fa–Mi, animée : chaque accord dure 6 temps, puis la basse suivante arrive 2 temps en avance sous les mêmes doigts (accord de passage en « /basse ») ; la note du mode (%s) reste en haut des accords. Folk en arpèges + étouffés saturés. Le Solo est la même phrase pour les 7 Échelles : seul le mode change, chaque bloc tient un degré différent (2de, 3ce, 5te, 7e) ; 2e tour à la tierce */' % mnote.replace("A#","Sib").replace("D#","Mib").replace("F#","Fa#").replace("C#","Do#").replace("B","Si"), 1)
    s = s[:k] + h + "chords:[" + ",".join(nouv) + "]}" + s[e:]
nv = "const NOUVEAUTES=[\n"
s = s.replace(nv, nv + "".join('["%s","v1526 (folk + saturée, note du mode tenue, même phrase)"],\n' % g for g in G) + "   // v1526 — Échelles Metal\n", 1)
s = s.replace("chugGain:CHUG", "chugGain:" + sys.argv[3]).replace("rythmeDb:RDB", "rythmeDb:" + sys.argv[4]).replace("soloDb:SDB", "soloDb:" + sys.argv[5])
open(dst, "w", encoding="utf-8").write(s)
for r in rapport: print(*r)
