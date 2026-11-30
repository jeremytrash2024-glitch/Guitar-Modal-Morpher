# v1527 : Échelles Metal, doigtés refaits (Jérémy : « c'est quoi ces accords ? c'est pour quelqu'un qui a trois mains ? »)
# on repart des formes d'origine ; la note du mode en haut seulement si la main suit, sinon la folk la joue en haut de son arpège (folkPlus)
import sys, re, json, importlib.util
sp = importlib.util.spec_from_file_location("vt", "/home/claude/gmm/outils/voix-tenue.py"); vt = importlib.util.module_from_spec(sp); sp.loader.exec_module(vt)
src_orig, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]          # art1525 (formes d'origine), art1526, sortie
o_ = open(src_orig, encoding="utf-8").read(); s = open(src, encoding="utf-8").read()
N = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]
def nom(m): return N[m%12] + str(m//12-1)
OPEN = [40, 45, 50, 55, 59, 64]
MODE = {"metal-echelle-phrygien":("A#",[0,1,3,5,7,8,10]), "metal-echelle-locrien":("D#",[0,1,3,5,6,8,10]), "metal-echmel-dorien-b2":("F#",[0,1,3,5,7,9,10]),
        "metal-echmel-locrien-2":("B",[0,2,3,5,6,8,10]), "metal-echharm-phrygien-dom":("C#",[0,1,4,5,7,8,10]), "metal-echhmaj-phrygien-b4":("C#",[0,1,3,4,7,8,10]),
        "metal-echhong-ultraphrygien":("F#",[0,1,3,4,7,8,9])}
PH = [([[0,(4,0),1],[1,(5,0),.5],[1.5,(4,0),.5],[2,(3,0),1],[3,(2,0),1],[4,(1,0),2,"vib"]], [[0,(0,0),1],[1,(1,0),1]]),
      ([[0,(6,-1),1],[1,(0,0),.5],[1.5,(1,0),.5],[2,(2,0),2,"vib"],[4,(3,0),1],[5,(2,0),1]], [[0,(1,0),1],[1,(0,0),1]]),
      ([[0,(5,-1),1],[1,(0,0),.5],[1.5,(2,0),.5],[2,(4,0),2,"tiré vib"],[4,(5,0),1],[5,(4,0),1]], [[0,(3,0),1],[1,(2,0),1]]),
      ([[0,(4,-1),1],[1,(5,-1),.5],[1.5,(6,-1),.5],[2,(0,0),1],[3,(6,-1),1],[4,(6,-1),2,"vib"]], [[0,(5,-1),1],[1,(6,-1),1]])]
def real(ph, mode, tierce=False, dec=0):
    out = []
    for e in ph:
        d, o = e[1]; out.append([e[0]+dec, nom(69 + mode[d] + 12*o)] + e[2:])
        if tierce:
            d2 = (d+2) % 7; o2 = o + (1 if d+2 >= 7 else 0); out.append([e[0]+dec, nom(69 + mode[d2] + 12*o2)] + e[2:])
    return out
def js(l): return json.dumps(l, ensure_ascii=False, separators=(",", ":"))   # sans toucher aux espaces dans « tiré vib » (bug v1523-v1533)
NB = {"A":"A","G":"G","F":"F","E":"E","F#":"F#","D#":"Eb","C#":"C#"}
def pc_basse(n):
    b = n.split("/")[1] if "/" in n else re.match(r"[A-G][#b]?", n).group(0)
    return N.index(b.replace("Eb","D#").replace("Gb","F#").replace("Bb","A#").replace("Db","C#"))
rap = []
for gid, (mn, mode) in MODE.items():
    mpc = N.index(mn)
    k0 = o_.index('{id:"'+gid+'"'); c0 = o_.index("chords:[", k0); e0 = o_.index("}]}", c0) + 3
    orig = re.findall(r'\{name:"([^"]+)",beats:8,voicing:"([^"]+)",scale:"([^"]+)"', o_[c0:e0]); assert len(orig) == 4
    bas = [pc_basse(n) for n, _, _ in orig] + [N.index("A")]
    nouv = []
    for i, (n, v, sc) in enumerate(orig):
        v2, haut = vt.avec_note_du_mode(v, mpc)
        pas = vt.passage(v2, bas[i+1])
        fp = ""
        if not haut:                                   # la folk joue la note du mode au-dessus de l'accord
            top = max(OPEN[j] + int(x) for j, x in enumerate(v2.split("-")) if x != "x")
            m = top + ((mpc - top) % 12 or 12); fp = "folkPlus:%d," % m
        a1, a2 = PH[i]
        if pas:
            nouv.append('{name:"%s",beats:6,%svoicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}' % (n, fp, v2, sc, js(real(a1, mode)), js(real(a1, mode, True))))
            nouv.append('{name:"%s/%s",beats:2,%svoicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}' % (n.split("/")[0], NB[N[bas[i+1]]], fp, pas, sc, js(real(a2, mode)), js(real(a2, mode, True))))
        else:
            nouv.append('{name:"%s",beats:8,%svoicing:"%s",scale:"%s",soloEcrit:%s,soloEcrit2:%s}' % (n, fp, v2, sc, js(real(a1, mode) + real(a2, mode, dec=6)), js(real(a1, mode, True) + real(a2, mode, True, dec=6))))
        rap.append((gid, n, v, v2, haut, pas))
    k = s.index('{id:"'+gid+'"'); c = s.index("chords:[", k); e = s.index("}]}", c) + 3
    h = s[k:c].replace("la note du mode (", "la note du mode, quand la main le permet sans forcer — sinon la folk la joue en haut de son arpège — (", 1)
    h = h.replace('[1,"f",2,2],[1.5,"f",2,3]', '[1,"f",2,2],[1.5,"f",2,4]', 1).replace('[2.5,"f",2,2],[3,"f",2,3]', '[2.5,"f",2,2],[3,"f",2,4]', 1)
    s = s[:k] + h + "chords:[" + ",".join(nouv) + "]}" + s[e:]
# moteur : rang 4 de la folk = folkPlus si l'accord en a un, sinon la note la plus haute
o = 'if(typ==="f"){ const m=_asc[Math.min(_asc.length-1, idx|0)];'
assert s.count(o) == 1
s = s.replace(o, 'if(typ==="f"){ const m=((idx|0)>=4 && gridChord && typeof gridChord.folkPlus==="number") ? gridChord.folkPlus : _asc[Math.min(_asc.length-1, idx|0)];   /* v1527 : folkPlus = la note du mode, en haut de l\'arpège, quand la main ne peut pas la tenir dans l\'accord */')
for g in MODE:
    s = s.replace('["%s","v1526 (folk + saturée, note du mode tenue, même phrase)"],' % g, '["%s","v1527 (doigtés simples)"],' % g, 1)
open(dst, "w", encoding="utf-8").write(s)
for r in rap: print(*r)
